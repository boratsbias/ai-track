(function () {
  const body = document.body;
  const sidebar = document.querySelector('.sidebar');
  const backdrop = document.querySelector('.sidebar-backdrop');
  const mobileToggle = document.querySelector('.mobile-nav-toggle');
  const closeBtn = document.querySelector('.sidebar-close');
  const searchInput = document.getElementById('sidebar-search');
  const searchClear = document.getElementById('sidebar-search-clear');
  const searchStatus = document.getElementById('sidebar-search-status');

  function setSidebar(open) {
    body.classList.toggle('sidebar-open', open);
  }

  mobileToggle?.addEventListener('click', () => setSidebar(true));
  closeBtn?.addEventListener('click', () => setSidebar(false));
  backdrop?.addEventListener('click', () => setSidebar(false));

  // Prevent module page link from toggling details
  document.querySelectorAll('.nav-group-page-link').forEach(link => {
    link.addEventListener('click', e => e.stopPropagation());
  });

  // Expand only the module containing the active page (all collapsed by default)
  const activeLink = sidebar?.querySelector('.nav-link.is-active, .nav-section-label.is-active');
  if (activeLink) {
    const activeGroup = activeLink.closest('.nav-group');
    if (activeGroup) activeGroup.open = true;
    setTimeout(() => activeLink.scrollIntoView({ block: 'center', behavior: 'smooth' }), 300);
  }

  function highlightText(el, query) {
    const original = el.dataset.originalText || el.textContent;
    el.dataset.originalText = original;
    if (!query) {
      el.textContent = original;
      return;
    }
    const idx = original.toLowerCase().indexOf(query);
    if (idx === -1) {
      el.textContent = original;
      return;
    }
    el.innerHTML =
      original.slice(0, idx) +
      '<mark>' + original.slice(idx, idx + query.length) + '</mark>' +
      original.slice(idx + query.length);
  }

  function filterSidebar() {
    const query = searchInput.value.trim().toLowerCase();
    searchClear.hidden = !query;
    let matchCount = 0;

    document.querySelectorAll('.nav-group').forEach(group => {
      let groupMatch = false;

      group.querySelectorAll('.nav-section').forEach(section => {
        let sectionMatch = false;
        const sectionLabel = section.querySelector('.nav-section-label');
        const sectionText = (sectionLabel?.dataset.originalText || sectionLabel?.textContent || '').toLowerCase();

        if (query && sectionText.includes(query)) {
          sectionMatch = true;
          matchCount++;
        }

        section.querySelectorAll(':scope > .nav-list > .nav-item[data-topic]').forEach(item => {
          const link = item.querySelector(':scope > .nav-link');
          if (!link) return;
          const text = (link.dataset.originalText || link.textContent).trim().toLowerCase();
          let nestedMatch = false;

          item.querySelectorAll(':scope > .nav-list-nested > .nav-item[data-topic]').forEach(nestedItem => {
            const nestedLink = nestedItem.querySelector(':scope > .nav-link');
            if (!nestedLink) return;
            const nestedText = (nestedLink.dataset.originalText || nestedLink.textContent).trim().toLowerCase();
            const nestedTopicMatch = query && nestedText.includes(query);
            const nestedVisible = !query || nestedTopicMatch || sectionText.includes(query);

            nestedItem.classList.toggle('is-hidden', query && !nestedVisible);
            if (nestedTopicMatch) {
              nestedMatch = true;
              sectionMatch = true;
              matchCount++;
            }
            highlightText(nestedLink, query);
          });

          const topicMatch = query && text.includes(query);
          const match = !query || topicMatch || nestedMatch || sectionText.includes(query);

          item.classList.toggle('is-hidden', query && !match);
          if (topicMatch) {
            sectionMatch = true;
            matchCount++;
          }
          highlightText(link, query);
        });

        section.classList.toggle('is-hidden', query && !sectionMatch);
        if (sectionMatch) groupMatch = true;
        if (sectionLabel) highlightText(sectionLabel, query);
      });

      const groupTitle = group.querySelector('.nav-group-title');
      const groupText = (groupTitle?.dataset.originalText || groupTitle?.textContent || '').toLowerCase();
      if (query && groupText.includes(query)) {
        groupMatch = true;
        matchCount++;
      }
      if (groupTitle) highlightText(groupTitle, query);

      group.classList.toggle('is-hidden', query && !groupMatch);
      if (query && groupMatch) group.open = true;
    });

    searchStatus.textContent = query
      ? matchCount
        ? matchCount + ' result' + (matchCount === 1 ? '' : 's')
        : 'No results'
      : '';

    if (!query) {
      document.querySelectorAll('[data-original-text]').forEach(el => {
        el.textContent = el.dataset.originalText;
      });
    }
  }

  searchInput?.addEventListener('input', filterSidebar);
  searchClear?.addEventListener('click', () => {
    searchInput.value = '';
    filterSidebar();
    searchInput.focus();
  });

  searchInput?.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
      searchInput.value = '';
      filterSidebar();
      searchInput.blur();
    }
  });
})();
