import fs from 'node:fs';
import fsp from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const BUILD_DIR = path.join(ROOT, 'build');
const URL_MAP_FILE = path.join(ROOT, '.site-build', 'url-map.json');

const t0 = Date.now();

function encodePath(raw) {
  return raw
    .split('/')
    .map((seg) => {
      if (!seg) return '';
      return encodeURIComponent(seg).replace(/[!'()*]/g, (c) => '%' + c.charCodeAt(0).toString(16).toUpperCase());
    })
    .join('/');
}

function splitUrl(h) {
  let p = h;
  let hash = '';
  const hi = p.indexOf('#');
  if (hi >= 0) {
    hash = p.slice(hi);
    p = p.slice(0, hi);
  }
  let query = '';
  const qi = p.indexOf('?');
  if (qi >= 0) {
    query = p.slice(qi);
    p = p.slice(0, qi);
  }
  return {path: p, suffix: query + hash};
}

function safeDecode(s) {
  try {
    return decodeURIComponent(s);
  } catch {
    return s;
  }
}

async function main() {
  if (!fs.existsSync(URL_MAP_FILE)) throw new Error('missing .site-build/url-map.json (run prepare-content first)');
  if (!fs.existsSync(BUILD_DIR)) throw new Error('missing build/ (run hugo first)');
  const urlMap = JSON.parse(fs.readFileSync(URL_MAP_FILE, 'utf8'));
  const sourceToUrl = new Map();
  for (const [url, src] of Object.entries(urlMap)) sourceToUrl.set(src, url);

  const allEntries = fs.readdirSync(BUILD_DIR, {withFileTypes: true, recursive: true});
  const buildSet = new Set();
  const htmlFiles = [];
  for (const e of allEntries) {
    if (!e.isFile()) continue;
    const parent = e.parentPath || e.path;
    const rel = path.relative(BUILD_DIR, path.join(parent, e.name)).split(path.sep).join('/');
    buildSet.add(rel);
    if (/\.html$/i.test(e.name) && !rel.startsWith('pagefind/')) htmlFiles.push(rel);
  }

  function existsBuildPath(urlPath) {
    if (urlPath === '/' || urlPath === '') return buildSet.has('index.html');
    const p = urlPath.replace(/^\/+/, '');
    if (urlPath.endsWith('/')) return buildSet.has(p + 'index.html');
    if (buildSet.has(p)) return true;
    if (buildSet.has(p + '/index.html')) return true;
    if (buildSet.has(p + '.html')) return true;
    return false;
  }

  const stats = {
    files: htmlFiles.length,
    changedFiles: 0,
    rewrittenMd: 0,
    rewrittenRelative: 0,
    validatedAbsDocs: 0,
    validatedStatic: 0,
    validatedSrc: 0,
    unresolved: 0,
  };
  const unresolvedExamples = [];
  const unresolvedByHref = new Map();

  function recordUnresolved(pageUrl, href, reason) {
    stats.unresolved++;
    unresolvedByHref.set(href, (unresolvedByHref.get(href) || 0) + 1);
    if (unresolvedExamples.length < 50) unresolvedExamples.push(`${pageUrl} -> ${href} [${reason}]`);
  }

  function makeResolver(pageUrl, sourceRel) {
    const srcDir = sourceRel ? path.posix.dirname(sourceRel) : null;
    const pageDir = pageUrl.endsWith('/') ? pageUrl : path.posix.dirname(pageUrl) + '/';

    function resolveHref(href) {
      if (!href) return null;
      const trimmed = href.trim();
      if (!trimmed || trimmed.startsWith('#')) return null;
      if (/^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(trimmed)) return null;
      const {path: rawPath, suffix} = splitUrl(trimmed);
      if (!rawPath) return null;

      if (/\.(md|mdx)$/i.test(rawPath)) {
        const decoded = safeDecode(rawPath);
        let targetRel;
        if (decoded.startsWith('/docs/')) {
          targetRel = decoded.slice('/docs/'.length);
        } else if (decoded.startsWith('/')) {
          recordUnresolved(pageUrl, href, 'md-absolute-non-docs');
          return null;
        } else {
          if (!srcDir) {
            recordUnresolved(pageUrl, href, 'md-relative-no-source');
            return null;
          }
          targetRel = path.posix.normalize(path.posix.join(srcDir, decoded));
        }
        targetRel = targetRel.replace(/^\.\//, '');
        if (targetRel.startsWith('../') || targetRel === '..') {
          recordUnresolved(pageUrl, href, 'md-outside-docs');
          return null;
        }
        const targetUrl = sourceToUrl.get(targetRel);
        if (!targetUrl) {
          recordUnresolved(pageUrl, href, 'md-target-missing');
          return null;
        }
        stats.rewrittenMd++;
        return encodePath(targetUrl) + suffix;
      }

      const decoded = safeDecode(rawPath);
      if (decoded.startsWith('/docs/') || decoded === '/docs' || decoded === '/docs/') {
        if (!existsBuildPath(decoded)) {
          recordUnresolved(pageUrl, href, 'abs-docs-missing');
          return null;
        }
        stats.validatedAbsDocs++;
        return null;
      }
      if (decoded.startsWith('/')) {
        if (!existsBuildPath(decoded)) {
          recordUnresolved(pageUrl, href, 'root-static-missing');
          return null;
        }
        stats.validatedStatic++;
        return null;
      }

      // Relative non-.md link: try to resolve as a doc source-relative first.
      if (srcDir) {
        const joined = path.posix.normalize(path.posix.join(srcDir, decoded));
        const cand = joined.replace(/\/$/, '');
        const candidates = [];
        if (cand && cand !== '.' && !cand.startsWith('..')) {
          candidates.push(cand + '.md', cand + '.mdx', cand + '/index.md', cand + '/index.mdx');
        }
        for (const c of candidates) {
          const targetUrl = sourceToUrl.get(c);
          if (targetUrl) {
            stats.rewrittenRelative++;
            return encodePath(targetUrl) + suffix;
          }
        }
      }
      // Fall back to browser-relative resolution against the page URL.
      const resolved = path.posix.normalize(path.posix.join(pageDir, decoded));
      if (existsBuildPath(resolved)) {
        stats.validatedStatic++;
        return null;
      }
      recordUnresolved(pageUrl, href, 'relative-missing');
      return null;
    }

    function resolveSrc(src) {
      if (!src) return;
      const trimmed = src.trim();
      if (!trimmed || /^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i.test(trimmed)) return;
      const {path: rawPath} = splitUrl(trimmed);
      if (!rawPath) return;
      const decoded = safeDecode(rawPath);
      if (decoded.startsWith('/')) {
        if (existsBuildPath(decoded)) stats.validatedSrc++;
        else recordUnresolved(pageUrl, src, 'src-missing');
      } else if (srcDir) {
        const resolved = path.posix.normalize(path.posix.join(srcDir, decoded));
        if (sourceToUrl.has(resolved) || buildSet.has(resolved)) stats.validatedSrc++;
        else recordUnresolved(pageUrl, src, 'src-relative-missing');
      }
    }

    return {resolveHref, resolveSrc};
  }

  function transformHtml(html, pageUrl, sourceRel) {
    const {resolveHref, resolveSrc} = makeResolver(pageUrl, sourceRel);
    let changed = false;
    const out = html.replace(/<[a-zA-Z][^<>]*>/g, (tag) => {
      if (!/\b(?:href|src)\s*=/i.test(tag)) return tag;
      const newTag = tag.replace(
        /(\s)(href|src)(\s*=\s*)(["'])([^"']*)\4/gi,
        (m, ws, attr, eq, quote, value) => {
          const name = attr.toLowerCase();
          if (name === 'href') {
            const next = resolveHref(value);
            if (next !== null && next !== value) {
              changed = true;
              return `${ws}${attr}${eq}${quote}${next}${quote}`;
            }
            return m;
          }
          resolveSrc(value);
          return m;
        },
      );
      return newTag;
    });
    return {html: changed ? out : html, changed};
  }

  let idx = 0;
  const CONCURRENCY = 32;
  async function worker() {
    while (true) {
      const i = idx++;
      if (i >= htmlFiles.length) break;
      const rel = htmlFiles[i];
      const abs = path.join(BUILD_DIR, ...rel.split('/'));
      const pageUrl = rel === 'index.html' ? '/' : '/' + rel.replace(/index\.html$/, '');
      const sourceRel = urlMap[pageUrl] || null;
      const html = await fsp.readFile(abs, 'utf8');
      const res = transformHtml(html, pageUrl, sourceRel);
      if (res.changed) {
        await fsp.writeFile(abs, res.html, 'utf8');
        stats.changedFiles++;
      }
      if ((i + 1) % 10000 === 0) {
        process.stdout.write(`[rewrite] ${i + 1}/${htmlFiles.length} (${((Date.now() - t0) / 1000).toFixed(1)}s)\n`);
      }
    }
  }
  await Promise.all(Array.from({length: CONCURRENCY}, () => worker()));

  const secs = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(
    `[rewrite] ${stats.files} html (${stats.changedFiles} changed): .md links rewritten ${stats.rewrittenMd}, relative doc links rewritten ${stats.rewrittenRelative}, /docs links validated ${stats.validatedAbsDocs}, static links validated ${stats.validatedStatic + stats.validatedSrc}, unresolved ${stats.unresolved} (${secs}s)`,
  );
  if (stats.unresolved > 0) {
    console.error('[rewrite] unresolved examples:');
    for (const ex of unresolvedExamples) console.error('  ' + ex);
    const top = [...unresolvedByHref.entries()].sort((a, b) => b[1] - a[1]).slice(0, 15);
    console.error('[rewrite] top unresolved hrefs:');
    for (const [h, c] of top) console.error(`  ${c}x ${h}`);
    process.exit(1);
  }
}

main().catch((err) => {
  console.error('[rewrite] failed:', err);
  process.exit(1);
});
