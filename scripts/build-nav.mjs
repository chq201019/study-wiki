import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';

const require = createRequire(import.meta.url);
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS_DIR = path.join(ROOT, 'docs');
const DATA_DIR = path.join(ROOT, '.site-build', 'data');
const OUT_FILE = path.join(DATA_DIR, 'nav.json');
const t0 = Date.now();

function docUrlFromId(id) {
  const parts = id.split('/');
  const base = parts[parts.length - 1];
  if (base === 'index') return `/docs/${parts.slice(0, -1).join('/')}/`;
  return `/docs/${id}/`;
}

function encodePath(raw) {
  return raw
    .split('/')
    .map((seg) => {
      if (!seg) return '';
      return encodeURIComponent(seg).replace(/[!'()*]/g, (c) => '%' + c.charCodeAt(0).toString(16).toUpperCase());
    })
    .join('/');
}

function normalizeHref(href) {
  if (!href) return href;
  if (/^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(href)) return href;
  if (href.startsWith('#')) return href;
  let pathPart = href;
  let suffix = '';
  const hi = href.indexOf('#');
  if (hi >= 0) {
    pathPart = href.slice(0, hi);
    suffix = href.slice(hi);
  }
  const qi = pathPart.indexOf('?');
  if (qi >= 0) {
    suffix = pathPart.slice(qi) + suffix;
    pathPart = pathPart.slice(0, qi);
  }
  if (pathPart === '/docs') pathPart = '/docs/';
  else if (pathPart.startsWith('/docs/') && !pathPart.endsWith('/') && !/\.[a-zA-Z0-9]+$/.test(pathPart)) pathPart += '/';
  return encodePath(pathPart) + suffix;
}

function walkDocs() {
  const entries = fs.readdirSync(DOCS_DIR, {withFileTypes: true, recursive: true});
  const docs = [];
  for (const e of entries) {
    if (!e.isFile()) continue;
    if (!/\.(md|mdx)$/i.test(e.name)) continue;
    if (e.name.startsWith('_')) continue;
    const parent = e.parentPath || e.path;
    const abs = path.join(parent, e.name);
    const rel = path.relative(DOCS_DIR, abs).split(path.sep).join('/');
    if (rel.split('/').some((seg) => seg.startsWith('_'))) continue;
    const id = rel.replace(/\.(md|mdx)$/i, '');
    const stem = e.name.replace(/\.(md|mdx)$/i, '');
    docs.push({id, stem, abs, urlRaw: docUrlFromId(id)});
  }
  return docs;
}

function yamlScalar(v) {
  v = v.trim();
  if (!v) return '';
  if (v[0] === '"') {
    const idx = v.lastIndexOf('"');
    if (idx > 0) {
      try { return JSON.parse(v.slice(0, idx + 1)); } catch {}
      return v.slice(1, -1);
    }
  }
  if (v[0] === "'") {
    const idx = v.lastIndexOf("'");
    const s = idx > 0 ? v.slice(1, idx) : v.slice(1);
    return s.replace(/''/g, "'");
  }
  const ci = v.search(/\s+#/);
  if (ci > 0) v = v.slice(0, ci).trim();
  return v;
}

function readFrontmatter(abs) {
  try {
    const text = fs.readFileSync(abs, 'utf8');
    const m = /^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(text);
    if (!m) return {title: '', sidebar_label: ''};
    const fm = m[1];
    const tm = /^title:[ \t]*(.*)$/m.exec(fm);
    const sm = /^sidebar_label:[ \t]*(.*)$/m.exec(fm);
    return {
      title: tm ? yamlScalar(tm[1]) : '',
      sidebar_label: sm ? yamlScalar(sm[1]) : '',
    };
  } catch {
    return {title: '', sidebar_label: ''};
  }
}

async function main() {
  const rawSidebars = require('./sidebars.cjs');
  const docs = walkDocs();
  const docsById = new Map();
  const validDocUrls = new Set();
  for (const d of docs) {
    if (docsById.has(d.id)) throw new Error(`duplicate doc id: ${d.id}`);
    d.urlEnc = encodePath(d.urlRaw);
    docsById.set(d.id, d);
    validDocUrls.add(d.urlEnc);
  }

  const neededIds = new Set();
  const collectIds = (items) => {
    for (const it of items) {
      if (typeof it === 'string') neededIds.add(it);
      else if (it && it.type === 'doc' && it.id) neededIds.add(it.id);
      else if (it && it.link && it.link.type === 'doc' && it.link.id) neededIds.add(it.link.id);
      if (it && Array.isArray(it.items)) collectIds(it.items);
    }
  };
  for (const side of Object.values(rawSidebars)) collectIds(side);

  const labels = new Map();
  for (const id of neededIds) {
    const d = docsById.get(id);
    if (!d) throw new Error(`sidebar references missing doc: ${id}`);
    const fm = readFrontmatter(d.abs);
    labels.set(id, fm.sidebar_label || fm.title || d.stem);
  }

  const docItem = (id, labelOverride) => {
    const d = docsById.get(id);
    if (!d) throw new Error(`unknown doc id: ${id}`);
    return {type: 'doc', id, href: d.urlEnc, label: labelOverride || labels.get(id) || d.stem};
  };

  const sidebarTrees = {};
  const sidebarFlats = {};
  for (const [sideId, items] of Object.entries(rawSidebars)) {
    const flat = [];
    const seen = new Set();
    const addFlat = (d) => {
      if (seen.has(d.id)) return;
      seen.add(d.id);
      flat.push(d);
    };
    const resolveItems = (arr) => {
      const out = [];
      for (const it of arr) {
        if (typeof it === 'string') {
          const d = docItem(it);
          out.push(d);
          addFlat(d);
        } else if (it && it.type === 'doc') {
          const d = docItem(it.id, it.label);
          out.push(d);
          addFlat(d);
        } else if (it && it.type === 'link') {
          out.push({type: 'link', label: it.label, href: normalizeHref(it.href)});
        } else if (it && it.type === 'category') {
          const cat = {type: 'category', label: it.label, collapsed: it.collapsed !== undefined ? !!it.collapsed : true};
          if (it.link && it.link.type === 'doc') {
            const d = docItem(it.link.id);
            cat.link = d;
            addFlat(d);
          }
          cat.items = resolveItems(it.items || []);
          out.push(cat);
        } else {
          throw new Error(`unknown sidebar item in ${sideId}: ${JSON.stringify(it).slice(0, 160)}`);
        }
      }
      return out;
    };
    sidebarTrees[sideId] = resolveItems(items);
    sidebarFlats[sideId] = flat;
  }

  const pages = {};
  for (const d of docs) pages[d.urlEnc] = {sidebar: null, prev: null, next: null};
  let duplicateAssignments = 0;
  for (const [sideId, flat] of Object.entries(sidebarFlats)) {
    for (let i = 0; i < flat.length; i++) {
      const cur = flat[i];
      const prev = i > 0 ? {label: flat[i - 1].label, href: flat[i - 1].href} : null;
      const next = i < flat.length - 1 ? {label: flat[i + 1].label, href: flat[i + 1].href} : null;
      const existing = pages[cur.href];
      if (!existing) throw new Error(`sidebar doc has no page entry: ${cur.id}`);
      if (existing.sidebar !== null) {
        duplicateAssignments++;
        continue;
      }
      existing.sidebar = sideId;
      existing.prev = prev;
      existing.next = next;
    }
  }

  const sidebarPaths = {};
  for (const tree of Object.values(sidebarTrees)) {
    const walkTree = (items, prefix) => {
      for (let i = 0; i < items.length; i++) {
        const it = items[i];
        const p = [...prefix, i];
        if (it.type === 'category') {
          if (it.link && it.link.href && !(it.link.href in sidebarPaths)) sidebarPaths[it.link.href] = p;
          walkTree(it.items || [], p);
        } else if (it.type === 'doc' && it.href && !(it.href in sidebarPaths)) {
          sidebarPaths[it.href] = p;
        }
      }
    };
    walkTree(tree, []);
  }
  for (const [url, info] of Object.entries(pages)) {
    if (info.sidebar !== null && sidebarPaths[url]) info.path = sidebarPaths[url];
  }

  const firstDocOfSidebar = (sideId) => {
    const flat = sidebarFlats[sideId];
    if (!flat || !flat.length) throw new Error(`empty sidebar: ${sideId}`);
    return flat[0];
  };
  const docNav = (id, label) => {
    const d = docsById.get(id);
    if (!d) throw new Error(`navbar doc missing: ${id}`);
    return {label, href: d.urlEnc};
  };
  const sideNav = (sideId, label) => {
    const d = firstDocOfSidebar(sideId);
    return {label, href: d.href};
  };
  const toNav = (to, label) => ({label, href: normalizeHref(to)});
  const GITHUB_URL = 'https://github.com/chq201019/study-wiki';
  const github = {
    full_name: 'chq201019/study-wiki',
    html_url: GITHUB_URL,
    stars: 1,
    forks: 0,
    license: 'MIT',
    branch: 'main',
  };
  try {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 2500);
    const resp = await fetch('https://api.github.com/repos/chq201019/study-wiki', {
      headers: {'User-Agent': 'study-wiki-build', Accept: 'application/vnd.github+json'},
      signal: controller.signal,
    });
    clearTimeout(timer);
    if (resp.ok) {
      const data = await resp.json();
      github.full_name = data.full_name || github.full_name;
      github.html_url = data.html_url || github.html_url;
      github.stars = Number.isFinite(data.stargazers_count) ? data.stargazers_count : github.stars;
      github.forks = Number.isFinite(data.forks_count) ? data.forks_count : github.forks;
      github.license = (data.license && (data.license.spdx_id || data.license.name)) || github.license;
      github.branch = data.default_branch || github.branch;
    }
  } catch (err) {
    console.warn('[nav] GitHub metadata fallback:', err && err.message ? err.message : err);
  }

  const navbar = {
    title: 'chennet 的学习站',
    logo: {src: '/img/logo.svg', alt: 'chennet 的学习站'},
    items: [
      {
        type: 'dropdown',
        label: '软件编程',
        items: [
          docNav('software/index', '软件总览'),
          sideNav('pythonSidebar', 'Python 主线'),
          sideNav('cSidebar', 'C 语言主线'),
          sideNav('cppSidebar', 'C++ 主线'),
          sideNav('rustTutorialSidebar', 'Rust 教程专栏'),
        ],
      },
      {
        type: 'dropdown',
        label: '硬件开发',
        items: [
          docNav('hardware/index', '硬件总览'),
          sideNav('espSidebar', 'ESP32 零基础与开发板'),
          sideNav('stmSidebar', 'STM32 零基础'),
          sideNav('linuxSidebar', 'Linux 嵌入式'),
          sideNav('othersSidebar', '其他芯片（STM32 深讲 / 国产 / 经典 MCU）'),
          sideNav('courseSidebar', '完整教程 L0～L7'),
          docNav('hardware/boards/index', '开发板图鉴'),
        ],
      },
      {
        type: 'dropdown',
        label: 'AI 辅助开发',
        items: [
          docNav('ai-coding/index', 'AI 辅助开发总览'),
          docNav('ai-coding/prompting', '提示词工程：任务书与技巧'),
          docNav('ai-coding/workflow', 'agent 开发工作流'),
          docNav('ai-coding/pitfalls', '验证与快速排错'),
        ],
      },
      {
        type: 'dropdown',
        label: '速查表',
        items: [
          docNav('reference/index', '速查表总览'),
          docNav('reference/pinout/index', '引脚映射（36 块开发板）'),
          docNav('reference/error-codes', '错误码速查（多平台）'),
          docNav('reference/module-wiring', '常用模块接线（多平台）'),
          docNav('reference/api-map', '跨平台 API 对照'),
          docNav('reference/porting', '跨型号 / 跨平台移植'),
          docNav('reference/libraries', '库与版本清单（多平台）'),
          docNav('reference/examples', '参考示例库（多平台）'),
        ],
      },
    ],
  };

  const footerColumns = [
    {
      title: '软件编程',
      links: [
        toNav('/docs/software/', '软件总览'),
        toNav('/docs/software/python/', 'Python 主线'),
        toNav('/docs/software/c/', 'C 语言主线'),
        toNav('/docs/software/cpp/', 'C++ 主线'),
        toNav('/docs/software/rust/', 'Rust 教程专栏'),
      ],
    },
    {
      title: '硬件开发',
      links: [
        toNav('/docs/hardware/', '硬件总览'),
        toNav('/docs/hardware/esp/', 'ESP 系列'),
        toNav('/docs/hardware/stm/', 'STM 系列'),
        toNav('/docs/hardware/linux/', 'Linux 系列'),
        toNav('/docs/hardware/boards/', '开发板图鉴'),
        toNav('/docs/course/', '完整教程 L0～L7'),
      ],
    },
    {
      title: '速查表',
      links: [
        toNav('/docs/reference/', '速查表总览'),
        toNav('/docs/reference/pinout/', '引脚映射（36 块开发板）'),
        toNav('/docs/reference/error-codes/', '错误码速查'),
        toNav('/docs/reference/module-wiring/', '常用模块接线'),
        toNav('/docs/reference/api-map/', '跨平台 API 对照'),
        toNav('/docs/reference/porting/', '跨型号 / 跨平台移植'),
        toNav('/docs/reference/libraries/', '库与版本清单'),
        toNav('/docs/reference/examples/', '参考示例库'),
      ],
    },
    {
      title: '其他专栏',
      links: [
        toNav('/docs/chips/', '其他芯片'),
        toNav('/docs/ai-coding/', 'AI 辅助开发'),
      ],
    },
    {
      title: '联系',
      githubUnderEmail: true,
      links: [{label: '邮箱 chq201019@163.com', href: 'mailto:chq201019@163.com'}],
    },
  ];

  const footer = {
    style: 'dark',
    columns: footerColumns,
    copyright: `Copyright © ${new Date().getFullYear()} study.chennet.dpdns.org · Built with Hugo.`,
  };

  const badNavHrefs = [];
  const checkHref = (href) => {
    if (!href || /^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(href) || href.startsWith('#')) return;
    if (href.startsWith('/docs/')) {
      if (!validDocUrls.has(href)) badNavHrefs.push(href);
    }
  };
  const walkNav = (items) => {
    for (const it of items) {
      if (it.items) walkNav(it.items);
      else checkHref(it.href);
    }
  };
  walkNav(navbar.items);
  for (const col of footerColumns) walkNav(col.links);
  if (badNavHrefs.length) {
    throw new Error(`navbar/footer hrefs missing (${badNavHrefs.length}): ${[...new Set(badNavHrefs)].slice(0, 20).join(', ')}`);
  }

  const nav = {
    generatedAt: new Date().toISOString(),
    sidebars: sidebarTrees,
    pages,
    navbar,
    footer,
    github,
  };
  fs.mkdirSync(DATA_DIR, {recursive: true});
  fs.writeFileSync(OUT_FILE, JSON.stringify(nav), 'utf8');
  const sizeKb = (fs.statSync(OUT_FILE).size / 1024).toFixed(1);
  const secs = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(`[nav] ${Object.keys(sidebarTrees).length} sidebars, ${docs.length} pages, duplicate sidebar docs: ${duplicateAssignments}, nav.json ${sizeKb}KB (${secs}s)`);
}

main().catch((err) => {
  console.error("[nav] failed:", err && err.message ? err.message : err);
  process.exit(1);
});
