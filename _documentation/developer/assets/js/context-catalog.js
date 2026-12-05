(() => {
    const search = document.getElementById("context-search");
    const empty = document.getElementById("context-empty");
    const entries = Array.from(document.querySelectorAll(".context-entry"), element => ({
        element,
        text: element.textContent.toLowerCase()
    }));

    function filter() {
        const terms = search.value.toLowerCase().trim().split(/\s+/);
        let found = false;
        for (const {element, text} of entries) {
            const matches = terms.every(term => text.includes(term));
            element.hidden = !matches;
            found = found || matches;
        }
        empty.hidden = found;
    }

    search.addEventListener("input", filter);
    filter();
})();
