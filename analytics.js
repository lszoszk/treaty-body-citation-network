// Visit statistics.
// GoatCounter: no cookies, no personal data, skipped under Do Not Track / Global Privacy Control.
// Google Analytics 4: loads only after the visitor accepts in the banner; nothing is sent before.
(function () {
  var GA_ID = 'G-F3XBX45HQC';
  var KEY = 'tbcn_ga_consent_v1';
  var dnt = navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true;

  if (!dnt) {
    var gc = document.createElement('script');
    gc.async = true;
    gc.src = 'https://gc.zgo.at/count.js';
    gc.dataset.goatcounter = 'https://lszoszk.goatcounter.com/count';
    document.head.appendChild(gc);
  }

  function loadGA() {
    if (window.gtag) return;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { anonymize_ip: true });
  }

  var choice = null;
  try { choice = localStorage.getItem(KEY); } catch (e) {}
  if (choice === 'yes') { loadGA(); return; }
  if (choice === 'no' || dnt) return;

  function banner() {
    var b = document.createElement('div');
    b.setAttribute('role', 'region');
    b.setAttribute('aria-label', 'Analytics consent');
    b.style.cssText = 'position:fixed;left:16px;right:16px;bottom:16px;max-width:560px;margin:0 auto;z-index:50;' +
      'background:var(--paper,#faf8f4);color:var(--ink,#1d1b19);border:1px solid var(--rule,#ddd6cc);border-radius:8px;' +
      'box-shadow:0 10px 30px -12px rgba(0,0,0,.35);padding:14px 16px;font:15px/1.45 var(--body,Georgia,serif)';
    b.innerHTML = '<p style="margin:0 0 10px">This site uses <strong>Google Analytics</strong> to understand usage. ' +
      'It loads <strong>only with your consent</strong>; nothing is sent until you accept.</p>' +
      '<button type="button" data-a="yes" style="margin-right:8px">Accept analytics</button>' +
      '<button type="button" data-a="no">Decline</button>';
    b.addEventListener('click', function (e) {
      var a = e.target.getAttribute && e.target.getAttribute('data-a');
      if (!a) return;
      try { localStorage.setItem(KEY, a); } catch (err) {}
      if (a === 'yes') loadGA();
      b.remove();
    });
    document.body.appendChild(b);
  }
  if (document.body) banner(); else document.addEventListener('DOMContentLoaded', banner);
})();
