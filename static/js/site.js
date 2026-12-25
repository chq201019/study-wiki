(function () {
  'use strict';

  var doc = document;
  var root = doc.documentElement;
  var $ = function (sel, ctx) { return (ctx || doc).querySelector(sel); };
  var $$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); };

  /* ------------------------------------------------------------------ theme */
  var THEME_KEY = 'theme';
  function currentTheme() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }
  function applyTheme(theme) {
    root.setAttribute('data-theme', theme);
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) {}
    try {
      doc.dispatchEvent(new CustomEvent('themechange', {detail: {theme: theme}}));
    } catch (e) {}
  }
  $$('.theme-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      applyTheme(currentTheme() === 'dark' ? 'light' : 'dark');
    });
  });

  /* --------------------------------------------------------------- dropdowns */
  function closeDropdowns(except) {
    $$('.navbar-item.open').forEach(function (item) {
      if (item === except) return;
      item.classList.remove('open');
      var b = $('.dropdown-toggle', item);
      if (b) b.setAttribute('aria-expanded', 'false');
    });
  }
  $$('.dropdown-toggle').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var item = btn.closest('.navbar-item');
      if (!item) return;
      var open = !item.classList.contains('open');
      closeDropdowns(item);
      item.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  doc.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('.navbar-item')) closeDropdowns(null);
  });

  /* ---------------------------------------------------------- mobile drawer */
  var drawer = $('#mobile-drawer');
  var drawerBackdrop = $('.mobile-drawer-backdrop');
  function openDrawer() {
    if (!drawer) return;
    drawer.classList.add('open');
    doc.body.classList.add('drawer-open');
    if (drawerBackdrop) drawerBackdrop.hidden = false;
    $$('[data-drawer-toggle]').forEach(function (b) { b.setAttribute('aria-expanded', 'true'); });
  }
  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove('open');
    doc.body.classList.remove('drawer-open');
    if (drawerBackdrop) drawerBackdrop.hidden = true;
    $$('[data-drawer-toggle]').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  }
  $$('[data-drawer-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (drawer && drawer.classList.contains('open')) closeDrawer();
      else openDrawer();
    });
  });
  $$('[data-drawer-close]').forEach(function (btn) {
    btn.addEventListener('click', closeDrawer);
  });

  /* ------------------------------------------------------- sidebar (lazy) */
  var sidebarInner = $('.sidebar-inner');
  var sidebarState = sidebarInner
    ? {
        id: sidebarInner.getAttribute('data-sidebar'),
        current: sidebarInner.getAttribute('data-current') || '',
        promise: null,
      }
    : null;

  function loadSidebar() {
    if (!sidebarState.promise) {
      sidebarState.promise = fetch('/data/sidebars/' + encodeURIComponent(sidebarState.id) + '.json').then(function (r) {
        if (!r.ok) throw new Error('sidebar ' + r.status);
        return r.json();
      });
    }
    return sidebarState.promise;
  }

  function findNode(items, path) {
    var arr = items;
    var node = null;
    for (var i = 0; i < path.length; i++) {
      if (!Array.isArray(arr)) return null;
      node = arr[path[i]];
      if (!node) return null;
      arr = node.items;
    }
    return node;
  }

  function buildMenuItems(items, parentPath, current) {
    var ul = doc.createElement('ul');
    ul.className = 'menu-list menu-nested';
    (items || []).forEach(function (it, idx) {
      var li = doc.createElement('li');
      var path = parentPath.concat(idx);
      if (it.type === 'category') {
        li.className = 'menu-item menu-category collapsed';
        li.setAttribute('data-cat-path', path.join(','));
        var row = doc.createElement('div');
        row.className = 'menu-cat-row';
        if (it.link) {
          var a = doc.createElement('a');
          a.className = 'menu-link category-link' + (it.link.href === current ? ' active' : '');
          a.href = it.link.href;
          a.textContent = it.label;
          row.appendChild(a);
          var caret = doc.createElement('button');
          caret.type = 'button';
          caret.className = 'menu-caret';
          caret.setAttribute('aria-label', '展开或折叠');
          caret.setAttribute('aria-expanded', 'false');
          row.appendChild(caret);
        } else {
          var toggle = doc.createElement('button');
          toggle.type = 'button';
          toggle.className = 'menu-link category-toggle';
          toggle.setAttribute('aria-expanded', 'false');
          var span = doc.createElement('span');
          span.className = 'menu-label';
          span.textContent = it.label;
          toggle.appendChild(span);
          row.appendChild(toggle);
        }
        li.appendChild(row);
        if (it.collapsed === false) {
          li.classList.remove('collapsed');
          li.classList.add('open');
          var exp = $('[aria-expanded]', row);
          if (exp) exp.setAttribute('aria-expanded', 'true');
          li.appendChild(buildMenuItems(it.items || [], path, current));
          li.setAttribute('data-loaded', 'true');
        }
      } else {
        li.className = 'menu-item';
        var link = doc.createElement('a');
        link.className = 'menu-link' + (it.href === current ? ' active' : '');
        if (it.href === current) link.setAttribute('aria-current', 'page');
        link.href = it.href;
        link.textContent = it.label;
        li.appendChild(link);
      }
      ul.appendChild(li);
    });
    return ul;
  }

  if (sidebarInner) {
    sidebarInner.addEventListener('click', function (e) {
      var expandAll = e.target.closest ? e.target.closest('.menu-expand-all') : null;
      if (expandAll) {
        e.preventDefault();
        e.stopPropagation();
        var catLi = expandAll.closest('.menu-category');
        if (!catLi) return;
        var expPath = (expandAll.getAttribute('data-expand-path') || catLi.getAttribute('data-cat-path') || '')
          .split(',')
          .filter(Boolean)
          .map(Number);
        loadSidebar()
          .then(function (data) {
            var node = findNode(data, expPath);
            if (!node) return;
            var oldUl = catLi.querySelector(':scope > .menu-list');
            var newUl = buildMenuItems(node.items || [], expPath, sidebarState.current);
            if (oldUl) oldUl.replaceWith(newUl);
            else catLi.appendChild(newUl);
            expandAll.remove();
            catLi.setAttribute('data-loaded', 'true');
            catLi.classList.remove('collapsed');
            catLi.classList.add('open');
            var c = catLi.querySelector(':scope > .menu-cat-row [aria-expanded]');
            if (c) c.setAttribute('aria-expanded', 'true');
          })
          .catch(function (err) {
            console.warn('sidebar load failed', err);
          });
        return;
      }
      var trigger = e.target.closest ? e.target.closest('.menu-caret, .category-toggle') : null;
      if (!trigger) return;
      var li = trigger.closest('.menu-category');
      if (!li) return;
      e.preventDefault();
      e.stopPropagation();
      var collapsed = li.classList.contains('collapsed');
      var caret = li.querySelector(':scope > .menu-cat-row [aria-expanded]');
      if (!collapsed) {
        li.classList.add('collapsed');
        li.classList.remove('open');
        if (caret) caret.setAttribute('aria-expanded', 'false');
        return;
      }
      if (li.getAttribute('data-loaded') !== 'true') {
        var path = (li.getAttribute('data-cat-path') || '').split(',').filter(Boolean).map(Number);
        loadSidebar()
          .then(function (data) {
            var node = findNode(data, path);
            if (node && Array.isArray(node.items)) {
              li.appendChild(buildMenuItems(node.items, path, sidebarState.current));
            }
            li.setAttribute('data-loaded', 'true');
            li.classList.remove('collapsed');
            li.classList.add('open');
            var c = li.querySelector(':scope > .menu-cat-row [aria-expanded]');
            if (c) c.setAttribute('aria-expanded', 'true');
          })
          .catch(function (err) {
            console.warn('sidebar load failed', err);
          });
        return;
      }
      li.classList.remove('collapsed');
      li.classList.add('open');
      if (caret) caret.setAttribute('aria-expanded', 'true');
    });
  }

  var docSidebar = $('#doc-sidebar');
  var sidebarBackdrop = $('.sidebar-backdrop');
  function openSidebar() {
    if (!docSidebar) return;
    docSidebar.classList.add('open');
    doc.body.classList.add('sidebar-open');
    if (sidebarBackdrop) sidebarBackdrop.hidden = false;
  }
  function closeSidebar() {
    if (!docSidebar) return;
    docSidebar.classList.remove('open');
    doc.body.classList.remove('sidebar-open');
    if (sidebarBackdrop) sidebarBackdrop.hidden = true;
  }
  $$('[data-sidebar-toggle]').forEach(function (btn) {
    btn.addEventListener('click', openSidebar);
  });
  $$('[data-sidebar-close]').forEach(function (btn) {
    btn.addEventListener('click', closeSidebar);
  });

  /* ------------------------------------------------------------ copy button */
  $$('.highlight').forEach(function (block) {
    var pre = block.querySelector('pre');
    if (!pre) return;
    var btn = doc.createElement('button');
    btn.type = 'button';
    btn.className = 'code-copy';
    btn.textContent = '复制';
    block.appendChild(btn);
    btn.addEventListener('click', function () {
      var code = pre.innerText.replace(/\n$/, '');
      function done() {
        btn.textContent = '已复制';
        btn.classList.add('copied');
        setTimeout(function () {
          btn.textContent = '复制';
          btn.classList.remove('copied');
        }, 1500);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(code).then(done, function () { fallbackCopy(code); done(); });
      } else {
        fallbackCopy(code);
        done();
      }
    });
  });
  function fallbackCopy(text) {
    var ta = doc.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    doc.body.appendChild(ta);
    ta.select();
    try { doc.execCommand('copy'); } catch (e) {}
    doc.body.removeChild(ta);
  }

  /* -------------------------------------------------------------- TOC spy */
  var tocLinks = $$('.doc-toc a[href^="#"]');
  if (tocLinks.length) {
    var targets = tocLinks
      .map(function (a) {
        var raw = a.getAttribute('href').slice(1);
        var id = raw;
        try { id = decodeURIComponent(raw); } catch (e) {}
        var el = doc.getElementById(id) || doc.getElementById(raw);
        return el ? {link: a, el: el} : null;
      })
      .filter(Boolean);
    var tocTick = false;
    var updateToc = function () {
      tocTick = false;
      if (!targets.length) return;
      var active = targets[0];
      for (var i = 0; i < targets.length; i++) {
        if (targets[i].el.getBoundingClientRect().top <= 110) active = targets[i];
        else break;
      }
      if (window.innerHeight + window.scrollY >= doc.documentElement.scrollHeight - 4) {
        active = targets[targets.length - 1];
      }
      tocLinks.forEach(function (a) { a.classList.remove('active'); });
      if (active) active.link.classList.add('active');
    };
    window.addEventListener(
      'scroll',
      function () {
        if (!tocTick) {
          tocTick = true;
          window.requestAnimationFrame(updateToc);
        }
      },
      {passive: true},
    );
    updateToc();
  }

  /* ---------------------------------------------------------------- KaTeX */
  function initMath() {
    if (typeof window.renderMathInElement !== 'function') return;
    var container = $('.doc-page');
    if (!container) return;
    try {
      window.renderMathInElement(container, {
        delimiters: [
          {left: '$$', right: '$$', display: true},
          {left: '\\[', right: '\\]', display: true},
          {left: '\\(', right: '\\)', display: false},
          {left: '$', right: '$', display: false},
        ],
        throwOnError: false,
        ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code', 'option'],
        ignoredClasses: ['no-math'],
      });
    } catch (err) {
      console.warn('KaTeX render failed', err);
    }
  }

  /* --------------------------------------------------------------- Mermaid */
  var mermaidBlocks = [];
  function initMermaid() {
    var codes = $$('pre code.language-mermaid, .highlight code.language-mermaid');
    if (!codes.length) return;
    if (!window.mermaid) return;
    codes.forEach(function (code, i) {
      var pre = code.closest('pre');
      var container = code.closest('.highlight') || pre;
      var holder = doc.createElement('div');
      holder.className = 'mermaid-diagram';
      holder.setAttribute('data-mermaid-index', String(i));
      if (container && container.parentNode) container.parentNode.replaceChild(holder, container);
      else if (pre && pre.parentNode) pre.parentNode.replaceChild(holder, pre);
      mermaidBlocks.push({src: code.textContent, holder: holder, id: 'mmd-' + i});
    });
    renderMermaid(currentTheme());
  }
  function renderMermaid(theme) {
    if (!window.mermaid || !mermaidBlocks.length) return;
    try {
      window.mermaid.initialize({
        startOnLoad: false,
        securityLevel: 'loose',
        theme: theme === 'dark' ? 'dark' : 'default',
      });
    } catch (e) {}
    var seq = Promise.resolve();
    mermaidBlocks.forEach(function (b) {
      seq = seq.then(function () {
        return window.mermaid
          .parse(b.src)
          .then(function () {
            return window.mermaid.render(b.id + '-' + theme, b.src);
          })
          .then(function (res) {
            var svg = res && res.svg ? res.svg : String(res || '');
            if (/Syntax error in text|mermaid version/i.test(svg)) throw new Error('mermaid returned error svg');
            b.holder.innerHTML = svg;
          })
          .catch(function (err) {
            console.warn('Mermaid render failed', err);
            b.holder.innerHTML = '';
            var pre = doc.createElement('pre');
            var code = doc.createElement('code');
            code.textContent = b.src;
            pre.appendChild(code);
            b.holder.appendChild(pre);
            var p = doc.createElement('p');
            p.className = 'mermaid-error';
            p.textContent = 'Mermaid 渲染失败';
            b.holder.appendChild(p);
          });
      });
    });
  }
  doc.addEventListener('themechange', function (e) {
    if (mermaidBlocks.length) renderMermaid(e.detail.theme);
  });

  /* ---------------------------------------------------------------- Search */
  var pfState = {instance: null, promise: null};

  function loadPagefind() {
    if (pfState.instance) return Promise.resolve(pfState.instance);
    if (pfState.promise) return pfState.promise;
    pfState.promise = import('/pagefind/pagefind.js')
      .then(function (pf) {
        return pf
          .options({basePath: '/pagefind/', baseUrl: '/', excerptLength: 28})
          .then(function () {
            return fetch('/pagefind/shards.json');
          })
          .then(function (resp) {
            if (!resp.ok) throw new Error('shards.json ' + resp.status);
            return resp.json();
          })
          .then(function (manifest) {
            var primary = manifest.primary || '/pagefind/';
            var shards = (manifest.shards || []).filter(function (u) { return u !== primary; });
            var language = manifest.language || 'zh';
            return Promise.all(
              shards.map(function (u) {
                return pf.mergeIndex(u, {language: language}).catch(function (err) {
                  console.warn('mergeIndex failed', u, err);
                });
              }),
            ).then(function () {
              pfState.instance = pf;
              return pf;
            });
          });
      })
      .catch(function (err) {
        pfState.promise = null;
        throw err;
      });
    return pfState.promise;
  }

  function escapeHtml(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function createSearchUI(opts) {
    var input = opts.input;
    var results = opts.results;
    var status = opts.status;
    var seq = 0;
    var timer = null;
    var selected = -1;

    function setStatus(text) {
      status.textContent = text || '';
    }

    function selectResult(idx) {
      var nodes = $$('.search-result', results);
      if (!nodes.length) return;
      selected = Math.max(0, Math.min(nodes.length - 1, idx));
      nodes.forEach(function (n, i) {
        n.classList.toggle('selected', i === selected);
      });
      var node = nodes[selected];
      if (node && node.scrollIntoView) node.scrollIntoView({block: 'nearest'});
    }

    function run(query) {
      var my = ++seq;
      var q = String(query || '').trim();
      selected = -1;
      if (!q) {
        results.innerHTML = '';
        setStatus('');
        return;
      }
      setStatus('搜索中…');
      loadPagefind()
        .then(function (pf) {
          if (my !== seq) return null;
          return pf.search(q);
        })
        .then(function (search) {
          if (!search || my !== seq) return null;
          var total = search.results.length;
          var slice = search.results.slice(0, 20);
          return Promise.all(
            slice.map(function (r) {
              return r.data();
            }),
          ).then(function (data) {
            if (my !== seq) return;
            if (!data.length) {
              results.innerHTML = '';
              setStatus('未找到相关结果');
              return;
            }
            setStatus(
              total > data.length
                ? '找到 ' + total + ' 条结果，显示前 ' + data.length + ' 条'
                : '找到 ' + data.length + ' 条结果',
            );
            results.innerHTML = data
              .map(function (d, i) {
                var title = (d.meta && d.meta.title) || d.url || '';
                return (
                  '<a class="search-result" data-idx="' +
                  i +
                  '" href="' +
                  escapeHtml(d.url) +
                  '"><div class="search-result-title">' +
                  escapeHtml(title) +
                  '</div><div class="search-result-excerpt">' +
                  (d.excerpt || '') +
                  '</div><div class="search-result-url">' +
                  escapeHtml(d.url) +
                  '</div></a>'
                );
              })
              .join('');
            $$('.search-result', results).forEach(function (el) {
              el.addEventListener('click', function () {
                if (opts.onNavigate) opts.onNavigate();
              });
            });
          });
        })
        .catch(function (err) {
          if (my !== seq) return;
          console.warn('search failed', err);
          results.innerHTML = '';
          setStatus('搜索索引加载失败，请稍后重试');
        });
    }

    function schedule() {
      clearTimeout(timer);
      timer = setTimeout(function () {
        run(input.value);
      }, 160);
    }

    input.addEventListener('input', schedule);
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        selectResult(selected + 1);
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        selectResult(selected - 1);
      } else if (e.key === 'Enter') {
        var node = $('.search-result.selected', results) || $('.search-result', results);
        if (node) {
          e.preventDefault();
          node.click();
          if (opts.onNavigate) opts.onNavigate();
          if (!opts.isModal && node.href) window.location.href = node.href;
        }
      }
    });

    return {run: run, input: input};
  }

  var modal = $('#search-modal');
  var modalInput = $('#search-modal-input');
  var modalUI = null;
  function openSearchModal() {
    if (!modal) return;
    closeDrawer();
    modal.hidden = false;
    doc.body.classList.add('search-modal-open');
    if (!modalUI && modalInput) {
      modalUI = createSearchUI({
        input: modalInput,
        results: $('#search-modal-results'),
        status: $('#search-modal-status'),
        isModal: true,
        onNavigate: function () {
          closeSearchModal();
        },
      });
    }
    setTimeout(function () {
      if (modalInput) modalInput.focus();
    }, 0);
  }
  function closeSearchModal() {
    if (!modal) return;
    modal.hidden = true;
    doc.body.classList.remove('search-modal-open');
  }
  $$('.search-open').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      openSearchModal();
    });
  });
  $$('[data-search-close]').forEach(function (el) {
    el.addEventListener('click', closeSearchModal);
  });

  doc.addEventListener('keydown', function (e) {
    var key = e.key ? e.key.toLowerCase() : '';
    if ((e.ctrlKey || e.metaKey) && !e.altKey && key === 'k') {
      e.preventDefault();
      if (modal && modal.hidden) openSearchModal();
      else closeSearchModal();
      return;
    }
    if (key === 'escape') {
      if (modal && !modal.hidden) {
        closeSearchModal();
        return;
      }
      closeDropdowns(null);
      closeDrawer();
      closeSidebar();
      return;
    }
    if (e.key === '/' && modal && modal.hidden) {
      var t = e.target;
      var tag = t && t.tagName ? t.tagName : '';
      if (tag !== 'INPUT' && tag !== 'TEXTAREA' && tag !== 'SELECT' && !(t && t.isContentEditable)) {
        e.preventDefault();
        openSearchModal();
      }
    }
  });

  var pageInput = $('#search-page-input');
  if (pageInput) {
    var pageUI = createSearchUI({
      input: pageInput,
      results: $('#search-page-results'),
      status: $('#search-page-status'),
      isModal: false,
    });
    var params = new URLSearchParams(window.location.search);
    var initial = params.get('q') || params.get('search') || '';
    if (initial) {
      pageInput.value = initial;
      pageUI.run(initial);
    }
    pageInput.focus();
  }

  /* ------------------------------------------------------- responsive tweaks */
  function wrapTables() {
    $$('.markdown table').forEach(function (table) {
      if (table.parentElement && table.parentElement.classList.contains('table-scroll')) return;
      var wrap = doc.createElement('div');
      wrap.className = 'table-scroll';
      table.parentNode.insertBefore(wrap, table);
      wrap.appendChild(table);
    });
  }

  function closeMobileOverlays() {
    if (window.innerWidth > 996) {
      closeDrawer();
      closeSidebar();
    }
  }
  window.addEventListener('resize', closeMobileOverlays);

  /* ------------------------------------------------------------- kick off */
  function boot() {
    wrapTables();
    initMath();
    initMermaid();
  }
  if (doc.readyState === 'loading') {
    doc.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
