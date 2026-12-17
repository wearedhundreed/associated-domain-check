export function previewRoute(value) {
  try {
    const url = new URL(value);
    if (url.protocol !== 'https:' || !url.hostname || url.username || url.password) return null;
    return url.hostname + url.pathname;
  } catch { return null; }
}
if (typeof document !== 'undefined') {
  const candidate = document.getElementById('candidate');
  const result = document.getElementById('result');
  document.getElementById('preview').addEventListener('click', () => {
    result.textContent = previewRoute(candidate.value) ?? 'Enter a complete HTTPS URL without credentials.';
  });
  document.getElementById('clear').addEventListener('click', () => {
    candidate.value = '';
    result.textContent = 'No route previewed.';
    candidate.focus();
  });
}
