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
  else if (
    pathPart.startsWith('/docs/') &&
    !pathPart.endsWith('/') &&
    !/\.[a-zA-Z0-9]+$/.test(pathPart)
  ) {
    pathPart += '/';
  }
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
    try {
      return JSON.parse(v);
    } catch {
      const idx = v.lastIndexOf('"');
      if (idx > 0) {
        try {
          return JSON.parse(v.slice(0, idx + 1));
        } catch {}
      }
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
  let fd;
  try {
    fd = fs.openSync(abs, 'r');
    const chunks = [];
    const buf = Buffer.alloc(8192);
    let pos = 0;
    let text = '';
    while (pos < 512 * 1024) {
      const n = fs.readSync(fd, buf, 0, buf.length, pos);
      if (!n) break;
      chunks.push(Buffer.from(buf.subarray(0, n)));
      pos += n;
      text = Buffer.concat(chunks).toString('utf8');
      if (/\n---[ \t]*\r?\n/.test(text.slice(3)) || /\n---[ \t]*$/.test(text)) break;
    }
    if (!text.startsWith('---')) return {title: '', sidebar_label: ''};
    const rest = text.slice(text.indexOf('\n') + 1);
    const endMatch = /\n---[ \t]*(?:\r?\n|$)/.exec(rest);
    const fm = endMatch ? rest.slice(0, endMatch.index) : rest;
    const tm = /^title:[ \t]*(.*)$/m.exec(fm);
    const sm = /^sidebar_label:[ \t]*(.*)$/m.exec(fm);
    return {
      title: tm ? yamlScalar(tm[1]) : '',
      sidebar_label: sm ? yamlScalar(sm[1]) : '',
    };
  } catch {
    return {title: '', sidebar_label: ''};
  } finally {
    if (fd !== undefined) fs.closeSync(fd);
  }
}

