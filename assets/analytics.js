/* Native video analytics. No events are sent when Umami is unavailable. */
(() => {
  if (location.hostname !== 'ak-ws.github.io') return;
  const track = (name, data) => {
    try {
      const request = window.umami?.track(name, data);
      if (request?.catch) request.catch(() => {});
    } catch (_) { /* Analytics must never interrupt video playback. */ }
  };
  document.querySelectorAll('video[data-video-title]').forEach((video) => {
    const milestones = new Set();
    let started = false;
    let reportedSeconds = 0;
    const watched = () => {
      let seconds = 0;
      for (let i = 0; i < video.played.length; i++) {
        seconds += video.played.end(i) - video.played.start(i);
      }
      return seconds;
    };
    const data = () => ({ video: video.dataset.videoTitle });
    const progress = () => {
      if (!Number.isFinite(video.duration) || video.duration <= 0) return;
      const percent = watched() / video.duration * 100;
      for (const milestone of [25, 50, 75]) {
        if (percent >= milestone && !milestones.has(milestone)) {
          milestones.add(milestone);
          track('video_progress', { ...data(), percent: milestone });
        }
      }
    };
    const reportWatch = () => {
      const seconds = Math.floor(watched());
      const additional = seconds - reportedSeconds;
      if (additional <= 0) return;
      reportedSeconds = seconds;
      track('video_watch', { ...data(), seconds: additional });
    };
    video.addEventListener('playing', () => {
      if (started) return;
      started = true;
      track('video_start', data());
    });
    video.addEventListener('timeupdate', progress);
    video.addEventListener('pause', reportWatch);
    video.addEventListener('ended', () => {
      progress();
      reportWatch();
      const complete = video.duration > 0 && watched() / video.duration >= 0.95;
      track(complete ? 'video_complete' : 'video_end', data());
    });
    window.addEventListener('pagehide', reportWatch);
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'hidden') reportWatch();
    });
  });
})();
