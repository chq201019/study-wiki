// 引入 KaTeX 样式，让 $...$ 数学公式正确排版。
// 这样写的原因：CSS 里引用 node_modules 的字体路径不稳定，
// 交给打包器处理会把 woff2 一并产出到 assets/，产物自包含、不依赖 CDN。
import 'katex/dist/katex.min.css';
