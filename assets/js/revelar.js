// Mostra os blocos .reveal quando entram na tela. Sem suporte, mostra tudo de uma vez.
(function () {
    var itens = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) {
        itens.forEach(function (el) { el.classList.add('is-visible'); });
        return;
    }
    var obs = new IntersectionObserver(function (entradas) {
        entradas.forEach(function (e) {
            if (e.isIntersecting) {
                e.target.classList.add('is-visible');
                obs.unobserve(e.target);
            }
        });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    itens.forEach(function (el) { obs.observe(el); });
})();
