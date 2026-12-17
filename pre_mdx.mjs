import fs from "fs";
const { compile } = await import("@mdx-js/mdx");
// 第 2 层 R02：与 docusaurus.config.ts 保持一致的 remarkMath/rehypeKatex 插件，
// 避免把既有合法的 $...$ LaTeX 公式（\frac{...}）误报为 MDX 表达式解析失败；
// 同时仍能捕获真实的 MDX 语法错误（未转义 JSX/裸 <、{...} 表达式、自动链接等）。
const { default: remarkMath } = await import("remark-math");
const { default: rehypeKatex } = await import("rehype-katex");
const files = process.argv.slice(2);
let ok = 0, bad = [];
for (const f of files) {
  try {
    await compile(fs.readFileSync(f, "utf8"), { format: "mdx", remarkPlugins: [remarkMath], rehypePlugins: [rehypeKatex] });
    ok++;
  } catch (e) {
    bad.push([f, e.message.split("\n")[0]]);
  }
}
console.log("MDX " + ok + "/" + files.length);
for (const [f, m] of bad) console.log("FAIL", f, m);
process.exit(bad.length ? 1 : 0);
