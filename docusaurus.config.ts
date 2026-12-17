import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// 第 2 层 R01：导航与搜索的结构辅助（按真实文件判断，缺失目录安全跳过）
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r01 = require('./scripts/r01_structure.js');
// 第 2 层 R02：Rust 累计入口、AI 动态页数、GPIO/中断/定时器 reference 与平台速查表入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r02 = require('./scripts/r02_structure.js');
const r02ReferenceDoc: string | null = r02.firstDocOfDir('reference/r02-rf01-gpio-index');
const r02ReferenceRoute: string = r02.routeOfDocId(r02ReferenceDoc) || '/docs/reference/';
const r02AiPages: number = r02.countAiR02Pages();
// 第 2 层 R03：通信总线 I2C/SPI/UART/CAN reference 入口、AI 动态页数与平台 R01–R03 入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r03 = require('./scripts/r03_structure.js');
const r03ReferenceDoc: string | null = r03.firstDocOfDir('reference/r03-rf01-bus-index');
const r03ReferenceRoute: string = r03.routeOfDocId(r03ReferenceDoc) || '/docs/reference/';
const r03AiPages: number = r03.countAiR03Pages();
// 第 2 层 R04：模拟/电源/电机/电池 reference 入口、AI 动态页数与平台 R01–R04 入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r04 = require('./scripts/r04_structure.js');
const r04ReferenceDoc: string | null = r04.firstDocOfDir('reference/r04-rf01-analog-index');
const r04ReferenceRoute: string = r04.routeOfDocId(r04ReferenceDoc) || '/docs/reference/';
const r04AiPages: number = r04.countAiR04Pages();
// 第 2 层 R05：无线/网络/协议 reference 入口、AI 动态页数与平台 R01–R05 入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r05 = require('./scripts/r05_structure.js');
const r05ReferenceDoc: string | null = r05.firstDocOfDir('reference/r05-rf01-wireless-index');
const r05ReferenceRoute: string = r05.routeOfDocId(r05ReferenceDoc) || '/docs/reference/';
const r05AiPages: number = r05.countAiR05Pages();
// 第 2 层 R06：RTOS/并发/调度 reference 入口、AI 动态页数与平台 R01–R06 入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r06 = require('./scripts/r06_structure.js');
const r06ReferenceDoc: string | null = r06.firstDocOfDir('reference/r06-rf01-rtos-index');
const r06ReferenceRoute: string = r06.routeOfDocId(r06ReferenceDoc) || '/docs/reference/';
const r06AiPages: number = r06.countAiR06Pages();
// 第 2 层 R07：存储/文件系统/OTA reference 入口、AI 动态页数与平台 R01–R07 入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r07 = require('./scripts/r07_structure.js');
const r07ReferenceDoc: string | null = r07.firstDocOfDir('reference/r07-rf01-storage-index');
const r07ReferenceRoute: string = r07.routeOfDocId(r07ReferenceDoc) || '/docs/reference/';
const r07AiPages: number = r07.countAiR07Pages();
// 第 2 层 R08：显示/音频/摄像头/边缘 AI reference 入口、AI 动态页数与平台 R01–R08 入口
// eslint-disable-next-line @typescript-eslint/no-var-requires
const r08 = require('./scripts/r08_structure.js');
const r08ReferenceDoc: string | null = r08.firstDocOfDir('reference/r08-rf01-media-index');
const r08ReferenceRoute: string = r08.routeOfDocId(r08ReferenceDoc) || '/docs/reference/';
const r08AiPages: number = r08.countAiR08Pages();
const d01QuickDoc: string | null = r01.firstDocOfPrefix('ai-coding/d01');
const d02QuickDoc: string | null = r01.firstDocOfPrefix('ai-coding/d02');
const platformIndexDoc: string | null = r01.safeDoc('cheatsheets/platforms/index');
const r01ReferenceEntry: string | null = r01.firstDocOfPrefix('reference/r01-rf01');
const rustTutorialDoc: string | null = r01.safeDoc('software/rust/index');
const aiIndexDoc: string | null = r01.safeDoc('ai-coding/index');

