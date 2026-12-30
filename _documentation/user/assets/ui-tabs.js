{
  const storageKey = "emustudio-ui-tab";
  const groups = [];

  function storedName() {
    try {
      return localStorage.getItem(storageKey);
    } catch {
      return null; // The browser blocks storage
    }
  }

  function storeName(name) {
    try {
      localStorage.setItem(storageKey, name);
    } catch {
      // The choice then lasts only until the page closes
    }
  }

  function selectInGroup(group, name) {
    if (!group.some((item) => item.name === name)) return;
    for (const item of group) {
      const selected = item.name === name;
      item.tab.setAttribute("aria-selected", String(selected));
      item.tab.tabIndex = selected ? 0 : -1;
      item.panel.hidden = !selected;
    }
  }

  function selectEverywhere(name) {
    for (const group of groups) {
      selectInGroup(group, name);
    }
  }

  // Tabs above the clicked one change their height too, so the clicked tab is kept in its place.
  function choose(item) {
    const top = item.tab.getBoundingClientRect().top;
    selectEverywhere(item.name);
    storeName(item.name);
    window.scrollBy({ top: item.tab.getBoundingClientRect().top - top, behavior: "instant" });
  }

  function handleKey(event, group, index) {
    const target = {
      ArrowLeft: (index + group.length - 1) % group.length,
      ArrowRight: (index + 1) % group.length,
      Home: 0,
      End: group.length - 1,
    }[event.key];
    if (target === undefined) return;
    event.preventDefault();
    choose(group[target]);
    group[target].tab.focus({ preventScroll: true });
  }

  document.querySelectorAll(".ui-tabs").forEach((container, number) => {
    const tabList = document.createElement("div");
    tabList.className = "ui-tab-list";
    tabList.setAttribute("role", "tablist");
    tabList.setAttribute("aria-label", "User interface");

    const panels = Array.from(container.children).filter((child) => child.matches(".ui-tab"));
    const group = panels.map((panel, index) => {
      const name = panel.dataset.tab;
      const tab = document.createElement("button");
      tab.type = "button";
      tab.id = "ui-tab-" + number + "-" + index;
      tab.textContent = name;
      tab.setAttribute("role", "tab");
      panel.id = panel.id || "ui-panel-" + number + "-" + index;
      tab.setAttribute("aria-controls", panel.id);
      panel.setAttribute("role", "tabpanel");
      panel.setAttribute("aria-labelledby", tab.id);
      panel.tabIndex = 0;
      tabList.append(tab);
      return { name, tab, panel };
    });
    group.forEach((item, index) => {
      item.tab.addEventListener("click", () => choose(item));
      item.tab.addEventListener("keydown", (event) => handleKey(event, group, index));
    });

    container.prepend(tabList);
    container.classList.add("ui-tabs-ready");
    groups.push(group);
    selectInGroup(group, group[0].name);
  });

  function showLinkedTarget() {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!target) return;
    const panel = target.closest(".ui-tab");
    if (panel) {
      selectEverywhere(panel.dataset.tab);
    }
    target.scrollIntoView();
  }

  // Following a link to the current hash does not fire hashchange.
  function handleLink(event) {
    const link = event.target.closest("a[href]");
    if (link && link.hash && link.href === location.href) {
      showLinkedTarget();
    }
  }

  if (groups.length > 0) {
    selectEverywhere(storedName());
    window.addEventListener("hashchange", showLinkedTarget);
    document.addEventListener("click", handleLink);
    showLinkedTarget();
  }
}
