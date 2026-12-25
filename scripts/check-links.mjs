// 校验 docs/ 下的站内链接与图片引用：相对 .md/.mdx、/docs/... 以及 /img/... 静态资源。
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS = path.join(ROOT, 'docs');
const STATIC = path.join(ROOT, 'static');

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, {withFileTypes: true})) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out);
    else out.push(p);
  }
  return out;
}

const docFiles = walk(DOCS).filter((p) => /\.(md|mdx)$/.test(p) && !path.basename(p).startsWith('_'));
const staticFiles = new Set(walk(STATIC).map((p) => '/' + path.relative(STATIC, p).split(path.sep).join('/')));
const sourceFiles = new Set(docFiles.map((p) => path.relative(DOCS, p).split(path.sep).join('/')));

function docUrlsFor(rel) {
  const stem = rel.replace(/\.(md|mdx)$/, '');
  const parts = stem.split('/');
  if (parts[parts.length - 1] === 'index') return `/docs/${parts.slice(0, -1).join('/')}/`;
  return `/docs/${stem}/`;
}
const urlSet = new Set([...sourceFiles].map(docUrlsFor));

function decode(s) {
  try { return decodeURIComponent(s); } catch { return s; }
}

const linkRe = /!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;
const broken = [];
let checked = 0;
for (const abs of docFiles) {
  const rel = path.relative(DOCS, abs).split(path.sep).join('/');
  const lines = fs.readFileSync(abs, 'utf8').split(/\r?\n/);
  let fence = false;
  lines.forEach((line, idx) => {
    if (/^\s*(```|~~~)/.test(line)) { fence = !fence; return; }
    if (fence) return;
    for (const m of line.matchAll(linkRe)) {
      let href = m[1].trim();
      if (!href || /^(?:[a-z][a-z0-9+.-]*:|\/\/|#|\{\{)/i.test(href)) continue;
      href = decode(href.split('#')[0].split('?')[0]);
      if (!href) continue;
      checked++;
      if (href.startsWith('/')) {
        if (href.startsWith('/docs/')) {
          const cand = href.endsWith('/') ? href : href + '/';
          if (urlSet.has(cand) || urlSet.has(href)) continue;
          const asSrc = 'docs/' + href.replace(/^\/docs\//, '').replace(/\/$/, '') + '.mdx';
          if (sourceFiles.has(asSrc)) continue;
          broken.push(`${rel}:${idx + 1} -> ${href} (缺少文档)`);
        } else if (staticFiles.has(href)) {
          continue;
        } else {
          broken.push(`${rel}:${idx + 1} -> ${href} (缺少静态资源)`);
        }
      } else {
        const base = path.posix.dirname(rel);
        const joined = path.posix.normalize(path.posix.join(base, href)).replace(/\/$/, '') || '.';
        const candidates = joined === '.'
          ? [rel]
          : [joined, joined + '.md', joined + '.mdx', joined + '/index.md', joined + '/index.mdx'];
        if (candidates.some((c) => sourceFiles.has(c))) continue;
        const staticCand = '/' + joined;
        if (staticFiles.has(staticCand)) continue;
        broken.push(`${rel}:${idx + 1} -> ${href} (相对路径未命中)`);
      }
    }
  });
}

if (broken.length) {
  console.error(`发现 ${broken.length} 处失效链接/资源引用（已检查 ${checked} 处）：`);
  for (const b of broken.slice(0, 200)) console.error('  ' + b);
  process.exit(1);
}
console.log(`链接检查通过：${docFiles.length} 篇文档，${checked} 处站内链接/静态引用。`);