function main() {
  const rawSidebars = require('./sidebars.cjs');
  const r01 = require('./r01_structure.js');
  const r02 = require('./r02_structure.js');
  const r03 = require('./r03_structure.js');
  const r04 = require('./r04_structure.js');
  const r05 = require('./r05_structure.js');
  const r06 = require('./r06_structure.js');
  const r07 = require('./r07_structure.js');
  const r08 = require('./r08_structure.js');

  const docs = walkDocs();
  const docsById = new Map();
  const validDocUrls = new Set();
  for (const d of docs) {
    if (docsById.has(d.id)) throw new Error(`duplicate doc id: ${d.id}`);
    d.urlEnc = encodePath(d.urlRaw);
    docsById.set(d.id, d);
    validDocUrls.add(d.urlEnc);
  }

  // Collect all doc ids referenced by sidebars first, validate existence.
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

  // Helper-derived doc ids used by navbar/footer.
  const r02ReferenceDoc = r02.firstDocOfDir('reference/r02-rf01-gpio-index');
  const r03ReferenceDoc = r03.firstDocOfDir('reference/r03-rf01-bus-index');
  const r04ReferenceDoc = r04.firstDocOfDir('reference/r04-rf01-analog-index');
  const r05ReferenceDoc = r05.firstDocOfDir('reference/r05-rf01-wireless-index');
  const r06ReferenceDoc = r06.firstDocOfDir('reference/r06-rf01-rtos-index');
  const r07ReferenceDoc = r07.firstDocOfDir('reference/r07-rf01-storage-index');
  const r08ReferenceDoc = r08.firstDocOfDir('reference/r08-rf01-media-index');
  const r02ReferenceRoute = r02.routeOfDocId(r02ReferenceDoc) || '/docs/reference/';
  const r03ReferenceRoute = r03.routeOfDocId(r03ReferenceDoc) || '/docs/reference/';
  const r04ReferenceRoute = r04.routeOfDocId(r04ReferenceDoc) || '/docs/reference/';
  const r05ReferenceRoute = r05.routeOfDocId(r05ReferenceDoc) || '/docs/reference/';
  const r06ReferenceRoute = r06.routeOfDocId(r06ReferenceDoc) || '/docs/reference/';
  const r07ReferenceRoute = r07.routeOfDocId(r07ReferenceDoc) || '/docs/reference/';
  const r08ReferenceRoute = r08.routeOfDocId(r08ReferenceDoc) || '/docs/reference/';
  const d01QuickDoc = r01.firstDocOfPrefix('ai-coding/d01');
  const d02QuickDoc = r01.firstDocOfPrefix('ai-coding/d02');
  const platformIndexDoc = r01.safeDoc('cheatsheets/platforms/index');
  const r01ReferenceEntry = r01.firstDocOfPrefix('reference/r01-rf01');
  const aiIndexDoc = r01.safeDoc('ai-coding/index');

  const extraDocIds = [
    'software/index',
    'hardware/index',
    'reference/index',
    'reference/pinout',
    'reference/error-codes',
    'subjects/index',
    'subjects/math/index',
    'subjects/physics/index',
    'subjects/chemistry/index',
    'subjects/chinese/index',
    'subjects/english/index',
    'subjects/biology/index',
    'subjects/history/index',
    'subjects/geography/index',
    'subjects/politics/index',
    aiIndexDoc,
    d01QuickDoc,
    d02QuickDoc,
    platformIndexDoc,
    r01ReferenceEntry,
    r02ReferenceDoc,
    r03ReferenceDoc,
    r04ReferenceDoc,
    r05ReferenceDoc,
    r06ReferenceDoc,
    r07ReferenceDoc,
    r08ReferenceDoc,
  ].filter(Boolean);
  for (const id of extraDocIds) neededIds.add(id);

  const missing = [...neededIds].filter((id) => !docsById.has(id));
  if (missing.length) {
    throw new Error(`sidebar/navbar references missing docs (${missing.length}): ${missing.slice(0, 20).join(', ')}`);
  }

  // Read labels for needed docs.
  const labels = new Map();
  let multiLineTitles = 0;
  for (const id of neededIds) {
    const d = docsById.get(id);
    const fm = readFrontmatter(d.abs);
    if (fm.title && /^[|>]/.test(fm.title)) multiLineTitles++;
    const label = fm.sidebar_label || fm.title || d.stem;
    labels.set(id, label);
  }
  const labelSecs = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(`[nav] scanned ${docs.length} docs, read labels for ${neededIds.size} (${labelSecs}s)`);

  function docItem(id, labelOverride) {
    const d = docsById.get(id);
    if (!d) throw new Error(`unknown doc id: ${id}`);
    return {type: 'doc', id, href: d.urlEnc, label: labelOverride || labels.get(id) || d.stem};
  }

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
          const cat = {
            type: 'category',
            label: it.label,
            collapsed: it.collapsed !== undefined ? !!it.collapsed : true,
          };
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
  for (const d of docs) {
    pages[d.urlEnc] = {sidebar: null, prev: null, next: null};
  }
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

  // Record the category index path for each doc in its assigned sidebar so
  // templates can expand only the active path (full sidebars have 30k+ items).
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

  // Navbar / footer mirroring docusaurus.config.ts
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

  const navbar = {
    title: 'chennet 的学习站',
    logo: {src: '/img/logo.svg', alt: 'chennet 的学习站'},
    items: [
      {
        type: 'dropdown',
        label: '软件编程',
        items: [
          docNav('software/index', '软件总览'),
          sideNav('pythonSidebar', 'Python'),
          sideNav('cSidebar', 'C 语言'),
          sideNav('cppSidebar', 'C++'),
          sideNav('rustTutorialSidebar', 'Rust 教程专栏（1,730 节）'),
        ],
      },
      {
        type: 'dropdown',
        label: '硬件开发',
        items: [
          docNav('hardware/index', '硬件总览'),
          sideNav('espSidebar', 'ESP32'),
          sideNav('stmSidebar', 'STM32'),
          sideNav('linuxSidebar', 'Linux'),
          sideNav('othersSidebar', '其他芯片'),
          toNav('/docs/quickstart/', '快速上手'),
          toNav('/docs/course/', '完整教程'),
        ],
      },
      {
        type: 'dropdown',
        label: 'AI 辅助开发',
        items: [
          aiIndexDoc ? docNav(aiIndexDoc, '模块总览') : toNav('/docs/ai-coding/', '模块总览'),
          d01QuickDoc ? docNav(d01QuickDoc, 'D01 工具选型') : toNav('/docs/ai-coding/', 'D01 工具选型'),
          d02QuickDoc ? docNav(d02QuickDoc, 'D02 提示工程') : toNav('/docs/ai-coding/', 'D02 提示工程'),
          sideNav('aiSidebar', '全部 AI 模块（D01–D20）'),
        ],
      },
      {
        type: 'dropdown',
        label: '速查表',
        items: [
          docNav('reference/index', '速查表总览'),
          docNav('reference/pinout', '引脚映射'),
          docNav('reference/error-codes', '错误码速查'),
          r02ReferenceDoc
            ? docNav(r02ReferenceDoc, 'GPIO/中断/定时器速查')
            : toNav(r02ReferenceRoute, 'GPIO/中断/定时器速查'),
          r03ReferenceDoc
            ? docNav(r03ReferenceDoc, '通信总线 I2C/SPI/UART/CAN 速查')
            : toNav(r03ReferenceRoute, '通信总线速查'),
          r04ReferenceDoc
            ? docNav(r04ReferenceDoc, '模拟/电源/电机/电池速查')
            : toNav(r04ReferenceRoute, '模拟/电源/电机/电池速查'),
          r05ReferenceDoc
            ? docNav(r05ReferenceDoc, '无线/网络/协议速查')
            : toNav(r05ReferenceRoute, '无线/网络/协议速查'),
          r06ReferenceDoc
            ? docNav(r06ReferenceDoc, 'RTOS/并发/调度速查')
            : toNav(r06ReferenceRoute, 'RTOS/并发/调度速查'),
          r07ReferenceDoc
            ? docNav(r07ReferenceDoc, '存储/文件系统/OTA 速查')
            : toNav(r07ReferenceRoute, '存储/文件系统/OTA 速查'),
          r08ReferenceDoc
            ? docNav(r08ReferenceDoc, '显示/音频/摄像头/边缘 AI 速查')
            : toNav(r08ReferenceRoute, '显示/音频/摄像头/边缘 AI 速查'),
          platformIndexDoc
            ? docNav(platformIndexDoc, '多平台硬件速查表（26,640 张）')
            : r01ReferenceEntry
              ? docNav(r01ReferenceEntry, '速查表入口')
              : null,
          sideNav('referenceSidebar', '全部速查表'),
        ].filter(Boolean),
      },
      {
        type: 'dropdown',
        label: '学科',
        items: [
          docNav('subjects/index', '学科总览'),
          sideNav('subjectsSidebar', '数学 / 物理 / 化学'),
          docNav('subjects/math/index', '数学'),
          docNav('subjects/physics/index', '物理'),
          docNav('subjects/chemistry/index', '化学'),
          docNav('subjects/chinese/index', '语文'),
          docNav('subjects/english/index', '英语'),
          docNav('subjects/biology/index', '生物'),
          docNav('subjects/history/index', '历史'),
          docNav('subjects/geography/index', '地理'),
          docNav('subjects/politics/index', '思想政治'),
        ],
      },
      toNav('/docs/reference/examples', '参考示例'),
    ],
  };

  const footerColumns = [
    {
      title: '软件编程',
      links: [
        toNav('/docs/software/python/', 'Python'),
        toNav('/docs/software/c/', 'C 语言'),
        toNav('/docs/software/cpp/', 'C++'),
        toNav('/docs/software/rust/', 'Rust 教程专栏（1,730 节）'),
      ],
    },
    {
      title: '硬件开发',
      links: [
        toNav('/docs/hardware/esp/', 'ESP 系列'),
        toNav('/docs/hardware/stm/', 'STM 系列'),
        toNav('/docs/hardware/linux/', 'Linux 系列'),
      ],
    },
    {
      title: '快速上手',
      links: [
        toNav('/docs/quickstart/board', '开始前避坑'),
        toNav('/docs/quickstart/driver-setup', '装驱动认出板子'),
        toNav('/docs/quickstart/mixly-setup', '装米思齐跑通第一个'),
        toNav('/docs/quickstart/debug', '串口与调试'),
      ],
    },
    {
      title: '其他专栏',
      links: [
        toNav('/docs/chips/', '其他芯片'),
        toNav('/docs/ai-coding/', 'AI 辅助开发'),
        toNav('/docs/course/', '完整教程'),
        toNav('/docs/quickstart/', '快速上手'),
      ],
    },
    {
      title: '资源',
      links: [
        toNav('/docs/reference/examples', '参考示例库'),
        toNav('/docs/reference/error-codes', '错误码速查'),
        toNav('/docs/reference/pinout', '引脚映射'),
        toNav(r02ReferenceRoute, 'GPIO/中断/定时器速查'),
        toNav(r03ReferenceRoute, '通信总线 I2C/SPI/UART/CAN 速查'),
        toNav(r04ReferenceRoute, '模拟/电源/电机/电池速查'),
        toNav(r05ReferenceRoute, '无线/网络/协议速查'),
        toNav(r06ReferenceRoute, 'RTOS/并发/调度速查'),
        toNav(r07ReferenceRoute, '存储/文件系统/OTA 速查'),
        toNav(r08ReferenceRoute, '显示/音频/摄像头/边缘 AI 速查'),
        ...(platformIndexDoc
          ? [toNav('/docs/cheatsheets/platforms/', '多平台硬件速查表')]
          : r01ReferenceEntry
            ? [toNav('/docs/reference/', '速查表入口')]
            : []),
      ],
    },
    {
      title: '联系',
      links: [{label: '邮箱 chq201019@163.com', href: 'mailto:chq201019@163.com'}],
    },
  ];
  const footer = {
    style: 'dark',
    columns: footerColumns,
    copyright: `Copyright © ${new Date().getFullYear()} study.chennet.dpdns.org · Built with Hugo.`,
  };

  // Validate internal navbar/footer hrefs against known doc URLs.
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
  };
  fs.mkdirSync(DATA_DIR, {recursive: true});
  fs.writeFileSync(OUT_FILE, JSON.stringify(nav), 'utf8');
  const sizeMb = (fs.statSync(OUT_FILE).size / 1024 / 1024).toFixed(1);
  const secs = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(
    `[nav] ${Object.keys(sidebarTrees).length} sidebars, ${docs.length} pages, duplicate sidebar docs: ${duplicateAssignments}, nav.json ${sizeMb}MB (${secs}s, multiline titles: ${multiLineTitles})`,
  );
}

main();
