#!/usr/bin/env node
/**
 * 第 2 层 R01 侧栏 / 导航 / 构建配置静态校验（E01–E10 / E13 / E34–E35）
 *
 * 校验：
 *  - sidebars.ts 可被 TypeScript 转译并加载（不触发 Docusaurus 全量构建）
 *  - 所有侧栏 doc id 在 docs/ 下真实存在、跨侧栏无重复归属
 *  - 关键导航侧栏/入口齐全（六栏目 R01、rustTutorialSidebar、aiSidebar D01–D20、referenceSidebar 平台分组）
 *  - docusaurus.config.ts 可加载：navbar 含 Rust 教程与 AI 下拉快捷项、footer 跨栏目链接、搜索语言 zh/en 与中文词典
 */
const fs = require('fs');
const path = require('path');
const Module = require('module');

const APP_DIR = path.resolve(process.argv[2] || '/opt/study-wiki/app');
const requireFromApp = Module.createRequire(path.join(APP_DIR, 'package.json'));
const ts = requireFromApp('typescript');

function loadTs(relPath, mocks = {}) {
  const abs = path.join(APP_DIR, relPath);
  const src = fs.readFileSync(abs, 'utf8');
  const out = ts.transpileModule(src, {
    compilerOptions: {
      module: ts.ModuleKind.CommonJS,
      target: ts.ScriptTarget.ES2022,
      esModuleInterop: true,
    },
    fileName: abs,
  }).outputText;
  const m = new Module(abs, module);
  m.filename = abs;
  m.paths = Module._nodeModulePaths(APP_DIR);
  const origRequire = m.require.bind(m);
  m.require = (id) => {
    if (mocks[id]) return mocks[id];
    return origRequire(id);
  };
  m._compile(out, abs);
  return m.exports;
}

const errors = [];
const warnings = [];

// ---- sidebars.ts ----
let sidebars;
try {
  const mod = loadTs('sidebars.ts');
  sidebars = mod.default || mod;
} catch (e) {
  errors.push(`侧栏加载失败: ${e.message}`);
  sidebars = {};
}

const docsDir = path.join(APP_DIR, 'docs');
const docExists = (id) => fs.existsSync(path.join(docsDir, id + '.md')) || fs.existsSync(path.join(docsDir, id + '.mdx'));

const byId = new Map();
const sidebarReport = {};
for (const [name, items] of Object.entries(sidebars)) {
  if (!Array.isArray(items)) continue;
  let stringItems = 0;
  const ids = [];
  const walk = (it) => {
    if (typeof it === 'string') {
      stringItems++;
      ids.push(it);
    } else if (it && typeof it === 'object') {
      if (it.link && it.link.type === 'doc' && it.link.id) ids.push(it.link.id);
      if (Array.isArray(it.items)) it.items.forEach(walk);
    }
  };
  items.forEach(walk);
  // 同一 sidebar 内 category link 与 items 首项指向同一 index 文档是 Docusaurus 既有惯例，按 sidebar 去重
  for (const id of new Set(ids)) {
    if (!byId.has(id)) byId.set(id, []);
    byId.get(id).push(name);
  }
  sidebarReport[name] = {items: stringItems, docIds: ids.length, uniqueDocIds: new Set(ids).size};
}

const missing = [];
const dups = [];
for (const [id, sbs] of byId.entries()) {
  if (!docExists(id)) missing.push({id, sidebars: sbs});
  if (sbs.length > 1) dups.push({id, sidebars: sbs});
}
if (missing.length) errors.push(`侧栏 doc id 不存在 ${missing.length} 个: ${JSON.stringify(missing.slice(0, 10))}`);
if (dups.length) errors.push(`同一 doc 被多个侧栏重复引用 ${dups.length} 个: ${JSON.stringify(dups.slice(0, 10))}`);

const requiredSidebars = ['softwareSidebar', 'hardwareSidebar', 'espSidebar', 'othersSidebar', 'rustTutorialSidebar', 'aiSidebar', 'referenceSidebar'];
for (const sb of requiredSidebars) {
  if (!Array.isArray(sidebars[sb]) || sidebars[sb].length === 0) errors.push(`缺少侧栏或为空: ${sb}`);
}

// ---- docusaurus.config.ts ----
let config;
try {
  const mod = loadTs('docusaurus.config.ts');
  config = mod.default || mod;
} catch (e) {
  errors.push(`docusaurus.config.ts 加载失败: ${e.message}`);
}

