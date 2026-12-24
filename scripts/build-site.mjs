import fs from 'node:fs';
import fsp from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {spawn, spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const BUILD_DIR = path.join(ROOT, 'build');
const SITE_BUILD = path.join(ROOT, '.site-build');
const isWin = process.platform === 'win32';

const t0 = Date.now();
const timings = [];

function run(label, cmd, args, opts = {}) {
  const t = Date.now();
  const res = spawnSync(cmd, args, {cwd: ROOT, stdio: 'inherit', shell: false, ...opts});
  const ms = Date.now() - t;
  if (res.error) throw new Error(`${label}: ${res.error.message}`);
  if (res.status !== 0) throw new Error(`${label} exited with code ${res.status}`);
  timings.push([label, ms]);
  return ms;
}

function runAsync(label, cmd, args) {
  return new Promise((resolve, reject) => {
    const child = spawn(cmd, args, {cwd: ROOT, stdio: 'inherit', shell: false});
    child.on('error', (err) => reject(new Error(`${label}: ${err.message}`)));
    child.on('exit', (code, signal) => {
      if (code === 0) resolve();
      else reject(new Error(`${label} exited with code ${code}${signal ? ` (${signal})` : ''}`));
    });
  });
}

function resolveHugo() {
  const candidates = [];
  if (process.env.HUGO_BIN) candidates.push(process.env.HUGO_BIN);
  candidates.push(path.join(ROOT, 'tools', 'bin', isWin ? 'hugo.exe' : 'hugo'));
  candidates.push(path.join(ROOT, 'tools', 'bin', 'hugo.exe'));
  candidates.push(path.join(ROOT, 'tools', 'bin', 'hugo'));
  for (const c of candidates) {
    if (fs.existsSync(c)) return c;
  }
  return 'hugo';
}

function findInDir(dir, names, depth = 0) {
  if (depth > 5 || !fs.existsSync(dir)) return null;
  let entries;
  try {
    entries = fs.readdirSync(dir, {withFileTypes: true});
  } catch {
    return null;
  }
  for (const e of entries) {
    if (e.isFile() && names.includes(e.name.toLowerCase())) return path.join(dir, e.name);
  }
  for (const e of entries) {
    if (e.isDirectory()) {
      const hit = findInDir(path.join(dir, e.name), names, depth + 1);
      if (hit) return hit;
    }
  }
  return null;
}

function resolvePagefind() {
  if (process.env.PAGEFIND_BIN) return process.env.PAGEFIND_BIN;
  const pfDir = path.join(ROOT, 'node_modules', '@pagefind');
  const names = isWin ? ['pagefind_extended.exe', 'pagefind.exe'] : ['pagefind_extended', 'pagefind'];
  const hit = findInDir(pfDir, names);
  if (hit) return hit;
  const binDir = path.join(ROOT, 'node_modules', '.bin');
  for (const n of isWin ? ['pagefind.cmd', 'pagefind.exe', 'pagefind'] : ['pagefind']) {
    const p = path.join(binDir, n);
    if (fs.existsSync(p)) return p;
  }
  return 'pagefind';
}

function collectDocHtml() {
  const docsDir = path.join(BUILD_DIR, 'docs');
  const entries = fs.readdirSync(docsDir, {withFileTypes: true, recursive: true});
  const files = [];
  for (const e of entries) {
    if (!e.isFile() || e.name !== 'index.html') continue;
    const parent = e.parentPath || e.path;
    const abs = path.join(parent, e.name);
    const rel = path.relative(BUILD_DIR, abs).split(path.sep).join('/');
    if (rel.startsWith('docs/tags/')) continue;
    files.push({rel, abs, size: fs.statSync(abs).size});
  }
  files.sort((a, b) => (a.rel < b.rel ? -1 : a.rel > b.rel ? 1 : 0));
  return files;
}

// Pagefind's zh segmenter keeps roughly 80x the HTML size in memory while
// indexing (~1.5 GB for 24 MB of HTML), so a single run over the 2 GB docs tree
// fails. Split the pages into byte-budgeted shards, index each shard from a
// hardlinked staging tree (URLs stay /docs/.../), and merge at runtime with
// pagefind.mergeIndex() using the manifest at /pagefind/shards.json.
const SHARD_MAX_BYTES = 24 * 1024 * 1024;
const SHARD_MAX_PAGES = 4000;
const SHARD_FRAGMENTS = 100;

function planPagefindShards(files) {
  const shards = [];
  let current = null;
  for (const f of files) {
    if (
      !current ||
      current.bytes + f.size > SHARD_MAX_BYTES ||
      current.files.length >= SHARD_MAX_PAGES
    ) {
      current = {files: [], bytes: 0};
      shards.push(current);
    }
    current.files.push(f);
    current.bytes += f.size;
  }
  return shards;
}

function pagefindConcurrency() {
  const env = parseInt(process.env.PAGEFIND_SHARDS_CONCURRENCY || '', 10);
  if (Number.isFinite(env) && env > 0) return env;
  const totalGB = os.totalmem() / 1024 ** 3;
  const cpus = os.cpus().length || 1;
  if (totalGB >= 12 && cpus >= 8) return 4;
  if (totalGB >= 6 && cpus >= 2) return 2;
  return 1;
}

async function stageShards(shards, stageRoot) {
  fs.rmSync(stageRoot, {recursive: true, force: true});
  const assignments = [];
  for (let i = 0; i < shards.length; i++) {
    const name = `shard-${String(i).padStart(2, '0')}`;
    for (const f of shards[i].files) {
      assignments.push({
        src: f.abs,
        dst: path.join(stageRoot, name, ...f.rel.split('/')),
      });
    }
  }
  const createdDirs = new Set();
  for (const a of assignments) {
    const dir = path.dirname(a.dst);
    if (createdDirs.has(dir)) continue;
    createdDirs.add(dir);
    fs.mkdirSync(dir, {recursive: true});
  }
  let next = 0;
  const CONCURRENCY = 48;
  async function worker() {
    while (true) {
      const i = next++;
      if (i >= assignments.length) break;
      const a = assignments[i];
      try {
        await fsp.link(a.src, a.dst);
      } catch {
        await fsp.copyFile(a.src, a.dst);
      }
    }
  }
  await Promise.all(Array.from({length: CONCURRENCY}, () => worker()));
}

async function runPagefind(pagefind) {
  const tStart = Date.now();
  const files = collectDocHtml();
  if (!files.length) throw new Error('no docs html found for pagefind');
  const shards = planPagefindShards(files);
  const stageRoot = path.join(SITE_BUILD, 'pagefind-shards');
  const pfOut = path.join(BUILD_DIR, 'pagefind');
  fs.rmSync(pfOut, {recursive: true, force: true});

  const tStage = Date.now();
  await stageShards(shards, stageRoot);
  console.log(
    `[pagefind] staged ${files.length} pages into ${shards.length} shards in ${((Date.now() - tStage) / 1000).toFixed(1)}s`,
  );

  const concurrency = pagefindConcurrency();
  console.log(`[pagefind] indexing with concurrency ${concurrency}`);
  const extraShards = [];
  const languages = new Set();
  let indexed = 0;
  let next = 0;
  let firstError = null;
  let completed = 0;
  const tIndex = Date.now();

  async function worker() {
    while (true) {
      if (firstError) return;
      const i = next++;
      if (i >= shards.length) return;
      const shard = shards[i];
      const name = `shard-${String(i).padStart(2, '0')}`;
      const outDir = i === 0 ? pfOut : path.join(pfOut, 'shards', name);
      try {
        await fsp.mkdir(outDir, {recursive: true});
        const ts = Date.now();
        const rel = (p) => path.relative(ROOT, p).split(path.sep).join('/');
        await runAsync(`pagefind ${name}`, pagefind, [
          '--site',
          rel(path.join(stageRoot, name)),
          '--output-path',
          rel(outDir),
          '--force-language',
          'zh',
          '--max-fragments',
          String(SHARD_FRAGMENTS),
          '--quiet',
        ]);
        const entryFile = path.join(outDir, 'pagefind-entry.json');
        if (!fs.existsSync(entryFile)) throw new Error(`pagefind ${name} wrote no pagefind-entry.json`);
        const entry = JSON.parse(fs.readFileSync(entryFile, 'utf8'));
        const langs = Object.keys(entry.languages || {});
        for (const l of langs) languages.add(l);
        const pages = langs.reduce((sum, l) => sum + (entry.languages[l].page_count || 0), 0);
        if (pages !== shard.files.length) {
          throw new Error(`pagefind ${name}: expected ${shard.files.length} pages, indexed ${pages}`);
        }
        indexed += pages;
        if (i > 0) extraShards.push(`/pagefind/shards/${name}/`);
        completed++;
        console.log(
          `[pagefind] ${name} ${completed}/${shards.length}: ${pages} pages (${(shard.bytes / 1048576).toFixed(1)}MB) in ${((Date.now() - ts) / 1000).toFixed(1)}s`,
        );
      } catch (err) {
        if (!firstError) firstError = err;
        return;
      }
    }
  }
  await Promise.all(Array.from({length: concurrency}, () => worker()));
  if (firstError) throw firstError;

  if (indexed !== files.length) {
    throw new Error(`pagefind indexed ${indexed} pages, expected ${files.length}`);
  }
  extraShards.sort();
  fs.writeFileSync(
    path.join(pfOut, 'shards.json'),
    JSON.stringify(
      {
        primary: '/pagefind/',
        shards: extraShards,
        shardCount: shards.length,
        pageCount: indexed,
        language: [...languages][0] || 'zh',
      },
      null,
      2,
    ) + '\n',
    'utf8',
  );

  const tClean = Date.now();
  fs.rmSync(stageRoot, {recursive: true, force: true});
  console.log(`[pagefind] indexing finished in ${((Date.now() - tIndex) / 1000).toFixed(1)}s, cleanup ${((Date.now() - tClean) / 1000).toFixed(1)}s`);

  const ms = Date.now() - tStart;
  timings.push(['pagefind', ms]);
  console.log(`[pagefind] ${shards.length} shards, ${indexed} pages indexed in ${(ms / 1000).toFixed(1)}s`);
  return ms;
}

function main() {
  const node = process.execPath;

  run('prepare-content', node, [path.join(ROOT, 'scripts', 'prepare-content.mjs')]);
  run('build-nav', node, [path.join(ROOT, 'scripts', 'build-nav.mjs')]);

  const hugo = resolveHugo();
  console.log(`[build] hugo: ${hugo}`);
  run('hugo', hugo, [
    '--source',
    ROOT,
    '--destination',
    BUILD_DIR,
    '--cacheDir',
    path.join(SITE_BUILD, 'cache'),
    '--cleanDestinationDir',
  ]);

  if (!fs.existsSync(path.join(BUILD_DIR, 'index.html'))) {
    throw new Error('hugo produced no build/index.html');
  }

  run('rewrite-links', node, [path.join(ROOT, 'scripts', 'rewrite-links.mjs')]);

  const pagefind = resolvePagefind();
  console.log(`[build] pagefind: ${pagefind}`);

  // Extras
  const tExtra = Date.now();
  fs.writeFileSync(path.join(BUILD_DIR, '.nojekyll'), '');
  fs.writeFileSync(
    path.join(BUILD_DIR, 'robots.txt'),
    'User-agent: *\nAllow: /\nSitemap: https://study.chennet.dpdns.org/sitemap.xml\n',
    'utf8',
  );
  // Per-sidebar JSON for client-side lazy expansion of collapsed categories.
  const navData = JSON.parse(fs.readFileSync(path.join(SITE_BUILD, 'data', 'nav.json'), 'utf8'));
  const sidebarsOut = path.join(BUILD_DIR, 'data', 'sidebars');
  fs.mkdirSync(sidebarsOut, {recursive: true});
  for (const [id, tree] of Object.entries(navData.sidebars)) {
    fs.writeFileSync(path.join(sidebarsOut, `${id}.json`), JSON.stringify(tree), 'utf8');
  }
  timings.push(['extras', Date.now() - tExtra]);

  return runPagefind(pagefind).then(() => {
    const total = Date.now() - t0;
    console.log('[build] done in ' + (total / 1000).toFixed(1) + 's');
    for (const [label, ms] of timings) {
      console.log(`  ${label.padEnd(16)} ${(ms / 1000).toFixed(1)}s`);
    }
  });
}

try {
  const p = main();
  if (p && typeof p.then === 'function') {
    p.catch((err) => {
      console.error('[build] failed:', err.message || err);
      process.exit(1);
    });
  }
} catch (err) {
  console.error('[build] failed:', err.message || err);
  process.exit(1);
}
