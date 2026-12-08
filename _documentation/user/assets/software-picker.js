for (const guide of document.querySelectorAll("[data-software-guide]")) {
  const category = guide.querySelector("#software-category");
  const software = guide.querySelector("#software-entry");
  const entries = Array.from(guide.querySelectorAll("[data-software]"));
  const groups = new Set(entries.map((entry) => entry.dataset.category));

  for (const group of groups) {
    category.add(new Option(group, group));
  }

  function showSelectedRecipe() {
    for (const entry of entries) {
      entry.hidden = entry.id !== software.value;
    }
  }

  function updateSoftware(selected = "") {
    software.options.length = 1;
    software.disabled = category.value === "";
    for (const entry of entries) {
      if (entry.dataset.category === category.value) {
        software.add(new Option(entry.dataset.software, entry.id));
      }
    }
    software.value = selected;
    showSelectedRecipe();
  }

  function openLinkedRecipe() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target) return;
    const entry = target.closest("[data-software]");
    if (entry && guide.contains(entry)) {
      category.value = entry.dataset.category;
      updateSoftware(entry.id);
      target.scrollIntoView();
    } else if (target.closest("details")) {
      for (let section = target.closest("details"); section; section = section.parentElement.closest("details")) {
        section.open = true;
      }
      target.scrollIntoView();
    }
  }

  function updateRecipeLink() {
    if (!guide.hasAttribute("data-software-permalinks")) return;
    if (software.value) {
      history.replaceState(history.state, "", "#" + software.value);
    } else if (entries.includes(document.getElementById(location.hash.slice(1))?.closest("[data-software]"))) {
      history.replaceState(history.state, "", location.pathname + location.search);
    }
  }

  category.addEventListener("change", () => {
    updateSoftware();
    updateRecipeLink();
  });
  software.addEventListener("change", () => {
    showSelectedRecipe();
    updateRecipeLink();
  });
  window.addEventListener("hashchange", openLinkedRecipe);
  updateSoftware();
  openLinkedRecipe();
}
