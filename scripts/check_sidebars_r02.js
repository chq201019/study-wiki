#!/usr/bin/env node
/**
 * 第 2 层 R02 侧栏 / 导航 / 搜索配置静态校验（E01–E10 / E13 / E35）
 * - 不触发 Docusaurus 全量构建：TypeScript 转译加载 sidebars.ts 与 docusaurus.config.ts
 * - 校验所有侧栏 doc id 存在、跨侧栏无重复、R02 内容均可达
 * - 校验顶部导航/页脚/搜索配置/首页 R02 导航块
 * - 校验 Rust R02 入口计数与章节索引、平台 R02 索引与 manifest 一致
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
    compilerOptions: {module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022, esModuleInterop: true},
    fileName: abs,
  }).outputText;
  const m = new Module(abs, module);
  m.filename = abs;
  m.paths = Module._nodeModulePaths(APP_DIR);
  const origRequire = m.require.bind(m);
  m.require = (id) => (mocks[id] ? mocks[id] : origRequire(id));
  m._compile(out, abs);
  return m.exports;
}

const errors = [];
const warnings = [];
const docsDir = path.join(APP_DIR, 'docs');
const docExists = (id) => fs.existsSync(path.join(docsDir, id + '.md')) || fs.existsSync(path.join(docsDir, id + '.mdx'));

function listDocs(dirRel) {
  const base = path.join(docsDir, dirRel);
  const out = [];
  if (!fs.existsSync(base)) return out;
  const walk = (d) => {
    for (const e of fs.readdirSync(d, {withFileTypes: true})) {
      if (e.name.startsWith('.') || e.name.startsWith('_')) continue;
      if (e.isDirectory()) walk(path.join(d, e.name));
      else if (e.isFile() && /\.(md|mdx)$/i.test(e.name)) {
        out.push(path.relative(docsDir, path.join(d, e.name)).replace(/\\/g, '/').replace(/\.(md|mdx)$/i, ''));
      }
    }
  };
  walk(base);
  return out;
}

let r02;
try {
  r02 = require(path.join(APP_DIR, 'scripts', 'r02_structure.js'));
} catch (e) {
  errors.push(`r02_structure.js 加载失败: ${e.message}`);
}

let sidebars = {};
try {
  const mod = loadTs('sidebars.ts');
  sidebars = mod.default || mod;
} catch (e) {
  errors.push(`侧栏加载失败: ${e.message}`);
}

const byId = new Map();
const sidebarReport = {};
const sidebarDocSets = {};
const sidebarLabels = {};
for (const [name, items] of Object.entries(sidebars)) {
  if (!Array.isArray(items)) continue;
  let stringItems = 0;
  const ids = [];
  const labels = [];
  const walk = (it) => {
    if (typeof it === 'string') {
      stringItems++;
      ids.push(it);
    } else if (it && typeof it === 'object') {
      if (it.label) labels.push(String(it.label));
      if (it.link && it.link.type === 'doc' && it.link.id) ids.push(it.link.id);
      if (Array.isArray(it.items)) it.items.forEach(walk);
    }
  };
  items.forEach(walk);
  for (const id of new Set(ids)) {
    if (!byId.has(id)) byId.set(id, []);
    byId.get(id).push(name);
  }
  sidebarReport[name] = {items: stringItems, docIds: ids.length, uniqueDocIds: new Set(ids).size};
  sidebarDocSets[name] = new Set(ids);
  sidebarLabels[name] = labels.join('\n');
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

// ---- R02 六栏目侧栏覆盖与计数 ----
const colSidebarMap = {hardware: 'hardwareSidebar', software: 'softwareSidebar', course: 'espSidebar', chips: 'othersSidebar', reference: 'referenceSidebar', quickstart: 'espSidebar'};
const r02Coverage = {};
if (r02) {
  for (const col of ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart']) {
    const dirs = r02.listR02ColumnDirs(col);
    const sbName = colSidebarMap[col];
    const docSet = sidebarDocSets[sbName] || new Set();
    let expected = 0;
    const missingIds = [];
    for (const d of dirs) {
      for (const id of d.ids) {
        expected++;
        if (!docSet.has(id)) missingIds.push(id);
      }
    }
    r02Coverage[col] = {dirs: dirs.length, expected, included: expected - missingIds.length, missing: missingIds.length};
    if (!dirs.length) errors.push(`R02 ${col} 未找到 r02-* 目录`);
    if (missingIds.length) errors.push(`R02 ${col} 侧栏缺少 ${missingIds.length} 篇（例：${missingIds.slice(0, 3).join(', ')}）`);
    if (!sidebarLabels[sbName].includes('R02 新增与深化')) errors.push(`${sbName} 缺少 R02 新增与深化分组`);
  }
  // Rust R02 侧栏覆盖（章节 r02-s*/支撑页 + r02 专题索引 + 5 专题目录）
  const rustDocs = listDocs('software/rust');
  const rustR02 = rustDocs.filter((id) => /(^|\/)r02-/.test(id));
  const rustSet = sidebarDocSets.rustTutorialSidebar || new Set();
  const rustMissing = rustR02.filter((id) => !rustSet.has(id));
  r02Coverage.rust = {r02_docs: rustR02.length, included: rustR02.length - rustMissing.length, missing: rustMissing.length};
  if (rustR02.length !== 825) errors.push(`Rust R02 文件数 ${rustR02.length} != 825（820 正文 + 5 专题索引）`);
  if (rustMissing.length) errors.push(`rustTutorialSidebar 缺少 ${rustMissing.length} 个 R02 文档（例：${rustMissing.slice(0, 5).join(', ')}）`);
  if (!sidebarLabels.rustTutorialSidebar.includes('专题 X-01–X-05 · R02 新增（240 节）')) errors.push('rustTutorialSidebar 缺少 R02 专题分组或计数不是 240');
  // 平台 R02 侧栏覆盖
  const allPlatformDocs = listDocs('cheatsheets/platforms').filter((id) => !/(^|\/)index$/.test(id));
  const r02PlatformDocs = allPlatformDocs.filter((id) => /\/r02-/.test(id));
  const refSet = sidebarDocSets.referenceSidebar || new Set();
  const platMissing = r02PlatformDocs.filter((id) => !refSet.has(id));
  r02Coverage.platforms = {r02_sheets: r02PlatformDocs.length, included: r02PlatformDocs.length - platMissing.length, missing: platMissing.length};
  if (r02PlatformDocs.length !== 3330) errors.push(`平台 R02 速查表 ${r02PlatformDocs.length} != 3330`);
  if (platMissing.length) errors.push(`referenceSidebar 缺少 ${platMissing.length} 张 R02 速查表`);
  if (!sidebarLabels.referenceSidebar.includes('R02 GPIO / 中断 / 定时器主题入口')) errors.push('referenceSidebar 缺少 R02 GPIO/中断/定时器主题入口');
  // AI 侧栏覆盖现有全部页面（R02 落盘后自动随之覆盖）
  const aiDocs = listDocs('ai-coding');
  const aiSet = sidebarDocSets.aiSidebar || new Set();
  const aiMissing = aiDocs.filter((id) => !aiSet.has(id));
  r02Coverage.ai = {docs: aiDocs.length, included: aiDocs.length - aiMissing.length, missing: aiMissing.length};
  if (aiMissing.length) errors.push(`aiSidebar 缺少 ${aiMissing.length} 个 AI 文档（例：${aiMissing.slice(0, 5).join(', ')}）`);
}

