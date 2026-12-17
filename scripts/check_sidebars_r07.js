#!/usr/bin/env node
/**
 * 第 2 层 R07 侧栏 / 导航 / 搜索配置静态校验（E01–E10 / E13 / E35）
 * - 不触发 Docusaurus 全量构建：TypeScript 转译加载 sidebars.ts 与 docusaurus.config.ts
 * - 校验所有侧栏 doc id 存在、跨侧栏无重复、R07 内容均可达
 * - 校验顶部导航/页脚/搜索配置/首页 R07 导航块
 * - 校验 Rust R07 入口计数与章节索引、平台 R07 索引与 manifest 一致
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

let r07;
try {
  r07 = require(path.join(APP_DIR, 'scripts', 'r07_structure.js'));
} catch (e) {
  errors.push(`r07_structure.js 加载失败: ${e.message}`);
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
const r07Coverage = {};
if (r07) {
  for (const col of ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart']) {
    const dirs = r07.listR07ColumnDirs(col);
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
    r07Coverage[col] = {dirs: dirs.length, expected, included: expected - missingIds.length, missing: missingIds.length};
    if (!dirs.length) errors.push(`R07 ${col} 未找到 r07-* 目录`);
    if (missingIds.length) errors.push(`R07 ${col} 侧栏缺少 ${missingIds.length} 篇（例：${missingIds.slice(0, 3).join(', ')}）`);
    if (!sidebarLabels[sbName].includes('R07 新增与深化')) errors.push(`${sbName} 缺少 R07 新增与深化分组`);
  }
  const rustDocs = listDocs('software/rust');
  const rustR07 = rustDocs.filter((id) => /(^|\/)r07-/.test(id));
  const rustSet = sidebarDocSets.rustTutorialSidebar || new Set();
  const rustMissing = rustR07.filter((id) => !rustSet.has(id));
  r07Coverage.rust = {r07_docs: rustR07.length, included: rustR07.length - rustMissing.length, missing: rustMissing.length};
  if (rustR07.length !== 825) errors.push(`Rust R07 文件数 ${rustR07.length} != 825（820 正文 + 5 专题索引）`);
  if (rustMissing.length) errors.push(`rustTutorialSidebar 缺少 ${rustMissing.length} 个 R07 文档（例：${rustMissing.slice(0, 5).join(', ')}）`);
  if (!sidebarLabels.rustTutorialSidebar.includes('专题 X-01–X-05 · R07 新增（490 节）')) errors.push('rustTutorialSidebar 缺少 R07 专题分组或计数不是 490');

  const allPlatformDocs = listDocs('cheatsheets/platforms').filter((id) => !/(^|\/)index$/.test(id));
  const r07PlatformDocs = allPlatformDocs.filter((id) => /\/r07-/.test(id) && !/\/r07-manifest$/.test(id));
  const refSet = sidebarDocSets.referenceSidebar || new Set();
  const platMissing = r07PlatformDocs.filter((id) => !refSet.has(id));
  r07Coverage.platforms = {r07_sheets: r07PlatformDocs.length, included: r07PlatformDocs.length - platMissing.length, missing: platMissing.length};
  if (r07PlatformDocs.length !== 3330) errors.push(`平台 R07 速查表 ${r07PlatformDocs.length} != 3330`);
  if (platMissing.length) errors.push(`referenceSidebar 缺少 ${platMissing.length} 张 R07 速查表`);
  if (!sidebarLabels.referenceSidebar.includes('R07 存储/文件系统/OTA 主题入口')) errors.push('referenceSidebar 缺少 R07 存储/文件系统/OTA 主题入口');
  if (!sidebarLabels.referenceSidebar.includes('R01+R02+R03+R04+R05+R06+R07')) errors.push('referenceSidebar 平台分组缺少 R01+R02+R03+R04+R05+R06+R07 标签');

  const aiDocs = listDocs('ai-coding');
  const aiSet = sidebarDocSets.aiSidebar || new Set();
  const aiMissing = aiDocs.filter((id) => !aiSet.has(id));
  const aiR07Count = r07.countAiR07Pages();
  r07Coverage.ai = {docs: aiDocs.length, included: aiDocs.length - aiMissing.length, missing: aiMissing.length, r07_pages: aiR07Count};
  if (aiMissing.length) errors.push(`aiSidebar 缺少 ${aiMissing.length} 个 AI 文档（例：${aiMissing.slice(0, 5).join(', ')}）`);
  if (aiR07Count !== 820) errors.push(`AI R07 页数 ${aiR07Count} != 820`);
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
  if (!navbarItems.some((x) => (x.label || '').includes('R01+R02+R03+R04+R05+R06+R07') && (x.label || '').includes('5,740'))) errors.push('顶部导航缺少 R01+R02+R03+R04+R05+R06+R07 累计 5,740 节入口');
  const aiDrop = navbarItems.find((x) => x.label === 'AI 辅助开发' && x.type === 'dropdown');
  if (!aiDrop) errors.push('顶部导航缺少「AI 辅助开发」下拉');
  else {
    navReport.aiDropdown = aiDrop.items.map((x) => x.label || x.to || '');
    if (!aiDrop.items.some((x) => (x.label || '').includes('总览'))) errors.push('AI 下拉缺少「模块总览」快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D01'))) errors.push('AI 下拉缺少 D01 快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('D02'))) errors.push('AI 下拉缺少 D02 快捷项');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R02'))) errors.push('AI 下拉缺少 R02 专题入口');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R04'))) errors.push('AI 下拉缺少 R04 专题入口');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R06'))) errors.push('AI 下拉缺少 R06 专题入口');
    if (!aiDrop.items.some((x) => (x.label || '').includes('R07'))) errors.push('AI 下拉缺少 R07 专题入口');
  }
  const refDrop = navbarItems.find((x) => x.label === '速查表' && x.type === 'dropdown');
  if (!refDrop) errors.push('顶部导航缺少「速查表」下拉');
  else {
    navReport.referenceDropdown = refDrop.items.map((x) => x.label || x.to || '');
    if (!refDrop.items.some((x) => (x.label || '').includes('R07'))) errors.push('速查表下拉缺少 R07 入口');
    if (!refDrop.items.some((x) => (x.label || '').includes('R01+R02+R03+R04+R05+R06+R07'))) errors.push('速查表下拉缺少平台 R01+R02+R03+R04+R05+R06+R07 速查表入口');
    for (const it of refDrop.items) {
      if (it.type === 'doc' && it.docId && !docExists(it.docId)) errors.push(`速查表下拉死链 docId: ${it.docId}`);
    }
  }
  const footerLinks = [];
  for (const col of ((config.themeConfig && config.themeConfig.footer && config.themeConfig.footer.links) || [])) {
    for (const it of (col.items || [])) footerLinks.push(it);
  }
  navReport.footerCount = footerLinks.length;
  if (!footerLinks.some((x) => (x.label || '').includes('R01+R02+R03+R04+R05+R06+R07'))) errors.push('footer 缺少 R01+R02+R03+R04+R05+R06+R07 入口标签');
  if (!footerLinks.some((x) => (x.label || '').includes('R07 存储/文件系统/OTA'))) errors.push('footer 缺少 R07 存储/文件系统/OTA 速查入口');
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
    const dictPath = searchOpts.zhUserDictPath ? (path.isAbsolute(searchOpts.zhUserDictPath) ? searchOpts.zhUserDictPath : path.join(APP_DIR, searchOpts.zhUserDictPath)) : null;
    if (!dictPath || !fs.existsSync(dictPath)) {
      errors.push(`搜索中文用户词典不存在: ${searchOpts.zhUserDictPath}`);
    } else {
      const dict = fs.readFileSync(dictPath, 'utf8');
      const r07Terms = ['Flash擦除', '扇区大小', 'LittleFS', 'FATFS', 'SPIFFS', 'NVS分区', 'A/B分区', 'OTA回滚', '固件签名', 'eMMC', 'SDIO', 'EEPROM页写', 'JEDEC', 'MTD', 'UBI', 'UBIFS', '坏块管理', '写入放大', '分区表', 'DFU', 'IAP', 'XIP', '磨损均衡', '掉电保护', '双分区', '安全启动', 'Flash加密', 'QSPI', 'OSPI', 'NVS', 'FRAM', 'FDS', 'MCUboot', 'U-Boot', 'ext4', 'fsync', '原子写', '校验和', '烧录工具', '固件升级', '分区布局', '选项字节', '擦写循环', '数据保持', '超级电容'];
      const missingTerms = r07Terms.filter((w) => !dict.includes(w));
      navReport.dictMissingR07Terms = missingTerms;
      if (missingTerms.length) errors.push(`中文词典缺少 R07 术语: ${missingTerms.join(', ')}`);
    }
    if (searchOpts.indexDocs !== true) errors.push('搜索 indexDocs 应为 true');
    navReport.search = {language: searchOpts.language, hashed: searchOpts.hashed, indexDocs: searchOpts.indexDocs,
      indexPages: searchOpts.indexPages, docsRouteBasePath: searchOpts.docsRouteBasePath,
      zhUserDictBytes: searchOpts.zhUserDictPath && fs.existsSync(path.join(APP_DIR, searchOpts.zhUserDictPath)) ? fs.statSync(path.join(APP_DIR, searchOpts.zhUserDictPath)).size : 0};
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
  if (!t.includes('r05-nav-start') || !t.includes('第 2 层 R05 新增内容导航（无线 / 网络 / 协议）')) errors.push(`${col}/index.mdx 缺少 R05 导航块（历史区块被破坏）`);
  if (!t.includes('r04-nav-start') || !t.includes('第 2 层 R04 新增内容导航')) errors.push(`${col}/index.mdx 缺少 R04 导航块（历史区块被破坏）`);
  if (!t.includes('r06-nav-start') || !t.includes('第 2 层 R06 新增内容导航（RTOS / 并发 / 调度）')) errors.push(`${col}/index.mdx 缺少 R06 导航块（历史区块被破坏）`);
  const cStart = (t.match(/r07-nav-start/g) || []).length;
  const cEnd = (t.match(/r07-nav-end/g) || []).length;
  if (cStart !== 1 || cEnd !== 1) errors.push(`${col}/index.mdx R07 导航块标记数量异常 start=${cStart} end=${cEnd}`);
  if (!t.includes('第 2 层 R07 新增内容导航（存储 / 文件系统 / OTA）')) errors.push(`${col}/index.mdx 缺少 R07 导航块标题`);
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
      const rr = {};
      const used = new Set();
      for (let n = 2; n <= 7; n++) {
        const k = `r0${n}`;
        rr[k] = files.filter((f) => new RegExp(`^${k}-`).test(f)).length;
        files.forEach((f) => { if (new RegExp(`^${k}-`).test(f)) used.add(f); });
      }
      const r01 = files.filter((f) => !used.has(f)).length;
      actualChapters[dir] = {r01, ...rr, total: files.length};
    }
  }
  const r07Block = idxText.includes('R07_ROOT_START') ? idxText.slice(idxText.indexOf('R07_ROOT_START')) : idxText;
  const totalContent = Object.entries(actual).filter(([d]) => /^(c\d{2}-|r0[1-7]-)/.test(d)).reduce((s, [, n]) => s + n, 0);
  const rounds = ['r01', 'r02', 'r03', 'r04', 'r05', 'r06', 'r07'];
  const sumRound = (rd) => {
    let s = 0;
    for (const [, c] of Object.entries(actualChapters)) s += c[rd];
    for (const [dir, n] of Object.entries(actual)) if (new RegExp(`^${rd}-`).test(dir)) s += n;
    return s;
  };
  const totals = {};
  for (const rd of rounds) totals[rd] = sumRound(rd);
  const result = {actual, actualChapters, totalContent, ...Object.fromEntries(rounds.map((rd) => [`${rd}Total`, totals[rd]])), chapterIndexMismatches: [], rootTableMismatches: []};
  for (const [dir, c] of Object.entries(actualChapters)) {
    const cid = dir.slice(0, 3).toUpperCase();
    const row = r07Block.split('\n').find((l) => l.startsWith(`| ${cid} |`) && !l.includes('专题'));
    if (!row) { result.rootTableMismatches.push(`${cid}: 总入口 R07 表缺少行`); continue; }
    const cells = row.split('|').slice(1, -1).map((x) => x.trim());
    const nums = cells.filter((x) => /^\d+$/.test(x)).map((x) => parseInt(x, 10));
    const vals = nums.slice(-8);
    const exp = [c.r01, c.r02, c.r03, c.r04, c.r05, c.r06, c.r07, c.total];
    if (vals.length !== 8 || vals.some((v, i) => v !== exp[i])) {
      result.rootTableMismatches.push(`${cid}: 表=${vals.join('/')} 实际=${exp.join('/')}`);
    }
    const chIdx = path.join(root, dir, 'index.mdx');
    if (!fs.existsSync(chIdx)) { result.chapterIndexMismatches.push(`${dir}: 缺少 index.mdx`); continue; }
    const t = fs.readFileSync(chIdx, 'utf8');
    if (c.r07 > 0 && !t.includes('R07')) result.chapterIndexMismatches.push(`${dir}: 章索引缺少 R07 入口`);
    for (const rd of ['R01', 'R02', 'R03', 'R04', 'R05', 'R06', 'R07']) {
      const expN = c[rd.toLowerCase()];
      const matches = [...t.matchAll(new RegExp(`^\\| ${rd} \\| (\\d+) \\|`, 'gm'))];
      if (!matches.length) {
        if (rd === 'R07' && expN > 0) result.chapterIndexMismatches.push(`${dir}: 章索引缺少 R07 行`);
      } else if (parseInt(matches[matches.length - 1][1], 10) !== expN) {
        result.chapterIndexMismatches.push(`${dir}: ${rd} 表=${matches[matches.length - 1][1]} 实际=${expN}`);
      }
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
    const rowLine = r07Block.split('\n').find((l) => l.startsWith(`| ${cid} |`) && l.includes('专题'));
    if (!rowLine) { result.rootTableMismatches.push(`${cid}: 总入口 R07 表缺少专题行`); continue; }
    const cells = rowLine.split('|').slice(1, -1).map((x) => x.trim());
    const nums = cells.filter((x) => /^\d+$/.test(x)).map((x) => parseInt(x, 10));
    const vals = nums.slice(-8);
    const act = rounds.map((rd) => actual[`${rd}-${name}`] || 0);
    const tot = act.reduce((a, b) => a + b, 0);
    const exp = [...act, tot];
    if (vals.length !== 8 || vals.some((v, i) => v !== exp[i])) {
      result.rootTableMismatches.push(`${cid}: 表=${vals.join('/')} 实际=${exp.join('/')}`);
    }
  }
  const chapterSum = Object.values(actualChapters).reduce((s, c) => s + c.total, 0);
  const topicSum = ['labs','errors','api','exercises','toolchain'].reduce((s, n) => s + rounds.reduce((x, r) => x + (actual[`${r}-${n}`] || 0), 0), 0);
  result.chapterSum = chapterSum; result.topicSum = topicSum;
  if (!idxText.includes('5,740') && !idxText.includes('5740')) result.rootTableMismatches.push('总入口缺少累计 5,740 节');
  if (result.totalContent !== 5740) result.rootTableMismatches.push(`Rust 内容页总数 ${result.totalContent} != 5740`);
  if (chapterSum !== 3360) result.rootTableMismatches.push(`Rust 章节合计 ${chapterSum} != 3360`);
  if (topicSum !== 2380) result.rootTableMismatches.push(`Rust 专题合计 ${topicSum} != 2380`);
  if (rounds.some((rd) => totals[rd] !== 820)) result.rootTableMismatches.push(`Rust 分轮 ${rounds.map((rd) => totals[rd]).join('/')} != 820×7`);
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
  const mf = path.join(docsDir, 'cheatsheets/platforms/r07-manifest.json');
  if (!fs.existsSync(mf)) errors.push('缺少 docs/cheatsheets/platforms/r07-manifest.json');
  else {
    const m = JSON.parse(fs.readFileSync(mf, 'utf8'));
    const r07Sheets = listDocs('cheatsheets/platforms').filter((id) => /\/r07-/.test(id) && !/\/r07-manifest$/.test(id));
    platformCheck.manifest_total = m.total_sheets;
    platformCheck.manifest_points = m.total_points;
    platformCheck.actual_r07 = r07Sheets.length;
    if (m.total_sheets !== 3330 || r07Sheets.length !== 3330 || m.total_points !== 39960 || m.round !== 'R07') {
      errors.push(`平台 R07 manifest/实际计数异常: ${m.total_sheets}/${r07Sheets.length}/${m.total_points}`);
    }
    const idxRoot = path.join(docsDir, 'cheatsheets/platforms/index.md');
    if (!fs.existsSync(idxRoot) || !fs.readFileSync(idxRoot, 'utf8').includes('R07-INDEX-BEGIN')) errors.push('平台总索引首页缺少 R07 入口块');
  }
  platformCheck.groupIndexes = 0;
  for (const [slug] of (r07 ? r07.PLATFORMS : [])) {
    const f = path.join(docsDir, 'cheatsheets/platforms', slug, 'index.md');
    if (fs.existsSync(f) && fs.readFileSync(f, 'utf8').includes('R07')) platformCheck.groupIndexes++;
    else errors.push(`平台分组索引缺少 R07 入口: ${slug}`);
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
  r07Coverage,
  navigation: navReport,
  rustCounts,
  platformCheck,
  errors,
  warnings,
};
console.log(JSON.stringify(result, null, 2));
process.exit(errors.length ? 1 : 0);
