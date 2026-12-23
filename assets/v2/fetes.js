/* 23/12/2026 (Anthony) : bandeau « Bonnes fêtes de fin d'année » en haut de toutes les pages.
   S'affiche jusqu'au 6 janvier 2027 inclus puis disparaît tout seul ; le visiteur peut le fermer (×). */
(function () {
  var FIN = new Date('2027-01-07T00:00:00+01:00');
  if (new Date() >= FIN) return;
  try { if (sessionStorage.getItem('eps_fetes_ferme') === '1') return; } catch (e) {}
  var L = (document.documentElement.lang || 'fr').slice(0, 2).toLowerCase();
  var T = {
    fr: 'Elite Prestige Services vous souhaite de très belles fêtes de fin d’année ✨',
    en: 'Elite Prestige Services wishes you a wonderful holiday season ✨',
    it: 'Elite Prestige Services vi augura buone feste ✨',
    es: 'Elite Prestige Services le desea unas felices fiestas ✨',
    ru: 'Elite Prestige Services поздравляет вас с праздниками ✨',
    zh: 'Elite Prestige Services 祝您节日快乐 ✨'
  };
  var C = { fr: 'Fermer', en: 'Close', it: 'Chiudi', es: 'Cerrar', ru: 'Закрыть', zh: '关闭' };
  function go() {
    if (document.getElementById('eps-fetes')) return;
    var b = document.createElement('div');
    b.id = 'eps-fetes'; b.setAttribute('role', 'note');
    b.style.cssText = 'position:relative;background:linear-gradient(0deg,#141210,#1c1813);border-bottom:1px solid rgba(201,163,91,.45);color:#e9d8b4;text-align:center;font:500 14px/1.4 system-ui,-apple-system,sans-serif;padding:9px 44px;letter-spacing:.01em';
    var s = document.createElement('span'); s.textContent = T[L] || T.fr; b.appendChild(s);
    var x = document.createElement('button');
    x.type = 'button'; x.setAttribute('aria-label', C[L] || C.fr); x.textContent = '×';
    x.style.cssText = 'position:absolute;right:8px;top:50%;transform:translateY(-50%);background:none;border:0;color:#c9a35b;font:400 22px/1 system-ui,sans-serif;width:36px;height:36px;cursor:pointer';
    x.onclick = function () { b.remove(); try { sessionStorage.setItem('eps_fetes_ferme', '1'); } catch (e) {} };
    b.appendChild(x);
    document.body.insertBefore(b, document.body.firstChild);
  }
  if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
})();