const config: Config = {
  title: 'chennet 的学习站',
  tagline: '软件与硬件双主线：Python / C / C++ · ESP / STM / Linux',
  favicon: 'img/favicon.ico',

  future: {
    v4: true,
    faster: {
      swcJsLoader: true,
      swcJsMinimizer: true,
      swcHtmlMinimizer: true,
      lightningCssMinimizer: true,
      mdxCrossCompilerCache: false,
      rspackBundler: true,
      rspackPersistentCache: false,
      ssgWorkerThreads: false,
      gitEagerVcs: false,
    },
  },

  url: 'https://study.chennet.dpdns.org',
  baseUrl: '/',

  organizationName: 'chennet',
  projectName: 'study-wiki',

  onBrokenLinks: 'throw',
  onDuplicateRoutes: 'throw',

  i18n: {
    defaultLocale: 'zh-Hans',
    locales: ['zh-Hans'],
  },

  markdown: {
    mermaid: true,
    format: 'detect',
  },

  // KaTeX 样式（含字体）随产物打包，见 src/client/katex-css.ts
  clientModules: [require.resolve('./src/client/katex-css.ts')],

  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        indexDocs: true,
        indexBlog: false,
        indexPages: true,
        docsRouteBasePath: ['docs'],
        // 第 2 层 R01：中文分词（jieba）+ 英文并存，补充硬件/型号/工具链术语词典，
        // 保证标题与正文的中文关键词、芯片型号、命令名都能被本地离线搜索命中。
        language: ['zh', 'en'],
        zhUserDictPath: require.resolve('./static/data/zh-user-dict.txt'),
        // 搜索索引构建后由 scripts/postbuild.js 复制到 /assets/search-index.js，
        // nginx 再把 /search-index.json 302 重定向过去。
        // 原因：Cloudflare 免费版的默认缓存扩展名列表里没有 .json，
        // 用 .js 承载才能命中边缘缓存。
        highlightSearchTermsOnTargetPage: true,
        searchResultLimits: 10,
        searchBarShortcut: true,
        searchBarShortcutHint: true,
      },
    ],
  ],

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          editUrl: undefined,
          showLastUpdateTime: false,
          // 第 2 层 R01–R08：文件名前的序号是文档 ID/路由的一部分（旧页已有显式 id；新页由侧栏与 18 万条绝对链接按完整路径引用）。
          numberPrefixParser: false,
          // 数学公式：$...$ 行内，$$...$$ 块级。KaTeX 的 CSS 由 clientModules 引入，
          // 字体从 node_modules 打进产物，不依赖任何境外 CDN。
          remarkPlugins: [remarkMath],
          rehypePlugins: [rehypeKatex],
        },
        blog: false,
        sitemap: {
          changefreq: 'weekly',
          priority: 0.5,
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    colorMode: {
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'chennet 的学习站',
      hideOnScroll: true,
      logo: {
        alt: 'chennet 的学习站',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'dropdown',
          label: '软件编程',
          position: 'left',
          items: [
            {type: 'doc', docId: 'software/index', label: '软件总览'},
            {type: 'docSidebar', sidebarId: 'pythonSidebar', label: 'Python'},
            {type: 'docSidebar', sidebarId: 'cSidebar', label: 'C 语言'},
            {type: 'docSidebar', sidebarId: 'cppSidebar', label: 'C++'},
            {to: '/docs/software/rust/', label: 'Rust 教程（R01+R02+R03+R04+R05+R06+R07+R08 · 6,560 节）'},
          ],
        },
        {
          to: '/docs/software/rust/',
          label: 'Rust 教程（R01+R02+R03+R04+R05+R06+R07+R08 · 6,560 节）',
          position: 'left',
        },
        {
          type: 'dropdown',
          label: '硬件开发',
          position: 'left',
          items: [
            {type: 'doc', docId: 'hardware/index', label: '硬件总览'},
            {type: 'docSidebar', sidebarId: 'espSidebar', label: 'ESP32'},
            {type: 'docSidebar', sidebarId: 'stmSidebar', label: 'STM32'},
            {type: 'docSidebar', sidebarId: 'linuxSidebar', label: 'Linux'},
            {type: 'docSidebar', sidebarId: 'othersSidebar', label: '其他芯片'},
            {to: '/docs/quickstart/', label: '快速上手'},
            {to: '/docs/course/', label: '完整教程'},
          ],
        },
        {
          type: 'dropdown',
          label: 'AI 辅助开发',
          position: 'left',
          items: [
            ...(aiIndexDoc
              ? [{type: 'doc' as const, docId: aiIndexDoc, label: '模块总览'}]
              : [{to: '/docs/ai-coding/', label: '模块总览'}]),
            ...(d01QuickDoc
              ? [{type: 'doc' as const, docId: d01QuickDoc, label: 'D01 工具选型'}]
              : [{to: '/docs/ai-coding/', label: 'D01 工具选型'}]),
            ...(d02QuickDoc
              ? [{type: 'doc' as const, docId: d02QuickDoc, label: 'D02 提示工程'}]
              : [{to: '/docs/ai-coding/', label: 'D02 提示工程'}]),
            {to: '/docs/ai-coding/', label: r02AiPages ? `R02 新增（${r02AiPages} 页）` : 'R02 专题（嵌入式与硬件场景）'},
            {to: '/docs/ai-coding/', label: r03AiPages ? `R03 新增（${r03AiPages} 页）` : 'R03 专题（通信总线与代理实战）'},
            {to: '/docs/ai-coding/', label: r04AiPages ? `R04 新增（${r04AiPages} 页）` : 'R04 专题（模拟/电源/电机/电池）'},
            {to: '/docs/ai-coding/', label: r05AiPages ? `R05 新增（${r05AiPages} 页）` : 'R05 专题（无线/网络/协议与 AI 调试）'},
            {to: '/docs/ai-coding/', label: r06AiPages ? `R06 新增（${r06AiPages} 页）` : 'R06 专题（AI 辅助测试与 RTOS/并发）'},
            {to: '/docs/ai-coding/', label: r07AiPages ? `R07 新增（${r07AiPages} 页）` : 'R07 专题（AI 辅助代码审查与存储/OTA）'},
            {to: '/docs/ai-coding/', label: r08AiPages ? `R08 新增（${r08AiPages} 页）` : 'R08 专题（AI 辅助重构迁移与多媒体）'},
            {type: 'docSidebar', sidebarId: 'aiSidebar', label: '全部 AI 模块（D01–D20）'},
          ],
        },
        {
          type: 'dropdown',
          label: '速查表',
          position: 'left',
          items: [
            {type: 'doc', docId: 'reference/index', label: '速查表总览'},
            {type: 'doc', docId: 'reference/pinout', label: '引脚映射'},
            {type: 'doc', docId: 'reference/error-codes', label: '错误码速查'},
            ...(r02ReferenceDoc
              ? [{type: 'doc' as const, docId: r02ReferenceDoc, label: 'R02 GPIO/中断/定时器速查'}]
              : [{to: r02ReferenceRoute, label: 'R02 GPIO/中断/定时器速查'}]),
            ...(r03ReferenceDoc
              ? [{type: 'doc' as const, docId: r03ReferenceDoc, label: 'R03 通信总线 I2C/SPI/UART/CAN 速查'}]
              : [{to: r03ReferenceRoute, label: 'R03 通信总线速查'}]),
            ...(r04ReferenceDoc
              ? [{type: 'doc' as const, docId: r04ReferenceDoc, label: 'R04 模拟/电源/电机/电池速查'}]
              : [{to: r04ReferenceRoute, label: 'R04 模拟/电源/电机/电池速查'}]),
            ...(r05ReferenceDoc
              ? [{type: 'doc' as const, docId: r05ReferenceDoc, label: 'R05 无线/网络/协议速查'}]
              : [{to: r05ReferenceRoute, label: 'R05 无线/网络/协议速查'}]),
            ...(r06ReferenceDoc
              ? [{type: 'doc' as const, docId: r06ReferenceDoc, label: 'R06 RTOS/并发/调度速查'}]
              : [{to: r06ReferenceRoute, label: 'R06 RTOS/并发/调度速查'}]),
            ...(r07ReferenceDoc
              ? [{type: 'doc' as const, docId: r07ReferenceDoc, label: 'R07 存储/文件系统/OTA 速查'}]
              : [{to: r07ReferenceRoute, label: 'R07 存储/文件系统/OTA 速查'}]),
            ...(r08ReferenceDoc
              ? [{type: 'doc' as const, docId: r08ReferenceDoc, label: 'R08 显示/音频/摄像头/边缘 AI 速查'}]
              : [{to: r08ReferenceRoute, label: 'R08 显示/音频/摄像头/边缘 AI 速查'}]),
            ...(platformIndexDoc
              ? [{type: 'doc' as const, docId: platformIndexDoc, label: '多平台硬件速查表（R01+R02+R03+R04+R05+R06+R07+R08 · 26,640 张）'}]
              : r01ReferenceEntry
                ? [{type: 'doc' as const, docId: r01ReferenceEntry, label: 'R01 速查表入口'}]
                : []),
            {type: 'docSidebar', sidebarId: 'referenceSidebar', label: '全部速查表'},
          ],
        },
        {
          type: 'dropdown',
          label: '学科',
          position: 'left',
          items: [
            {type: 'doc', docId: 'subjects/index', label: '学科总览'},
            {type: 'docSidebar', sidebarId: 'subjectsSidebar', label: '数学 / 物理 / 化学'},
            {type: 'doc', docId: 'subjects/math/index', label: '数学'},
            {type: 'doc', docId: 'subjects/physics/index', label: '物理'},
            {type: 'doc', docId: 'subjects/chemistry/index', label: '化学'},
            {type: 'doc', docId: 'subjects/chinese/index', label: '语文'},
            {type: 'doc', docId: 'subjects/english/index', label: '英语'},
            {type: 'doc', docId: 'subjects/biology/index', label: '生物'},
            {type: 'doc', docId: 'subjects/history/index', label: '历史'},
            {type: 'doc', docId: 'subjects/geography/index', label: '地理'},
            {type: 'doc', docId: 'subjects/politics/index', label: '思想政治'},
          ],
        },
        {to: '/docs/reference/examples', label: '参考示例', position: 'right'},
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: '软件编程',
          items: [
            {label: 'Python', to: '/docs/software/python/'},
            {label: 'C 语言', to: '/docs/software/c/'},
            {label: 'C++', to: '/docs/software/cpp/'},
            {label: 'Rust 教程（R01+R02+R03+R04+R05+R06+R07+R08 · 6,560 节）', to: '/docs/software/rust/'},
          ],
        },
        {
          title: '硬件开发',
          items: [
            {label: 'ESP 系列', to: '/docs/hardware/esp/'},
            {label: 'STM 系列', to: '/docs/hardware/stm/'},
            {label: 'Linux 系列', to: '/docs/hardware/linux/'},
          ],
        },
        {
          title: '快速上手',
          items: [
            {label: '开始前避坑', to: '/docs/quickstart/board'},
            {label: '装驱动认出板子', to: '/docs/quickstart/driver-setup'},
            {label: '装米思齐跑通第一个', to: '/docs/quickstart/mixly-setup'},
            {label: '串口与调试', to: '/docs/quickstart/debug'},
          ],
        },
        {
          title: '其他专栏',
          items: [
            {label: '其他芯片', to: '/docs/chips/'},
            {label: 'AI 辅助开发（R01+R02+R03+R04+R05+R06+R07+R08 动态模块）', to: '/docs/ai-coding/'},
            {label: '完整教程', to: '/docs/course/'},
            {label: '快速上手', to: '/docs/quickstart/'},
          ],
        },
        {
          title: '资源',
          items: [
            {label: '参考示例库', to: '/docs/reference/examples'},
            {label: '错误码速查', to: '/docs/reference/error-codes'},
            {label: '引脚映射', to: '/docs/reference/pinout'},
            {label: 'R02 GPIO/中断/定时器速查', to: r02ReferenceRoute},
            {label: 'R03 通信总线 I2C/SPI/UART/CAN 速查', to: r03ReferenceRoute},
            {label: 'R04 模拟/电源/电机/电池速查', to: r04ReferenceRoute},
            {label: 'R05 无线/网络/协议速查', to: r05ReferenceRoute},
            {label: 'R06 RTOS/并发/调度速查', to: r06ReferenceRoute},
            {label: 'R07 存储/文件系统/OTA 速查', to: r07ReferenceRoute},
            {label: 'R08 显示/音频/摄像头/边缘 AI 速查', to: r08ReferenceRoute},
            ...(platformIndexDoc
              ? [{label: '多平台硬件速查表（R01+R02+R03+R04+R05+R06+R07+R08）', to: '/docs/cheatsheets/platforms/'}]
              : r01ReferenceEntry
                ? [{label: 'R01 速查表入口', to: '/docs/reference/'}]
                : []),
          ],
        },
        {
          title: '联系',
          items: [
            {label: '邮箱 chq201019@163.com', href: 'mailto:chq201019@163.com'},
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} study.chennet.dpdns.org · Built with Docusaurus.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
      additionalLanguages: ['bash', 'c', 'cpp', 'ini', 'makefile', 'cmake', 'python', 'json'],
    },
    tableOfContents: {
      minHeadingLevel: 2,
      maxHeadingLevel: 4,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;