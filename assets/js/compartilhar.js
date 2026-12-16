// Copiar (botões com data-copy) e compartilhar (#shareBtn). Sem dependências.
(function () {
    var toastTimer = null;

    function toast(msg) {
        var el = document.getElementById('toast');
        if (!el) return;
        el.textContent = msg;
        el.classList.add('is-on');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () { el.classList.remove('is-on'); }, 1800);
    }

    function copyText(text) {
        if (navigator.clipboard && window.isSecureContext) {
            return navigator.clipboard.writeText(text);
        }
        return new Promise(function (resolve, reject) {
            var ta = document.createElement('textarea');
            ta.value = text;
            ta.setAttribute('readonly', '');
            ta.style.position = 'fixed';
            ta.style.opacity = '0';
            document.body.appendChild(ta);
            ta.select();
            var ok = false;
            try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
            document.body.removeChild(ta);
            if (ok) { resolve(); } else { reject(new Error('copy')); }
        });
    }

    document.querySelectorAll('[data-copy]').forEach(function (btn) {
        btn.addEventListener('click', function () {
            copyText(btn.getAttribute('data-copy')).then(
                function () { toast('Copiado'); },
                function () { toast('Não deu para copiar'); }
            );
        });
    });

    var shareBtn = document.getElementById('shareBtn');
    if (shareBtn) {
        shareBtn.addEventListener('click', function () {
            var url = 'https://vinicody.com.br/links/';
            var payload = { title: 'Vinicody', text: 'Transformo ideia em produto', url: url };
            if (navigator.share) {
                navigator.share(payload).catch(function () {});
                return;
            }
            copyText(url).then(
                function () { toast('Link copiado'); },
                function () { toast('Não deu para copiar'); }
            );
        });
    }
})();
