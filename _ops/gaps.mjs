#!/usr/bin/env node
// 存量缺口扫描：代码块缺语言、description 偏短、TODO、缺 mermaid/表格
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const DOCS = path.join(ROOT, 'docs');

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, {withFileTypes: true})) {
    const f = path.join(dir, e.name);
    if (e.isDirectory()) walk(f, out);
    else if (f.endsWith('.mdx')) out.push(f);
  }
  return out;
}

const rows = [];
for (const file of walk(DOCS)) {
  const rel = path.relative(ROOT, file).replace(/\\/g, '/');
  const text = fs.readFileSync(file, 'utf8');
  const lines = text.split(/\r?\n/);
  let inFence = false;
  let noLang = 0;
  let fences = 0;
  let mermaid = 0;
  let tables = 0;
  const todo = [];
  let desc = '';
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (i < 12) {
      const d = line.match(/^description:\s*(.*)$/);
      if (d) desc = d[1].replace(/^["']|["']$/g, '');
    }
    const m = line.match(/^```(.*)$/);
    if (m) {
      if (!inFence) {
        inFence = true;
        fences++;
        const lang = m[1].trim();
        if (!lang) noLang++;
        if (lang === 'mermaid') mermaid++;
      } else inFence = false;
      continue;
    }
    if (!inFence) {
      if (/^\|.*\|$/.test(line) && /^\|[\s:|-]+\|$/.test(lines[i + 1] || '')) tables++;
      if (/\bTODO\b|\bFIXME\b|待补充|待完善/.test(line)) todo.push(i + 1);
    }
  }
  rows.push({rel, noLang, fences, mermaid, tables, desc: desc.length, todo});
}

const pick = (filter) => rows.filter(filter);
const noLang = pick((r) => r.noLang > 0).sort((a, b) => b.noLang - a.noLang);
const shortDesc = pick((r) => !/\/index\.mdx$/.test(r.rel) && r.desc > 0 && r.desc < 40);
const noMermaid = pick((r) => !/\/index\.mdx$/.test(r.rel) && r.fences > 0 && r.mermaid === 0);
const todo = pick((r) => r.todo.length > 0);

const asJson = process.argv.includes('--json');
const outIdx = process.argv.indexOf('--out');
if (outIdx > 0 && process.argv[outIdx + 1]) {
  fs.writeFileSync(process.argv[outIdx + 1], JSON.stringify({noLang, shortDesc, noMermaid, todo}, null, 2));
  console.log('written', process.argv[outIdx + 1]);
} else if (asJson) {
  console.log(JSON.stringify({noLang, shortDesc, noMermaid, todo}));
} else {
  console.log(`页面 ${rows.length}`);
  console.log(`代码块缺语言：${noLang.length} 页 / ${noLang.reduce((a, b) => a + b.noLang, 0)} 块`);
  console.log(`description 偏短：${shortDesc.length} 页`);
  console.log(`有代码但无 mermaid：${noMermaid.length} 页`);
  console.log(`含 TODO：${todo.length} 页`);
  console.log('\n== 代码块缺语言 top 20 ==');
  for (const r of noLang.slice(0, 20)) console.log(`${r.noLang}\t${r.rel}`);
  console.log('\n== description 偏短 top 20 ==');
  for (const r of shortDesc.slice(0, 20)) console.log(`${r.desc}\t${r.rel}`);
}
