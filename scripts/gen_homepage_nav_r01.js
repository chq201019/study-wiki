#!/usr/bin/env node
/**
 * 为六个栏目首页追加/刷新第 2 层 R01 导航块（幂等）。
 * 只改六个 index.mdx 末尾带标记的导航块，不触碰正文。
 */
const fs = require('fs');
const path = require('path');
const {
  DOCS_DIR,
  COLUMN_CONFIG,
  docExists,
  listDocIds,
  firstDocOfPrefix,
} = require('./r01_structure.js');

const START = '{/* r01-nav-start */}';
const END = '{/* r01-nav-end */}';

const CROSS_LINKS = {
  hardware: [
    ['快速上手', '../quickstart/'],
    ['其他芯片', '../chips/'],
    ['速查表', '../reference/'],
    ['完整教程', '../course/'],
    ['Rust 教程', '../software/rust/'],
    ['AI 辅助开发', '../ai-coding/'],
  ],
  software: [
    ['硬件开发', '../hardware/'],
    ['完整 Rust 教程', './rust/'],
    ['AI 辅助开发', '../ai-coding/'],
    ['速查表', '../reference/'],
    ['快速上手', '../quickstart/'],
  ],
  course: [
    ['硬件开发', '../hardware/'],
    ['其他芯片', '../chips/'],
    ['速查表', '../reference/'],
    ['快速上手', '../quickstart/'],
  ],
  chips: [
    ['硬件开发', '../hardware/'],
    ['速查表', '../reference/'],
    ['快速上手', '../quickstart/'],
    ['Rust 教程', '../software/rust/'],
  ],
  reference: [
    ['硬件开发', '../hardware/'],
    ['其他芯片', '../chips/'],
    ['快速上手', '../quickstart/'],
    ['完整教程', '../course/'],
  ],
  quickstart: [
    ['硬件开发', '../hardware/'],
    ['其他芯片', '../chips/'],
    ['速查表', '../reference/'],
    ['完整教程', '../course/'],
  ],
};

function relativeDocLink(column, docId) {
  const fromDir = path.join(DOCS_DIR, column);
  const abs = path.join(DOCS_DIR, docId);
  const candidateMd = abs + '.md';
  const candidateMdx = abs + '.mdx';
  const file = fs.existsSync(candidateMd) ? candidateMd : candidateMdx;
  if (!fs.existsSync(file)) return null;
  let rel = path.relative(fromDir, file).replace(/\\/g, '/');
  if (!rel.startsWith('.')) rel = './' + rel;
  return rel;
}

function buildBlock(column) {
  const conf = COLUMN_CONFIG[column];
  const colDir = path.join(DOCS_DIR, column);
  if (!conf || !fs.existsSync(colDir)) return '';
  const present = new Set(
    fs
      .readdirSync(colDir, {withFileTypes: true})
      .filter((e) => e.isDirectory())
      .map((e) => e.name),
  );
  const rows = [];
  for (const dirName of conf.order) {
    if (!present.has(dirName)) continue;
    const ids = listDocIds(`${column}/${dirName}`);
    if (!ids.length) continue;
    const label = conf.labels[dirName] || dirName;
    const firstId = ids[0];
    const link = relativeDocLink(column, firstId);
    if (!link) continue;
    const kind = dirName.endsWith('-deepen') ? '独立深化页' : '新增';
    rows.push(`| [${label}](${link}) | ${kind} | ${ids.length} |`);
  }
  if (!rows.length) return '';
  const lines = [];
  lines.push(START);
  lines.push('');
  lines.push('## 第 2 层 R01 新增内容导航（基座与快速上手）');
  lines.push('');
  lines.push('> 以下入口按子批次列出入门首篇，完整分组（含全部独立深化页）已挂接到左侧 R01 侧栏与全站搜索。');
  lines.push('');
  lines.push('| R01 子批次（点击读首篇） | 类型 | 篇数 |');
  lines.push('| --- | --- | ---: |');
  lines.push(...rows);
  lines.push('');
  const cross = CROSS_LINKS[column] || [];
  const extra = [];
  if (column === 'reference') {
    const platformIndex = firstDocOfPrefix('cheatsheets/platforms');
    if (platformIndex && !docExists('cheatsheets/platforms/index')) {
      // 平台索引页缺失时不生成死链
    }
    if (docExists('cheatsheets/platforms/index')) {
      const link = relativeDocLink(column, 'cheatsheets/platforms/index');
      if (link) {
        // reference/index 位于 docs/reference/，platforms 在 docs/cheatsheets/platforms/
        const rel = '../cheatsheets/platforms/index.md';
        extra.push(['多平台硬件速查表（R01）', rel]);
      }
    }
  }
  if (column === 'software' || column === 'hardware' || column === 'chips' || column === 'course' || column === 'quickstart') {
    if (docExists('ai-coding/index')) extra.push(['AI 辅助开发 R01 专栏', '/docs/ai-coding/']);
    if (docExists('software/rust/index') && column !== 'software') extra.push(['完整 Rust 教程', '/docs/software/rust/']);
  }
  const all = [...extra, ...cross];
  if (all.length) {
    lines.push('**跨栏目与专题入口**：' + all.map(([label, href]) => `[${label}](${href})`).join(' · '));
    lines.push('');
  }
  lines.push(END);
  return lines.join('\n');
}

let changed = 0;
for (const column of Object.keys(COLUMN_CONFIG)) {
  const file = path.join(DOCS_DIR, column, 'index.mdx');
  if (!fs.existsSync(file)) continue;
  let text = fs.readFileSync(file, 'utf8');
  // 去掉旧块（含前后多余空行）
  const s = text.indexOf(START);
  const e = text.indexOf(END);
  if (s >= 0 && e > s) {
    text = (text.slice(0, s).replace(/\s+$/, '') + '\n\n' + text.slice(e + END.length).replace(/^\s+/, '')).trimEnd() + '\n';
  }
  const block = buildBlock(column);
  if (!block) continue;
  const next = text.trimEnd() + '\n\n' + block + '\n';
  if (next !== fs.readFileSync(file, 'utf8')) {
    fs.writeFileSync(file, next);
    changed++;
    console.log('updated', path.relative(DOCS_DIR, file));
  }
}
console.log('done, changed =', changed);
