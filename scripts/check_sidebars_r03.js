#!/usr/bin/env node
/**
 * 第 2 层 R03 侧栏 / 导航 / 搜索配置静态校验（E01–E10 / E13 / E35）
 * - 不触发 Docusaurus 全量构建：TypeScript 转译加载 sidebars.ts 与 docusaurus.config.ts
 * - 校验所有侧栏 doc id 存在、跨侧栏无重复、R03 内容均可达
 * - 校验顶部导航/页脚/搜索配置/首页 R03 导航块
 * - 校验 Rust R03 入口计数与章节索引、平台 R03 索引与 manifest 一致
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

let r03;
try {
  r03 = require(path.join(APP_DIR, 'scripts', 'r03_structure.js'));
} catch (e) {
  errors.push(`r03_structure.js 加载失败: ${e.message}`);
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

const colSidebarMap = {hardware: 'hardwareSidebar', software: 'softwareSidebar', course: 'espSidebar', chips: 'othersSidebar', reference: 'referenceSidebar', quickstart: 'espSidebar'};
const r03Coverage = {};
if (r03) {
  for (const col of ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart']) {
    const dirs = r03.listR03ColumnDirs(col);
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
    r03Coverage[col] = {dirs: dirs.length, expected, included: expected - missingIds.length, missing: missingIds.length};
    if (!dirs.length) errors.push(`R03 ${col} 未找到 r03-* 目录`);
    if (missingIds.length) errors.push(`R03 ${col} 侧栏缺少 ${missingIds.length} 篇（例：${missingIds.slice(0, 3).join(', ')}）`);
    if (!sidebarLabels[sbName].includes('R03 新增与深化')) errors.push(`${sbName} 缺少 R03 新增与深化分组`);
  }
  const rustDocs = listDocs('software/rust');
  const rustR03 = rustDocs.filter((id) => /(^|\/)r03-/.test(id));
  const rustSet = sidebarDocSets.rustTutorialSidebar || new Set();
  const rustMissing = rustR03.filter((id) => !rustSet.has(id));
  r03Coverage.rust = {r03_docs: rustR03.length, included: rustR03.length - rustMissing.length, missing: rustMissing.length};
  if (rustR03.length !== 825) errors.push(`Rust R03 文件数 ${rustR03.length} != 825（820 正文 + 5 专题索引）`);
  if (rustMissing.length) errors.push(`rustTutorialSidebar 缺少 ${rustMissing.length} 个 R03 文档（例：${rustMissing.slice(0, 5).join(', ')}）`);
  if (!sidebarLabels.rustTutorialSidebar.includes('专题 X-01–X-05 · R03 新增（290 节）')) errors.push('rustTutorialSidebar 缺少 R03 专题分组或计数不是 290');

  const allPlatformDocs = listDocs('cheatsheets/platforms').filter((id) => !/(^|\/)index$/.test(id));
  const r03PlatformDocs = allPlatformDocs.filter((id) => /\/r03-/.test(id));
  const refSet = sidebarDocSets.referenceSidebar || new Set();
  const platMissing = r03PlatformDocs.filter((id) => !refSet.has(id));
  r03Coverage.platforms = {r03_sheets: r03PlatformDocs.length, included: r03PlatformDocs.length - platMissing.length, missing: platMissing.length};
  if (r03PlatformDocs.length !== 3330) errors.push(`平台 R03 速查表 ${r03PlatformDocs.length} != 3330`);
  if (platMissing.length) errors.push(`referenceSidebar 缺少 ${platMissing.length} 张 R03 速查表`);
  if (!sidebarLabels.referenceSidebar.includes('R03 通信总线 I2C/SPI/UART/CAN 主题入口')) errors.push('referenceSidebar 缺少 R03 通信总线主题入口');
  if (!sidebarLabels.referenceSidebar.includes('R01+R02+R03')) errors.push('referenceSidebar 平台分组缺少 R01+R02+R03 标签');

  const aiDocs = listDocs('ai-coding');
  const aiSet = sidebarDocSets.aiSidebar || new Set();
  const aiMissing = aiDocs.filter((id) => !aiSet.has(id));
  r03Coverage.ai = {docs: aiDocs.length, included: aiDocs.length - aiMissing.length, missing: aiMissing.length};
  if (aiMissing.length) errors.push(`aiSidebar 缺少 ${aiMissing.length} 个 AI 文档（例：${aiMissing.slice(0, 5).join(', ')}）`);
}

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
  if (!navbarItems.some((x) => (x.label || '').includes('R01+R02+R03') && (x.label || '').includes('2,460'))) errors.push('顶部导航缺少 R01+R02+R03 累计 2,460 节入口');
  const aiDrop = navbarItems.find((x) => x.label === 'AI 辅助开发' && x.type === 'dropdown');
  if (!aiDrop) errors.push('顶部导航缺少「AI 辅助开发」下拉');
  else {
    navReport.aiDropdown = aiDrop.items.map((x) => x.label || x.to || '');
    if (!aiDrop.items.some((x) => (x.label || '').includes('总览'))) errors.push('AI 下拉缺少「模块总览」快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D01'))) errors.push('AI 下拉缺少 D01 快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D02'))) errors.push('AI 下拉缺少 D02 快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R02'))) errors.push('AI 下拉缺少 R02 专题入口');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R03'))) errors.push('AI 下拉缺少 R03 专题入口');
  }
  const refDrop = navbarItems.find((x) => x.label === '速查表' && x.type === 'dropdown');
  if (!refDrop) errors.push('顶部导航缺少「速查表」下拉');
  else {
    navReport.referenceDropdown = refDrop.items.map((x) => x.label || x.to || '');
    if (!refDrop.items.some((x) => (x.label || '').includes('R03'))) errors.push('速查表下拉缺少 R03 入口');
    if (!refDrop.items.some((x) => (x.label || '').includes('R01+R02+R03'))) errors.push('速查表下拉缺少平台 R01+R02+R03 速查表入口');
    for (const it of refDrop.items) {
      if (it.type === 'doc' && it.docId && !docExists(it.docId)) errors.push(`速查表下拉死链 docId: ${it.docId}`);
    }
  }
  const footerLinks = [];
  for (const col of ((config.themeConfig && config.themeConfig.footer && config.themeConfig.footer.links) || [])) {
    for (const it of (col.items || [])) footerLinks.push(it);
  }
  navReport.footerCount = footerLinks.length;
  if (!footerLinks.some((x) => (x.label || '').includes('R01+R02+R03'))) errors.push('footer 缺少 R01+R02+R03 入口标签');
  if (!footerLinks.some((x) => (x.label || '').includes('R03 通信总线'))) errors.push('footer 缺少 R03 通信总线速查入口');
  for (const it of footerLinks) {
    if (it.to && it.to.startsWith('/docs/') && !it.to.startsWith('/docs/cheatsheets/') && !it.to.startsWith('/docs/subjects/')) {
      const route = it.to.replace(/^\/docs\//, '').replace(/\/$/, '');
      if (route && !docExists(route) && !docExists(route + '/index')) {
        const p = path.join(docsDir, route);
        if (!fs.existsSync(p)) warnings.push(`footer 链接可能无对应文档: ${it.to}`);
      }
    }
  }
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
      const r03Terms = ['I2C', 'SPI', 'UART', 'CAN', 'TWAI', 'FDCAN', 'SocketCAN', 'candump', '时钟拉伸', '位定时', '终端电阻', '上拉电阻', '波特率', '逻辑分析仪', 'i2c-tools', 'spidev'];
      const missingTerms = r03Terms.filter((w) => !dict.includes(w));
      navReport.dictMissingR03Terms = missingTerms;
      if (missingTerms.length) errors.push(`中文词典缺少 R03 术语: ${missingTerms.join(', ')}`);
    }
    if (searchOpts.indexDocs !== true) errors.push('搜索 indexDocs 应为 true');
    navReport.search = {language: searchOpts.language, hashed: searchOpts.hashed, indexDocs: searchOpts.indexDocs,
      indexPages: searchOpts.indexPages, docsRouteBasePath: searchOpts.docsRouteBasePath,
      zhUserDictBytes: searchOpts.zhUserDictPath && fs.existsSync(searchOpts.zhUserDictPath) ? fs.statSync(searchOpts.zhUserDictPath).size : 0};
  }
  if (config.onBrokenLinks !== 'throw') errors.push('onBrokenLinks 应为 throw');
  if (!config.markdown || config.markdown.format !== 'detect') errors.push("markdown.format 应为 'detect'");
}

for (const col of ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart']) {
  const f = path.join(docsDir, col, 'index.mdx');
  if (!fs.existsSync(f)) { errors.push(`缺少 ${col}/index.mdx`); continue; }
  const t = fs.readFileSync(f, 'utf8');
  if (!t.includes('r01-nav-start') || !t.includes('第 2 层 R01 新增内容导航')) errors.push(`${col}/index.mdx 缺少 R01 导航块`);
  if (!t.includes('r02-nav-start') || !t.includes('第 2 层 R02 新增内容导航（GPIO / 中断 / 定时器）')) errors.push(`${col}/index.mdx 缺少 R02 导航块`);
  const cStart = (t.match(/r03-nav-start/g) || []).length;
  const cEnd = (t.match(/r03-nav-end/g) || []).length;
  if (cStart !== 1 || cEnd !== 1) errors.push(`${col}/index.mdx R03 导航块标记数量异常 start=${cStart} end=${cEnd}`);
  if (!t.includes('第 2 层 R03 新增内容导航（通信总线 I2C / SPI / UART / CAN）')) errors.push(`${col}/index.mdx 缺少 R03 导航块标题`);
}

function parseRustCounts() {
  const root = path.join(docsDir, 'software/rust');
  const idxText = fs.existsSync(path.join(root, 'index.mdx')) ? fs.readFileSync(path.join(root, 'index.mdx'), 'utf8') : '';
  const actual = {};
  const actualChapters = {};
  for (const dir of fs.readdirSync(root, {withFileTypes: true}).filter((e) => e.isDirectory()).map((e) => e.name)) {
    const files = fs.readdirSync(path.join(root, dir)).filter((f) => /\.(md|mdx)$/i.test(f) && !/^index\./.test(f));
    actual[dir] = files.length;
    if (/^c\d{2}-/.test(dir)) {
      const r01 = files.filter((f) => !/^r0[23]-/.test(f)).length;
      const r02 = files.filter((f) => /^r02-/.test(f)).length;
      const r03 = files.filter((f) => /^r03-/.test(f)).length;
      actualChapters[dir] = {r01, r02, r03, total: files.length};
    }
  }
  const r03Block = idxText.includes('R03_ROOT_START') ? idxText.slice(idxText.indexOf('R03_ROOT_START')) : idxText;
  const totalContent = Object.entries(actual).filter(([d]) => /^(c\d{2}-|r0[123]-)/.test(d)).reduce((s, [, n]) => s + n, 0);
  const sumRound = (rd) => {
    let s = 0;
    for (const [dir, c] of Object.entries(actualChapters)) s += c[rd];
    for (const [dir, n] of Object.entries(actual)) if (new RegExp(`^${rd}-`).test(dir)) s += n;
    return s;
  };
  const r01Total = sumRound('r01'), r02Total = sumRound('r02'), r03Total = sumRound('r03');
  const result = {actual, actualChapters, totalContent, r01Total, r02Total, r03Total, chapterIndexMismatches: [], rootTableMismatches: []};
  for (const [dir, c] of Object.entries(actualChapters)) {
    const cid = dir.slice(0, 3).toUpperCase();
    const row = r03Block.split('\n').find((l) => l.startsWith(`| ${cid} |`) && !l.includes('专题'));
    if (!row) { result.rootTableMismatches.push(`${cid}: 总入口表缺少行`); continue; }
    const cells = row.split('|').slice(1, -1).map((x) => x.trim());
    const nums = cells.filter((x) => /^\d+$/.test(x)).map((x) => parseInt(x, 10));
    const [r1, r2, r3, tot] = nums.slice(-4);
    if (r1 !== c.r01 || r2 !== c.r02 || r3 !== c.r03 || tot !== c.total) {
      result.rootTableMismatches.push(`${cid}: 表=${r1}/${r2}/${r3}/${tot} 实际=${c.r01}/${c.r02}/${c.r03}/${c.total}`);
    }
    const chIdx = path.join(root, dir, 'index.mdx');
    if (!fs.existsSync(chIdx)) { result.chapterIndexMismatches.push(`${dir}: 缺少 index.mdx`); continue; }
    const t = fs.readFileSync(chIdx, 'utf8');
    if (c.r03 > 0 && !t.includes('R03')) result.chapterIndexMismatches.push(`${dir}: 章索引缺少 R03 入口`);
    for (const [rd, exp] of [['R01', c.r01], ['R02', c.r02], ['R03', c.r03]]) {
      const mm = t.match(new RegExp(`^\\| ${rd} \\| (\\d+) \\|`, 'm'));
      if (!mm) {
        if (rd !== 'R03' || exp > 0) result.chapterIndexMismatches.push(`${dir}: 章索引缺少 ${rd} 行`);
      } else if (parseInt(mm[1], 10) !== exp) result.chapterIndexMismatches.push(`${dir}: ${rd} 表=${mm[1]} 实际=${exp}`);
    }
    const mm = [...t.matchAll(/^\| 合计 \| (\d+) \|/gm)];
    if (!mm.length) result.chapterIndexMismatches.push(`${dir}: 章索引缺少累计合计行`);
    else {
      const stated = parseInt(mm[mm.length - 1][1], 10);
      if (stated !== c.total) result.chapterIndexMismatches.push(`${dir}: 章索引合计=${stated} 实际=${c.total}`);
    }
  }
  const topicIds = [['X-01', 'labs'], ['X-02', 'errors'], ['X-03', 'api'], ['X-04', 'exercises'], ['X-05', 'toolchain']];
  for (const [cid, name] of topicIds) {
    const rowLine = r03Block.split('\n').find((l) => l.startsWith(`| ${cid} |`) && l.includes('专题'));
    if (!rowLine) { result.rootTableMismatches.push(`${cid}: 总入口表缺少专题行`); continue; }
    const cells = rowLine.split('|').slice(1, -1).map((x) => x.trim());
    const nums = cells.filter((x) => /^\d+$/.test(x)).map((x) => parseInt(x, 10));
    const [r1, r2, r3, tot] = nums.slice(-4);
    const a1 = actual[`r01-${name}`] || 0, a2 = actual[`r02-${name}`] || 0, a3 = actual[`r03-${name}`] || 0;
    if (r1 !== a1 || r2 !== a2 || r3 !== a3 || tot !== a1 + a2 + a3) {
      result.rootTableMismatches.push(`${cid}: 表=${r1}/${r2}/${r3}/${tot} 实际=${a1}/${a2}/${a3}/${a1 + a2 + a3}`);
    }
  }
  if (!idxText.includes('2,460')) result.rootTableMismatches.push('总入口缺少累计 2,460 节');
  if (result.totalContent !== 2460) result.rootTableMismatches.push(`Rust 内容页总数 ${result.totalContent} != 2460`);
  if (result.r01Total !== 820 || result.r02Total !== 820 || result.r03Total !== 820) {
    result.rootTableMismatches.push(`Rust 分轮 ${result.r01Total}/${result.r02Total}/${result.r03Total} != 820/820/820`);
  }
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

const platformCheck = {};
try {
  const mf = path.join(docsDir, 'cheatsheets/platforms/r03-manifest.json');
  if (!fs.existsSync(mf)) errors.push('缺少 docs/cheatsheets/platforms/r03-manifest.json');
  else {
    const m = JSON.parse(fs.readFileSync(mf, 'utf8'));
    const r03Sheets = listDocs('cheatsheets/platforms').filter((id) => /\/r03-/.test(id) && !/\/r03-manifest$/.test(id));
    platformCheck.manifest_total = m.total_sheets;
    platformCheck.manifest_points = m.total_points;
    platformCheck.actual_r03 = r03Sheets.length;
    if (m.total_sheets !== 3330 || r03Sheets.length !== 3330 || m.total_points !== 39960) {
      errors.push(`平台 R03 manifest/实际计数异常: ${m.total_sheets}/${r03Sheets.length}/${m.total_points}`);
    }
    const idxRoot = path.join(docsDir, 'cheatsheets/platforms/index.md');
    if (!fs.existsSync(idxRoot) || !fs.readFileSync(idxRoot, 'utf8').includes('R03-INDEX-BEGIN')) errors.push('平台总索引首页缺少 R03 入口块');
  }
  platformCheck.groupIndexes = 0;
  for (const [slug] of (r03 ? r03.PLATFORMS : [])) {
    const f = path.join(docsDir, 'cheatsheets/platforms', slug, 'index.md');
    if (fs.existsSync(f) && fs.readFileSync(f, 'utf8').includes('R03')) platformCheck.groupIndexes++;
    else errors.push(`平台分组索引缺少 R03 入口: ${slug}`);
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
  r03Coverage,
  navigation: navReport,
  rustCounts,
  platformCheck,
  errors,
  warnings,
};
console.log(JSON.stringify(result, null, 2));
process.exit(errors.length ? 1 : 0);
