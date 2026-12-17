#!/usr/bin/env node
/**
 * 为六个栏目首页追加/刷新第 2 层 R06 导航块（幂等）。
 * 只改六个 index.mdx 末尾带 {r06-nav-start}/{r06-nav-end} 标记的导航块，不触碰 R01/R02/R03 块与正文。
 */
const fs = require('fs');
const path = require('path');
const {
  DOCS_DIR,
  listR06ColumnDirs,
  firstDocOfDir,
  routeOfDocId,
} = require('./r06_structure.js');

const START = '{/* r06-nav-start */}';
const END = '{/* r06-nav-end */}';
const COLUMNS = ['hardware', 'software', 'course', 'chips', 'reference', 'quickstart'];
const COLUMN_TITLES = {
  hardware: '硬件开发', software: '软件编程', course: '完整教程',
  chips: '其他芯片', reference: '速查表', quickstart: '快速上手',
};
const R06_REF_ROUTE = (() => {
  const id = firstDocOfDir('reference/r06-rf01-rtos-index');
  return routeOfDocId(id) || '/docs/reference/';
})();
const CROSS_LINKS = {
  hardware: [['RTOS/并发/调度参考', R06_REF_ROUTE], ['多平台硬件速查表（R01+R02+R03+R04+R06）', '/docs/cheatsheets/platforms/'], ['完整 Rust 教程（R01–R06）', '/docs/software/rust/'], ['快速上手', '../quickstart/'], ['其他芯片', '../chips/']],
  software: [['RTOS/并发/调度参考', R06_REF_ROUTE], ['多平台硬件速查表（R01+R02+R03+R04+R06）', '/docs/cheatsheets/platforms/'], ['完整 Rust 教程（R01–R06）', './rust/'], ['AI 辅助开发（R01–R06）', '../ai-coding/'], ['硬件开发', '../hardware/'], ['速查表', '../reference/']],
  course: [['RTOS/并发/调度参考', R06_REF_ROUTE], ['多平台硬件速查表（R01+R02+R03+R04+R06）', '/docs/cheatsheets/platforms/'], ['硬件开发', '../hardware/'], ['其他芯片', '../chips/'], ['速查表', '../reference/'], ['快速上手', '../quickstart/']],
  chips: [['RTOS/并发/调度参考', R06_REF_ROUTE], ['多平台硬件速查表（R01+R02+R03+R04+R06）', '/docs/cheatsheets/platforms/'], ['硬件开发', '../hardware/'], ['速查表', '../reference/'], ['快速上手', '../quickstart/'], ['Rust 教程', '../software/rust/']],
  reference: [['多平台硬件速查表（R01+R02+R03+R04+R06）', '../cheatsheets/platforms/index.md'], ['RTOS/并发/调度参考', R06_REF_ROUTE], ['硬件开发', '../hardware/'], ['其他芯片', '../chips/'], ['快速上手', '../quickstart/'], ['完整教程', '../course/']],
  quickstart: [['RTOS/并发/调度参考', R06_REF_ROUTE], ['多平台硬件速查表（R01+R02+R03+R04+R06）', '/docs/cheatsheets/platforms/'], ['硬件开发', '../hardware/'], ['其他芯片', '../chips/'], ['速查表', '../reference/'], ['完整教程', '../course/']],
};

function relativeDocLink(column, docId) {
  const fromDir = path.join(DOCS_DIR, column);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.md') ? abs + '.md' : abs + '.mdx';
  if (!fs.existsSync(file)) return null;
  let rel = path.relative(fromDir, file).replace(/\\/g, '/');
  if (!rel.startsWith('.')) rel = './' + rel;
  return rel;
}

function buildBlock(column) {
  const dirs = listR06ColumnDirs(column);
  if (!dirs.length) return '';
  const rows = [];
  let total = 0;
  for (const d of dirs) {
    const link = relativeDocLink(column, d.firstId);
    if (!link) continue;
    total += d.count;
    const typeLabel = d.type === 'deepen' ? '独立深化页' : '新增';
    rows.push(`| [${d.batch} ${d.label} · ${typeLabel}](${link}) | ${typeLabel} | ${d.count} |`);
  }
  if (!rows.length) return '';
  const lines = [];
  lines.push(START);
  lines.push('');
  lines.push(`## 第 2 层 R06 新增内容导航（RTOS / 并发 / 调度）`);
  lines.push('');
  lines.push(`> ${COLUMN_TITLES[column]}栏目 R06 新建与独立深化目录共 **${total}** 篇（不含保留原 URL 的原位深化篇；原位深化已并入各章节正文与侧栏 R01/R02/R03/R04/R06 分组）。点击各子批次读首篇，完整分组已挂接到左侧 R06 侧栏与全站搜索。`);
  lines.push('');
  lines.push('| R06 子批次（点击读首篇） | 类型 | 篇数 |');
  lines.push('| --- | --- | ---: |');
  lines.push(...rows);
  lines.push('');
  const all = CROSS_LINKS[column] || [];
  const seen = new Set();
  const merged = all.filter(([label, href]) => {
    const key = `${label}::${href}`;
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });
  if (merged.length) {
    lines.push('**R06 跨栏目与专题入口**：' + merged.map(([label, href]) => `[${label}](${href})`).join(' · '));
    lines.push('');
  }
  lines.push(END);
  return lines.join('\n');
}

let changed = 0;
for (const column of COLUMNS) {
  const file = path.join(DOCS_DIR, column, 'index.mdx');
  if (!fs.existsSync(file)) continue;
  const orig = fs.readFileSync(file, 'utf8');
  let text = orig;
  const s = text.indexOf(START);
  const e = text.indexOf(END);
  if (s >= 0 && e > s) {
    text = (text.slice(0, s).replace(/\s+$/, '') + '\n\n' + text.slice(e + END.length).replace(/^\s+/, '')).trimEnd() + '\n';
  }
  const block = buildBlock(column);
  if (!block) continue;
  const next = text.trimEnd() + '\n\n' + block + '\n';
  if (next !== orig) {
    fs.writeFileSync(file, next);
    changed++;
    console.log('updated', path.relative(DOCS_DIR, file));
  }
}
console.log('done, changed =', changed);
