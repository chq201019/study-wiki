import fs from 'node:fs';
import fsp from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS_DIR = path.join(ROOT, 'docs');
const SITE_BUILD = path.join(ROOT, '.site-build');
const CONTENT_DIR = path.join(SITE_BUILD, 'content');
const CONTENT_DOCS = path.join(CONTENT_DIR, 'docs');
const URL_MAP_FILE = path.join(SITE_BUILD, 'url-map.json');

const t0 = Date.now();

function docUrl(rel) {
  const parts = rel.split('/');
  const base = parts[parts.length - 1];
  const stem = base.replace(/\.(md|mdx)$/i, '');
  const dir = parts.slice(0, -1).join('/');
  if (stem === 'index') return `/docs/${dir ? dir + '/' : ''}`;
  return `/docs/${dir ? dir + '/' : ''}${stem}/`;
}

function convertAdmonitions(text, file) {
  if (!text.includes(':::')) return {text, count: 0};
  const lines = text.split('\n');
  const out = new Array(lines.length);
  let fence = null;
  let open = false;
  let count = 0;
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (fence) {
      const close = /^[ \t]*(`{3,}|~{3,})[ \t]*$/.exec(line);
      if (close && close[1][0] === fence.ch && close[1].length >= fence.len) fence = null;
      out[i] = line;
      continue;
    }
    const fm = /^[ \t]*(`{3,}|~{3,})/.exec(line);
    if (fm) {
      fence = {ch: fm[1][0], len: fm[1].length};
      out[i] = line;
      continue;
    }
    const m = /^[ \t]*:::([a-zA-Z]+)\[(.*)\][ \t]*$/.exec(line);
    if (m) {
      if (open) throw new Error(`nested admonition in ${file}:${i + 1}`);
      const type = m[1].toLowerCase();
      const titleB64 = Buffer.from(m[2], 'utf8').toString('base64');
      out[i] = `{{< admonition type="${type}" title="${titleB64}" >}}`;
      open = true;
      count++;
      continue;
    }
    if (/^[ \t]*:::[ \t]*$/.test(line)) {
      if (!open) throw new Error(`unexpected admonition close in ${file}:${i + 1}`);
      out[i] = '{{< /admonition >}}';
      open = false;
      continue;
    }
    if (/^[ \t]*:::/.test(line)) {
      throw new Error(`unrecognized admonition syntax in ${file}:${i + 1}: ${line}`);
    }
    out[i] = line;
  }
  if (open) throw new Error(`unclosed admonition in ${file}`);
  return {text: out.join('\n'), count};
}

function injectFrontmatter(text, url, file) {
  const m = /^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(text);
  if (!m) throw new Error(`missing frontmatter: ${file}`);
  if (/^url:/m.test(m[1])) throw new Error(`frontmatter already has url: ${file}`);
  return `---\n${m[1]}\nurl: "${url}"\n---\n` + text.slice(m[0].length);
}

function walkDocs() {
  const entries = fs.readdirSync(DOCS_DIR, {withFileTypes: true, recursive: true});
  const files = [];
  for (const e of entries) {
    if (!e.isFile()) continue;
    if (!/\.(md|mdx)$/i.test(e.name)) continue;
    if (e.name.startsWith('_')) continue;
    const parent = e.parentPath || e.path;
    const abs = path.join(parent, e.name);
    const rel = path.relative(DOCS_DIR, abs).split(path.sep).join('/');
    if (rel.split('/').some((seg) => seg.startsWith('_'))) continue;
    files.push({abs, rel, name: e.name, parent});
  }
  return files;
}

async function main() {
  fs.rmSync(CONTENT_DIR, {recursive: true, force: true});
  fs.mkdirSync(CONTENT_DOCS, {recursive: true});

  const files = walkDocs();
  const urlMap = {};
  const outDirs = new Set();
  const tasks = [];
  let skipped = 0;

  for (const f of files) {
    const parts = f.rel.split('/');
    const base = parts[parts.length - 1];
    const stem = base.replace(/\.(md|mdx)$/i, '');
    const dirRel = parts.slice(0, -1).join('/');
    const url = docUrl(f.rel);
    if (urlMap[url]) throw new Error(`duplicate URL ${url}: ${urlMap[url]} vs ${f.rel}`);

    let outName;
    if (stem === 'index') {
      outName = 'zz_index_page.md';
      let n = 1;
      while (
        fs.existsSync(path.join(f.parent, outName)) ||
        fs.existsSync(path.join(f.parent, outName.replace(/\.md$/, '.mdx')))
      ) {
        outName = `zz_index_page_${n++}.md`;
      }
    } else {
      outName = `${stem}.md`;
    }
    const outRel = dirRel ? `${dirRel}/${outName}` : outName;
    const outAbs = path.join(CONTENT_DOCS, ...outRel.split('/'));
    outDirs.add(path.dirname(outAbs));
    urlMap[url] = f.rel;
    tasks.push({...f, outAbs, url});
  }

  for (const d of outDirs) fs.mkdirSync(d, {recursive: true});

  let admonitions = 0;
  let processed = 0;
  let idx = 0;
  const CONCURRENCY = 32;

  async function worker() {
    while (true) {
      const i = idx++;
      if (i >= tasks.length) break;
      const t = tasks[i];
      let text = await fsp.readFile(t.abs, 'utf8');
      text = injectFrontmatter(text, t.url, t.rel);
      const conv = convertAdmonitions(text, t.rel);
      admonitions += conv.count;
      await fsp.writeFile(t.outAbs, conv.text, 'utf8');
      processed++;
      if (processed % 10000 === 0) {
        process.stdout.write(`[prepare] ${processed}/${tasks.length} (${((Date.now() - t0) / 1000).toFixed(1)}s)\n`);
      }
    }
  }
  await Promise.all(Array.from({length: CONCURRENCY}, () => worker()));

  fs.mkdirSync(SITE_BUILD, {recursive: true});
  await fsp.writeFile(URL_MAP_FILE, JSON.stringify(urlMap), 'utf8');
  const secs = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(`[prepare] ${processed} docs -> .site-build/content (${admonitions} admonitions, ${secs}s)`);
}

main().catch((err) => {
  console.error('[prepare] failed:', err);
  process.exit(1);
});
