import fs from 'node:fs';
import fsp from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {kebabCase} from './tag-slug.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS_DIR = path.join(ROOT, 'docs');
const SITE_BUILD = path.join(ROOT, '.site-build');
const CONTENT_DIR = path.join(SITE_BUILD, 'content');
const CONTENT_DOCS = path.join(CONTENT_DIR, 'docs');
const CONTENT_TAGS = path.join(CONTENT_DIR, 'tags');
const DATA_DIR = path.join(SITE_BUILD, 'data');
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

function encodePath(raw) {
  return raw
    .split('/')
    .map((seg) => {
      if (!seg) return '';
      return encodeURIComponent(seg).replace(/[!'()*]/g, (c) => '%' + c.charCodeAt(0).toString(16).toUpperCase());
    })
    .join('/');
}

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function yamlScalar(v) {
  v = v.trim();
  if (!v) return '';
  if (v[0] === '"') {
    const idx = v.lastIndexOf('"');
    if (idx > 0) {
      try {
        return JSON.parse(v.slice(0, idx + 1));
      } catch {
        return v.slice(1, idx);
      }
    }
    return v.slice(1);
  }
  if (v[0] === "'") {
    const idx = v.lastIndexOf("'");
    const s = idx > 0 ? v.slice(1, idx) : v.slice(1);
    return s.replace(/''/g, "'");
  }
  return v;
}

function parseFlowList(rest) {
  try {
    const arr = JSON.parse(rest);
    if (Array.isArray(arr)) return arr.map((x) => String(x));
  } catch {}
  const inner = rest.replace(/^\[/, '').replace(/\][ \t]*$/, '');
  const out = [];
  let cur = '';
  let quote = null;
  for (let i = 0; i < inner.length; i++) {
    const ch = inner[i];
    if (quote) {
      if (ch === '\\' && quote === '"' && i + 1 < inner.length) {
        cur += inner[++i];
        continue;
      }
      if (ch === quote) quote = null;
      else cur += ch;
    } else if (ch === '"' || ch === "'") {
      quote = ch;
    } else if (ch === ',') {
      const v = cur.trim();
      if (v) out.push(v);
      cur = '';
    } else {
      cur += ch;
    }
  }
  const v = cur.trim();
  if (v) out.push(v);
  return out;
}

function parseFrontmatterMeta(text) {
  const m = /^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(text);
  if (!m) return {title: '', description: '', tags: []};
  const lines = m[1].split(/\r?\n/);
  let title = '';
  let description = '';
  let tags = [];
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (/^title:[ \t]/.test(line)) {
      title = yamlScalar(line.slice(line.indexOf(':') + 1));
    } else if (/^description:[ \t]/.test(line)) {
      description = yamlScalar(line.slice(line.indexOf(':') + 1));
    } else if (/^tags:[ \t]?/.test(line)) {
      const rest = line.slice(line.indexOf(':') + 1).trim();
      if (rest.startsWith('[')) {
        tags = parseFlowList(rest);
      } else if (rest === '') {
        const arr = [];
        for (let j = i + 1; j < lines.length; j++) {
          const lm = /^\s+-\s+(.*)$/.exec(lines[j]);
          if (!lm) break;
          const v = yamlScalar(lm[1]);
          if (v) arr.push(v);
        }
        tags = arr;
      } else {
        tags = rest
          .split(',')
          .map((s) => yamlScalar(s))
          .filter(Boolean);
      }
    }
  }
  return {title, description, tags: tags.filter(Boolean)};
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
  files.sort((a, b) => (a.rel < b.rel ? -1 : a.rel > b.rel ? 1 : 0));
  return files;
}

function writeTagPages(tagMap) {
  fs.mkdirSync(CONTENT_TAGS, {recursive: true});
  const tags = [...tagMap.entries()]
    .map(([slug, t]) => ({slug, name: t.name, docs: t.docs, tagEntries: t.tagEntries || []}))
    .sort((a, b) => (a.slug < b.slug ? -1 : a.slug > b.slug ? 1 : 0));

  const slugByTag = {};
  for (const t of tags) {
    for (const [tag, slug] of t.tagEntries) slugByTag[tag] = slug;
  }

  for (const t of tags) {
    const docs = t.docs.sort((a, b) => (a.href < b.href ? -1 : a.href > b.href ? 1 : 0));
    const title = `${docs.length} 篇文档带有标签「${t.name}」`;
    const fm = [
      '---',
      `title: ${JSON.stringify(title)}`,
      `url: ${JSON.stringify('/docs/tags/' + t.slug + '/')}`,
      'layout: "tag"',
      'tag_name: ' + JSON.stringify(t.name),
      'tag_count: ' + docs.length,
      '---',
      '',
    ].join('\n');
    const parts = [];
    for (const d of docs) {
      let item = `<article class="tag-doc"><h2><a href="${escapeHtml(d.href)}">${escapeHtml(d.title)}</a></h2>`;
      if (d.description) item += `<p>${escapeHtml(d.description)}</p>`;
      item += '</article>';
      parts.push(item);
    }
    const body = parts.join('\n') + '\n';
    fs.writeFileSync(path.join(CONTENT_TAGS, `${t.slug}.md`), fm + body, 'utf8');
  }

  // All-tags index page at /docs/tags/
  const allTitle = '标签';
  const allFm = [
    '---',
    `title: ${JSON.stringify(allTitle)}`,
    'url: "/docs/tags/"',
    'layout: "tags"',
    '---',
    '',
  ].join('\n');
  const cloud = tags
    .map(
      (t) =>
        `<li><a rel="tag" class="tag-chip tag-chip-count" href="/docs/tags/${escapeHtml(t.slug)}/">${escapeHtml(t.name)}<span class="tag-count">${t.docs.length}</span></a></li>`,
    )
    .join('\n');
  fs.writeFileSync(path.join(CONTENT_TAGS, 'zz-all-tags.md'), allFm + `<ul class="tag-cloud">\n${cloud}\n</ul>\n`, 'utf8');

  fs.mkdirSync(DATA_DIR, {recursive: true});
  fs.writeFileSync(
    path.join(DATA_DIR, 'tags.json'),
    JSON.stringify(
      {
        generatedAt: new Date().toISOString(),
        slugByTag,
        tags: tags.map((t) => ({slug: t.slug, name: t.name, count: t.docs.length})),
      },
      null,
      0,
    ),
    'utf8',
  );
  return tags.length;
}

function writeSearchPage() {
  const fm = [
    '---',
    'title: "搜索文档"',
    'url: "/search/"',
    'layout: "search"',
    'noindex: true',
    '---',
    '',
  ].join('\n');
  fs.writeFileSync(path.join(CONTENT_DIR, 'search.md'), fm, 'utf8');
}

async function main() {
  fs.rmSync(CONTENT_DIR, {recursive: true, force: true});
  fs.mkdirSync(CONTENT_DOCS, {recursive: true});
  fs.mkdirSync(CONTENT_TAGS, {recursive: true});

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
    tasks.push({...f, outAbs, url, stem, meta: null});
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
      t.meta = parseFrontmatterMeta(text);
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

  // Build tag index from parsed frontmatter.
  const tagMap = new Map();
  for (const t of tasks) {
    const meta = t.meta || {title: '', description: '', tags: []};
    if (!meta.tags.length) continue;
    const href = encodePath(t.url);
    const title = meta.title || t.stem;
    for (const rawTag of meta.tags) {
      const tag = String(rawTag).trim();
      if (!tag) continue;
      const slug = kebabCase(tag);
      if (!slug) continue;
      let entry = tagMap.get(slug);
      if (!entry) {
        entry = {name: tag, docs: [], tagSet: new Set()};
        tagMap.set(slug, entry);
      }
      if (!entry.tagSet.has(tag)) entry.tagSet.add(tag);
      entry.docs.push({title, description: meta.description || '', href});
    }
  }
  for (const [slug, entry] of tagMap.entries()) {
    entry.tagEntries = [...entry.tagSet].map((name) => [name, slug]);
  }
  const tagCount = writeTagPages(tagMap);
  writeSearchPage();

  fs.mkdirSync(SITE_BUILD, {recursive: true});
  await fsp.writeFile(URL_MAP_FILE, JSON.stringify(urlMap), 'utf8');
  const secs = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(`[prepare] ${processed} docs -> .site-build/content (${admonitions} admonitions, ${tagCount} tags, ${secs}s)`);
}

main().catch((err) => {
  console.error('[prepare] failed:', err);
  process.exit(1);
});
