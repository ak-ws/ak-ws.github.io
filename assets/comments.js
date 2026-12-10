/* Load the GitHub-backed comment widget only when a reader requests it. */
document.querySelectorAll('[data-load-comments]').forEach((button) => {
  button.addEventListener('click', () => {
    if (button.disabled) return;
    const section = button.closest('.comments');
    const thread = section.querySelector('.comments-thread');
    const status = section.querySelector('.comments-status');
    button.disabled = true;
    status.textContent = 'Loading GitHub comments…';
    const script = document.createElement('script');
    script.src = 'https://utteranc.es/client.js';
    script.async = true;
    script.crossOrigin = 'anonymous';
    script.setAttribute('repo', 'ak-ws/ak-ws.github.io');
    script.setAttribute('issue-term', 'pathname');
    script.setAttribute('theme', 'github-light');
    script.onload = () => {
      button.hidden = true;
      status.textContent = '';
    };
    script.onerror = () => {
      script.remove();
      button.disabled = false;
      status.textContent = 'Comments could not load. Please try again, or check whether your browser blocks Utterances.';
    };
    thread.appendChild(script);
  });
});