// ---- docusaurus.config.ts ----
let config = null;
try {
  const mod = loadTs('docusaurus.config.ts');
  config = mod.default || mod;
} catch (e) {
  errors.push(`docusaurus.config.ts 加载失败: ${e.message}`);
}
const navReport = {};
if (config) {
  const navbarItems = (config.themeConfig && config.themeConfig.navbar && config.themeConfig.navbar.items) || [];
  navReport.navbar = navbarItems.map((x) => x.label || x.to || '');
  if (!navbarItems.some((x) => x.to === '/docs/software/rust/')) errors.push('顶部导航缺少 Rust 教程入口 /docs/software/rust/');
  const aiDrop = navbarItems.find((x) => x.label === 'AI 辅助开发' && x.type === 'dropdown');
  if (!aiDrop) errors.push('顶部导航缺少「AI 辅助开发」下拉');
  else {
    navReport.aiDropdown = aiDrop.items.map((x) => x.label || x.to || '');
    if (!aiDrop.items.some((x) => (x.label || '').includes('总览'))) errors.push('AI 下拉缺少「模块总览」快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D01'))) errors.push('AI 下拉缺少 D01 快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D02'))) errors.push('AI 下拉缺少 D02 快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R02'))) errors.push('AI 下拉缺少 R02 专题入口');
  }
  const refDrop = navbarItems.find((x) => x.label === '速查表' && x.type === 'dropdown');
  if (!refDrop) errors.push('顶部导航缺少「速查表」下拉');
  else {
    navReport.referenceDropdown = refDrop.items.map((x) => x.label || x.to || '');
    if (!refDrop.items.some((x) => (x.label || '').includes('R02'))) errors.push('速查表下拉缺少 R02 入口');
    if (!refDrop.items.some((x) => (x.label || '').includes('R01+R02'))) errors.push('速查表下拉缺少平台 R01+R02 速查表入口');
    for (const it of refDrop.items) {
      if (it.type === 'doc' && it.docId && !docExists(it.docId)) errors.push(`速查表下拉死链 docId: ${it.docId}`);
    }
  }
  // footer 链接存在性
  const footerLinks = [];
  for (const col of ((config.themeConfig && config.themeConfig.footer && config.themeConfig.footer.links) || [])) {
    for (const it of (col.items || [])) footerLinks.push(it);
  }
  navReport.footerCount = footerLinks.length;
  if (!footerLinks.some((x) => (x.label || '').includes('R01+R02'))) errors.push('footer 缺少 R01+R02 入口标签');
  if (!footerLinks.some((x) => (x.label || '').includes('R02 GPIO'))) errors.push('footer 缺少 R02 GPIO/中断/定时器速查入口');
  for (const it of footerLinks) {
    if (it.to && it.to.startsWith('/docs/') && !it.to.startsWith('/docs/cheatsheets/') && !it.to.startsWith('/docs/subjects/')) {
      const route = it.to.replace(/^\/docs\//, '').replace(/\/$/, '');
      if (route && !docExists(route) && !docExists(route + '/index')) {
        // 仅当路径不是目录型入口时警告
        const p = path.join(docsDir, route);
        if (!fs.existsSync(p)) warnings.push(`footer 链接可能无对应文档: ${it.to}`);
      }
    }
  }
  // 搜索配置
  let searchOpts = null;
  for (const t of (config.themes || [])) {
    if (Array.isArray(t) && t[0] === '@easyops-cn/docusaurus-search-local') searchOpts = t[1];
  }
  if (!searchOpts) errors.push('未配置 @easyops-cn/docusaurus-search-local 搜索主题');
  else {
    if (!Array.isArray(searchOpts.language) || !searchOpts.language.includes('zh') || !searchOpts.language.includes('en')) {
      errors.push(`搜索语言配置应为 ['zh','en']，实际 ${JSON.stringify(searchOpts.language)}`);
    }
    if (!searchOpts.zhUserDictPath || !fs.existsSync(searchOpts.zhUserDictPath)) {
      errors.push(`搜索中文用户词典不存在: ${searchOpts.zhUserDictPath}`);
    } else {
      const dict = fs.readFileSync(searchOpts.zhUserDictPath, 'utf8');
      const r02Terms = ['EXTI', 'GPIOTE', '输入捕获', '低功耗唤醒', '看门狗', 'GPIO', 'PWM', 'NVIC', '定时器', '中断', '消抖', 'RTC', 'LPTIM', 'HRTIM', 'libgpiod'];
      const missingTerms = r02Terms.filter((w) => !dict.includes(w));
      navReport.dictMissingR02Terms = missingTerms;
      if (missingTerms.length) errors.push(`中文词典缺少 R02 术语: ${missingTerms.join(', ')}`);
    }
    if (searchOpts.indexDocs !== true) errors.push('搜索 indexDocs 应为 true');
    navReport.search = {language: searchOpts.language, hashed: searchOpts.hashed, indexDocs: searchOpts.indexDocs,
      indexPages: searchOpts.indexPages, docsRouteBasePath: searchOpts.docsRouteBasePath,
      zhUserDictBytes: searchOpts.zhUserDictPath && fs.existsSync(searchOpts.zhUserDictPath) ? fs.statSync(searchOpts.zhUserDictPath).size : 0};
  }
  if (config.onBrokenLinks !== 'throw') errors.push('onBrokenLinks 应为 throw');
  if (!config.markdown || config.markdown.format !== 'detect') errors.push("markdown.format 应为 'detect'");
}