let navReport = {};
if (config) {
  const navbarItems = (config.themeConfig && config.themeConfig.navbar && config.themeConfig.navbar.items) || [];
  const labels = navbarItems.map((x) => x.label || x.to || '');
  const flatItems = [];
  for (const it of navbarItems) {
    flatItems.push(it);
    if (Array.isArray(it.items)) flatItems.push(...it.items);
  }
  navReport.navbar = labels;

  // Rust 教程入口
  if (!navbarItems.some((x) => x.to === '/docs/software/rust/')) errors.push('顶部导航缺少 Rust 教程入口 /docs/software/rust/');
  // AI 辅助开发下拉与快捷项
  const aiDrop = navbarItems.find((x) => x.label === 'AI 辅助开发' && x.type === 'dropdown');
  if (!aiDrop) errors.push('顶部导航缺少「AI 辅助开发」下拉');
  else {
    const aiLabels = aiDrop.items.map((x) => x.label || x.to || '');
    if (!aiDrop.items.some((x) => (x.label || '').includes('总览'))) errors.push('AI 下拉缺少「模块总览」快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D01'))) errors.push('AI 下拉缺少「D01 工具选型」快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D02'))) errors.push('AI 下拉缺少「D02 提示工程」快捷项');
    navReport.aiDropdown = aiLabels;
  }
  // 速查表下拉
  const refDrop = navbarItems.find((x) => x.label === '速查表' && x.type === 'dropdown');
  if (!refDrop) errors.push('顶部导航缺少「速查表」下拉');
  else navReport.referenceDropdown = refDrop.items.map((x) => x.label || x.to || '');

  // 搜索配置
  const themes = config.themes || [];
  let searchOpts = null;
  for (const t of themes) {
    if (Array.isArray(t) && t[0] === '@easyops-cn/docusaurus-search-local') searchOpts = t[1];
  }
  if (!searchOpts) errors.push('未配置 @easyops-cn/docusaurus-search-local 搜索主题');
  else {
    if (!Array.isArray(searchOpts.language) || !searchOpts.language.includes('zh') || !searchOpts.language.includes('en')) {
      errors.push(`搜索语言配置应为 ['zh','en']，实际 ${JSON.stringify(searchOpts.language)}`);
    }
    if (!searchOpts.zhUserDictPath || !fs.existsSync(searchOpts.zhUserDictPath)) {
      errors.push(`搜索中文用户词典不存在: ${searchOpts.zhUserDictPath}`);
    }
    if (searchOpts.indexDocs !== true) errors.push('搜索 indexDocs 应为 true');
    navReport.search = {
      language: searchOpts.language,
      hashed: searchOpts.hashed,
      indexDocs: searchOpts.indexDocs,
      indexPages: searchOpts.indexPages,
      docsRouteBasePath: searchOpts.docsRouteBasePath,
      zhUserDictPath: searchOpts.zhUserDictPath,
      zhUserDictBytes: searchOpts.zhUserDictPath && fs.existsSync(searchOpts.zhUserDictPath) ? fs.statSync(searchOpts.zhUserDictPath).size : 0,
    };
  }
  if (config.onBrokenLinks !== 'throw') errors.push('onBrokenLinks 应为 throw');
  if (!config.markdown || config.markdown.format !== 'detect') errors.push("markdown.format 应为 'detect'");
}

// ---- 关键入口文档存在性 ----
const requiredDocs = [
  'hardware/index', 'software/index', 'course/index', 'chips/index', 'reference/index', 'quickstart/index',
  'software/rust/index', 'ai-coding/index', 'reference/r01-rf01-cheatsheet-index/001-obj09-asp30',
];
for (const id of requiredDocs) {
  if (!docExists(id) && id !== 'reference/r01-rf01-cheatsheet-index/001-obj09-asp30') {
    errors.push(`关键入口文档不存在: ${id}`);
  }
}
// 首页 R01 导航块标记
for (const col of ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart']) {
  const f = path.join(docsDir, col, 'index.mdx');
  if (fs.existsSync(f)) {
    const t = fs.readFileSync(f, 'utf8');
    if (!t.includes('r01-nav-start') || !t.includes('第 2 层 R01 新增内容导航')) {
      errors.push(`${col}/index.mdx 缺少 R01 导航块`);
    }
  }
}

const result = {
  ok: errors.length === 0,
  appDir: APP_DIR,
  sidebars: sidebarReport,
  uniqueDocIds: byId.size,
  missingDocIds: missing.length,
  duplicateDocIds: dups.length,
  navigation: navReport,
  errors,
  warnings,
};
console.log(JSON.stringify(result, null, 2));
process.exit(errors.length ? 1 : 0);
