(() => {
    if (!('IntersectionObserver' in window)) {
        return;
    }

    const computers = document.querySelector('.home-computers');
    let inView = false;

    function updateVisibility() {
        computers.toggleAttribute('data-visible', inView && !document.hidden);
    }

    const observer = new IntersectionObserver(([entry]) => {
        inView = entry.isIntersecting;
        updateVisibility();
    });

    observer.observe(document.querySelector('.home-computers-window'));
    document.addEventListener('visibilitychange', updateVisibility);
    computers.setAttribute('data-animate', '');
})();