// ---- 首页 R01/R02 导航块标记 ----
for (const col of ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart']) {
  const f = path.join(docsDir, col, 'index.mdx');
  if (!fs.existsSync(f)) { errors.push(`缺少 ${col}/index.mdx`); continue; }
  const t = fs.readFileSync(f, 'utf8');
  if (!t.includes('r01-nav-start') || !t.includes('第 2 层 R01 新增内容导航')) errors.push(`${col}/index.mdx 缺少 R01 导航块`);
  const cStart = (t.match(/r02-nav-start/g) || []).length;
  const cEnd = (t.match(/r02-nav-end/g) || []).length;
  if (cStart !== 1 || cEnd !== 1) errors.push(`${col}/index.mdx R02 导航块标记数量异常 start=${cStart} end=${cEnd}`);
  if (!t.includes('第 2 层 R02 新增内容导航（GPIO / 中断 / 定时器）')) errors.push(`${col}/index.mdx 缺少 R02 导航块标题`);
}

// ---- E07 Rust 总入口/章索引计数核验 ----
function parseRustCounts() {
  const root = path.join(docsDir, 'software/rust');
  const idxText = fs.existsSync(path.join(root, 'index.mdx')) ? fs.readFileSync(path.join(root, 'index.mdx'), 'utf8') : '';
  const actual = {};
  const actualChapters = {};
  for (const dir of fs.readdirSync(root, {withFileTypes: true}).filter((e) => e.isDirectory()).map((e) => e.name)) {
    const files = fs.readdirSync(path.join(root, dir)).filter((f) => /\.(md|mdx)$/i.test(f) && !/^index\./.test(f));
    actual[dir] = files.length;
    if (/^c\d{2}-/.test(dir)) {
      const r01 = files.filter((f) => !/^r02-/.test(f)).length;
      const r02 = files.filter((f) => /^r02-/.test(f)).length;
      actualChapters[dir] = {r01, r02, total: files.length};
    }
  }
  const totalContent = Object.entries(actual).filter(([d]) => /^(c\d{2}-|r0[12]-)/.test(d)).reduce((s, [, n]) => s + n, 0);
  const r01Total = Object.entries(actual).filter(([d]) => /^c\d{2}-/.test(d)).reduce((s, [d]) => s + actualChapters[d].r01, 0) + Object.entries(actual).filter(([d]) => /^r01-/.test(d)).reduce((s, [, n]) => s + n, 0);
  const r02Total = Object.entries(actual).filter(([d]) => /^c\d{2}-/.test(d)).reduce((s, [d]) => s + actualChapters[d].r02, 0) + Object.entries(actual).filter(([d]) => /^r02-/.test(d)).reduce((s, [, n]) => s + n, 0);
  const result = {actual, actualChapters, totalContent, r01Total, r02Total, chapterIndexMismatches: [], rootTableMismatches: []};
  for (const [dir, c] of Object.entries(actualChapters)) {
    const cid = dir.slice(0, 3).toUpperCase();
    const m = idxText.match(new RegExp(`^\\| ${cid} \\|[^\\n]*\\| (\\d+) \\| (\\d+) \\| (\\d+) \\|`, 'm'));
    if (!m) result.rootTableMismatches.push(`${cid}: 总入口表缺少行`);
    else {
      const [r1, r2, tot] = [parseInt(m[1]), parseInt(m[2]), parseInt(m[3])];
      if (r1 !== c.r01 || r2 !== c.r02 || tot !== c.total) result.rootTableMismatches.push(`${cid}: 表=${r1}/${r2}/${tot} 实际=${c.r01}/${c.r02}/${c.total}`);
    }
    const chIdx = path.join(root, dir, 'index.mdx');
    if (!fs.existsSync(chIdx)) { result.chapterIndexMismatches.push(`${dir}: 缺少 index.mdx`); continue; }
    const t = fs.readFileSync(chIdx, 'utf8');
    if (!t.includes('R02')) result.chapterIndexMismatches.push(`${dir}: 章索引缺少 R02 入口`);
    const mm = [...t.matchAll(/^\| 合计 \| (\d+) \|/gm)];
    if (!mm.length) result.chapterIndexMismatches.push(`${dir}: 章索引缺少累计合计行`);
    else {
      const stated = parseInt(mm[mm.length - 1][1]);
      if (stated !== c.total) result.chapterIndexMismatches.push(`${dir}: 章索引合计=${stated} 实际=${c.total}`);
    }
  }
  const topicIds = [['X-01', 'labs'], ['X-02', 'errors'], ['X-03', 'api'], ['X-04', 'exercises'], ['X-05', 'toolchain']];
  for (const [cid, name] of topicIds) {
    const r01Key = `r01-${name}`, r02Key = `r02-${name}`;
    const rowLine = idxText.split('\n').find((l) => l.startsWith(`| ${cid} |`) && l.includes('专题'));
    if (!rowLine) { result.rootTableMismatches.push(`${cid}: 总入口表缺少专题行`); continue; }
    const nums = [...rowLine.matchAll(/\|\s*(\d+)\s*(?=\|)/g)].map((m) => parseInt(m[1]));
    const [r1, r2, tot] = nums.slice(-3);
    const a1 = actual[r01Key] || 0, a2 = actual[r02Key] || 0;
    if (r1 !== a1 || r2 !== a2 || tot !== a1 + a2) {
      result.rootTableMismatches.push(`${cid}: 表=${r1}/${r2}/${tot} 实际=${a1}/${a2}/${a1 + a2}`);
    }
  }
  if (!idxText.includes('1,640')) result.rootTableMismatches.push('总入口缺少累计 1,640 节');
  if (result.totalContent !== 1640) result.rootTableMismatches.push(`Rust 内容页总数 ${result.totalContent} != 1640`);
  if (result.r01Total !== 820 || result.r02Total !== 820) result.rootTableMismatches.push(`Rust 分轮 ${result.r01Total}/${result.r02Total} != 820/820`);
  return result;
}
let rustCounts = null;
try {
  rustCounts = parseRustCounts();
  if (rustCounts.rootTableMismatches.length) errors.push(...rustCounts.rootTableMismatches.slice(0, 10));
  if (rustCounts.chapterIndexMismatches.length) errors.push(...rustCounts.chapterIndexMismatches.slice(0, 10));
} catch (e) {
  errors.push(`Rust 入口计数校验异常: ${e.message}`);
}

