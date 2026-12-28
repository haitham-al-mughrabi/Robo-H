(elements, arg) => {
  if (window.__easyrfAlertSystemLoaded) return true;
  window.__easyrfAlertSystemLoaded = true;

  var statusColors = {
    success: '#198754',
    error: '#dc3545',
    info: '#0d6efd',
    warning: '#fd7e14',
    waiting: '#6f42c1',
    critical: '#b02a37',
    debug: '#6c757d'
  };

  var positions = {
    'top-left': 'top:16px;left:16px;',
    'top-middle': 'top:16px;left:50%;transform:translateX(-50%);',
    'top-right': 'top:16px;right:16px;',
    'bottom-left': 'bottom:16px;left:16px;',
    'bottom-middle': 'bottom:16px;left:50%;transform:translateX(-50%);',
    'bottom-right': 'bottom:16px;right:16px;'
  };

  var renderAlert = function (status, message, title, timeout, direction, position) {
    if (!document.getElementById('easyrf-alert-styles')) {
      var style = document.createElement('style');
      style.id = 'easyrf-alert-styles';
      style.textContent =
        '.easyrf-alert{position:fixed;z-index:2147483647;min-width:280px;max-width:420px;' +
        'padding:12px 14px;border-radius:8px;color:#fff;font-family:sans-serif;' +
        'box-shadow:0 8px 24px rgba(0,0,0,.25);margin-bottom:8px;}' +
        '.easyrf-alert-title{font-weight:700;margin-bottom:4px;}' +
        '.easyrf-alert-msg{white-space:pre-wrap;word-break:break-word;}';
      document.head.appendChild(style);
    }
    var box = document.createElement('div');
    box.className = 'easyrf-alert';
    box.setAttribute('dir', direction || 'ltr');
    box.style.cssText = (positions[position] || positions['bottom-right']) +
      'background:' + (statusColors[status] || statusColors.info) + ';';
    var titleEl = document.createElement('div');
    titleEl.className = 'easyrf-alert-title';
    titleEl.textContent = title || '';
    if (title) box.appendChild(titleEl);
    var msgEl = document.createElement('div');
    msgEl.className = 'easyrf-alert-msg';
    msgEl.textContent = message || '';
    box.appendChild(msgEl);
    document.body.appendChild(box);
    var ms = Number(timeout);
    if (!isNaN(ms) && ms > 0) {
      setTimeout(function () {
        if (box && box.parentNode) box.parentNode.removeChild(box);
      }, ms);
    }
    return true;
  };

  window.showAlert = function (status, message, title, timeout, direction, position) {
    return renderAlert(status, message, title, timeout, direction, position);
  };
  window.showGroupedAlert = function (status, message, title, timeout, direction, position) {
    return renderAlert(status, message, title, timeout, direction, position);
  };
  return true;
}