// ---- 平台 R02 索引/manifest 核验 ----
const platformCheck = {};
try {
  const mf = path.join(docsDir, 'cheatsheets/platforms/r02-manifest.json');
  if (!fs.existsSync(mf)) errors.push('缺少 docs/cheatsheets/platforms/r02-manifest.json');
  else {
    const m = JSON.parse(fs.readFileSync(mf, 'utf8'));
    const r02Sheets = listDocs('cheatsheets/platforms').filter((id) => /\/r02-/.test(id) && !/\/r02-manifest$/.test(id));
    platformCheck.manifest_total = m.total_sheets;
    platformCheck.actual_r02 = r02Sheets.length;
    if (m.total_sheets !== 3330 || r02Sheets.length !== 3330) errors.push(`平台 R02 manifest/实际计数异常: ${m.total_sheets}/${r02Sheets.length}`);
    const idxRoot = path.join(docsDir, 'cheatsheets/platforms/index.md');
    if (!fs.existsSync(idxRoot) || !fs.readFileSync(idxRoot, 'utf8').includes('R02-INDEX-BEGIN')) errors.push('平台总索引首页缺少 R02 入口块');
  }
  platformCheck.groupIndexes = 0;
  for (const [slug] of (r02 ? r02.PLATFORMS : [])) {
    const f = path.join(docsDir, 'cheatsheets/platforms', slug, 'index.md');
    if (fs.existsSync(f) && fs.readFileSync(f, 'utf8').includes('R02')) platformCheck.groupIndexes++;
    else errors.push(`平台分组索引缺少 R02 入口: ${slug}`);
  }
} catch (e) {
  errors.push(`平台索引校验异常: ${e.message}`);
}

const result = {
  ok: errors.length === 0,
  appDir: APP_DIR,
  sidebars: sidebarReport,
  uniqueDocIds: byId.size,
  missingDocIds: missing.length,
  duplicateDocIds: dups.length,
  r02Coverage,
  navigation: navReport,
  rustCounts,
  platformCheck,
  errors,
  warnings,
};
console.log(JSON.stringify(result, null, 2));
process.exit(errors.length ? 1 : 0);
