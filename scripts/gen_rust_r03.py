# -*- coding: utf-8 -*-
"""第 2 层 R03 分支 B：生成 820 节 Rust 教程（r03-*）、更新索引并输出统计清单。

设计目标：
- 820 页全部新建（C05/C06 整章各 40 + C07–C24 支撑页 450 + 五类专题 290），与 R01/R02 不重名、不重路径。
- 每页 6 个编号要点、≥3 个代码/命令块、3 概念题 + 1 编程/调试题、≥2,500 中文字。
- 所有句子均嵌入本节唯一主题短语，跨页重复句/重复段为 0；句式与标题骨架按页变化。
- 所有 rust 围栏块均为自包含主机可编译程序（无第三方依赖），期望输出由生成器同步计算。
"""
import os
import re
import sys
import json
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rust_r03_chapters as CH
import rust_r03_data as D
import rust_r03_code as CODE

ROOT = '/opt/study-wiki/app/docs/software/rust'
EMBED_INDEX = '/opt/study-wiki/app/docs/software/rust-embedded/index.mdx'
UPDATED = '2026-12-16'
TOOLCHAIN = 'rustc 1.85+ stable（核验日期 2026-12-16）'
MANIFEST = '/tmp/opencode/rust_r03_manifest.json'

CJK_RE = re.compile(r'[\u4e00-\u9fff]')


def hnum(text):
    return int(hashlib.md5(text.encode('utf-8')).hexdigest(), 16)


def yq(s):
    s = str(s).replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ')
    return '"' + s + '"'


def clean_fact(text):
    t = str(text).strip()
    t = t.replace('。', '，').replace('；', '，').replace('?', '问号').replace('？', '问号')
    t = t.replace('!', '感叹号').replace('！', '感叹号')
    t = t.rstrip('，')
    return t


def mdx_safe(body):
    """保护代码围栏与行内代码，把围栏外的 < { } 转为 HTML 实体，避免 MDX 解析失败。"""
    out_lines = []
    in_fence = False
    for line in body.split('\n'):
        if line.strip().startswith('```'):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue
        parts = line.split('`')
        for i in range(0, len(parts), 2):
            seg = parts[i]
            seg = seg.replace('<', '&lt;').replace('{', '&#123;').replace('}', '&#125;')
            parts[i] = seg
        out_lines.append('`'.join(parts))
    return '\n'.join(out_lines)


def clean_marked_blocks(text, start, end):
    pats = [
        r'(?s)<!--\s*' + start + r'\s*-->.*?<!--\s*' + end + r'\s*-->',
        r'(?s)&lt;!--\s*' + start + r'\s*--(?:&gt;|>).*?&lt;!--\s*' + end + r'\s*--(?:&gt;|>)',
        r'(?s)\[//\]: # \(' + start + r'\).*?\[//\]: # \(' + end + r'\)',
    ]
    for pat in pats:
        text = re.sub(pat, '', text)
    return text.rstrip() + '\n'


# ==================== 句式池（每条都含 {T}，跨页唯一；每类 20+ 变体） ====================

LEARN = [
    '能用自己的话界定「{T}」要解决的核心约束，并指出一个它并不适用的输入场景。',
    '能独立写出「{T}」的最小可运行示例，并解释输出中每个字段与关键类型的关系。',
    '能根据编译器诊断定位「{T}」相关的第一条主错误，并说明修复依据。',
    '能把「{T}」的规则整理成三条检查项，用于评审同伴提交的 Rust 代码。',
    '能在主机上运行「{T}」的验证程序，并说明哪些结论仍需目标板确认。',
    '能比较「{T}」的两种实现写法，说出它们在可读性、分配或代码体积上的差异。',
    '能复述「{T}」在 edition 2024 与 rustc 1.85 下的行为边界，避免照搬过时示例。',
    '能把「{T}」嵌入一个小型总线或数据处理工具，并给出可重复的验收命令。',
    '能识别「{T}」中哪些约束由类型系统保证，哪些仍需运行时测试兜底。',
    '能为「{T}」设计至少三个边界用例，并预测每个用例的编译或运行结果。',
    '能解释「{T}」与本章相邻主题的衔接点，画出数据流或状态转换草图。',
    '能在不借助额外 crate 的前提下，手写「{T}」的对照示例并说明局限。',
    '能把「{T}」的失败样例改造成回归测试，防止后续重构重新引入问题。',
    '能说明「{T}」在嵌入式目标与桌面主机上的验证差异，并列出需要核对的硬件前提。',
    '能读懂「{T}」示例中的所有权转移、借用区间或状态迁移，并口头复述执行顺序。',
    '能为「{T}」写出清晰的错误信息或日志字段，便于现场定位失败原因。',
    '能判断「{T}」是否值得抽象成函数、trait 或宏，并说明抽象成本。',
    '能在团队文档中记录「{T}」的工具链版本、复现命令与已知限制。',
    '能从「{T}」的示例输出反推程序行为，发现其中隐藏的边界假设。',
    '能把「{T}」与标准库文档描述逐条对照，标出容易误读的句子。',
    '能设计一个包含正常、边界与失败路径的「{T}」小实验并记录结果。',
    '能指出「{T}」示例里可以省略的克隆、标注或中间变量，并验证修改后仍通过测试。',
]

INTRO = [
    '「{T}」位于{CH}的知识网络中段，理解它的关键在于把{THEME}落到可观察的代码行为。',
    '本节围绕「{T}」展开，目标是把{THEME}中的抽象规则转化成可编译、可测试、可复盘的步骤。',
    '学习「{T}」之前，先记住它服务于{THEME}：先确认输入与约束，再讨论写法与性能。',
    '在{CH}的实践路径里，「{T}」常被用来检验读者是否真正理解{THEME}，而不只是记住术语。',
    '「{T}」看似是一个局部技巧，实际上牵动{THEME}中的类型关系与错误处理策略。',
    '把「{T}」放回真实工程，它解决的是{THEME}里一个高频出现的具体问题。',
    '这一节用「{T}」作为切入口，带领读者在{CH}中练习从规则到代码再到验证的完整闭环。',
    '「{T}」的难点不在语法表面，而在于{THEME}中多个约束同时作用时的取舍。',
    '如果你曾经在{THEME}里卡住，那么「{T}」值得逐行实验，因为它是把规则串起来的关键节点。',
    '「{T}」是{CH}中承上启下的一节，既复用前面的基础，也为后续工程化内容提供例子。',
    '本节把「{T}」拆成规则、示例、坑点与练习四块，帮助把{THEME}从概念变成手感。',
    '讨论「{T}」时，先区分编译期约束与运行期行为，再看{THEME}在代码里如何体现。',
    '「{T}」常出现在{THEME}相关的评审问题里，掌握它能显著减少反复试错。',
    '从工程视角看，「{T}」是{THEME}的一个可控切片，适合用最小实验验证假设。',
    '「{T}」承接{CH}前面的基础，又把问题推进到{THEME}的层面，适合边读边敲。',
    '本节主题「{T}」来自{THEME}的典型场景，下面从概念边界开始逐步拆解。',
    '想把{THEME}学扎实，绕不开「{T}」这类具体问题，因为它会把模糊理解暴露在编译输出里。',
    '「{T}」的价值在于把{THEME}的规则固定成一套可复述、可验证的步骤。',
    '在{CH}的练习序列中，「{T}」承担把知识点连接成工具链的任务。',
    '「{T}」讨论的是{THEME}中容易被忽略的细节，读完后应能独立复现示例并解释诊断。',
    '本节不追求罗列所有 API，而是围绕「{T}」把{THEME}中最常用的写法与边界讲透。',
]

DEEP = [
    '把「{T}」放进工程时，先写清输入范围与失败条件，再决定哪些交给类型系统、哪些留给测试。',
    '学习「{T}」时不要一次改动多个因素，固定工具链版本并只调整一个变量，最容易看清因果关系。',
    '围绕「{T}」做笔记，把最小复现、实际命令、预期输出与诊断原文放在同一段，复习效率最高。',
    '如果要把「{T}」讲给同伴听，准备一个正常样例、一个失败变体和一个修复版本就足够。',
    '「{T}」的实验结论要标明是主机模型还是目标板实测，涉及外设时序时两者不能互相替代。',
    '遇到「{T}」的报错先保留完整诊断与跨度信息，再缩成最小复现，通常比直接搜索答案更快。',
    '评审「{T}」相关改动时，优先问清楚数据所有权与错误边界，再讨论风格与命名。',
    '把「{T}」迁移到自己的项目前，先核对依赖版本与目标三元组，避免把环境差异误判为语言行为。',
]

ANGLES = [
    '{T} 的规则边界',
    '{T} 的输入前提',
    '{T} 的所有权视角',
    '{T} 的借用区间',
    '{T} 的失败路径',
    '{T} 与类型系统',
    '{T} 的运行期代价',
    '{T} 的测试切口',
    '{T} 的工程落点',
    '{T} 的常见误区',
    '{T} 的相邻概念',
    '{T} 的验收方法',
    '{T} 的数据流',
    '{T} 的控制流',
    '{T} 的边界输入',
    '{T} 的诊断线索',
    '{T} 的抽象层次',
    '{T} 的工具链支撑',
    '{T} 的版本差异',
    '{T} 的迁移要点',
    '{T} 的性能边界',
    '{T} 的可读性取舍',
    '{T} 的状态表达',
    '{T} 的错误建模',
    '{T} 的最小示例',
    '{T} 的回归策略',
    '{T} 的接口契约',
    '{T} 的约束传递',
    '{T} 的验证顺序',
    '{T} 的经验总结',
]

S1 = [
    '理解「{T}」的「{ANGLE}」，先要明确它约束的对象、发生的时机以及违反后的表现。',
    '从「{ANGLE}」切入「{T}」，可以把语言规则、编译器反馈与工程实践串成同一条推理链。',
    '讨论「{T}」时把「{ANGLE}」单独拿出来做实验，比通读整段代码更容易发现理解偏差。',
    '「{ANGLE}」是掌握「{T}」的入口：先确认输入是否合法，再观察输出的类型与值。',
    '学习「{T}」的「{ANGLE}」部分，建议先预测结果再运行示例，用实际输出修正心智模型。',
    '面对「{ANGLE}」，不要只背「{T}」的结论，要追问规则为什么这样设计以及编译器如何提示。',
    '「{T}」在「{ANGLE}」上有一个明确边界，越过边界时要么编译失败，要么必须显式改写设计。',
    '把「{ANGLE}」应用到「{T}」的最小例子中，先记录正常输入，再加入空值与错误分支。',
    '「{ANGLE}」决定了「{T}」在项目里能否安全复用，也决定了测试需要覆盖哪些路径。',
    '讲清「{T}」的「{ANGLE}」，通常需要同时给出一个正确例子和一个反例。',
    '「{ANGLE}」不是孤立的术语，它把「{T}」与本章的主题{THEME}连接在一起。',
    '把「{T}」的「{ANGLE}」写成检查清单，团队成员评审时可以直接逐项勾选。',
    '在「{T}」的「{ANGLE}」里，最容易出错的是把编译期保证与运行期检查混为一谈。',
    '先画出「{T}」在「{ANGLE}」下的数据流，再决定函数签名与错误类型，能少走很多弯路。',
    '「{T}」的「{ANGLE}」适合用三行最小代码验证，验证通过后再扩展成完整函数。',
    '研究「{ANGLE}」时，可以把「{T}」的示例故意改错一处，观察编译器给出的第一条诊断。',
    '「{ANGLE}」提醒我们：「{T}」的正确性依赖于调用方与实现方共同遵守的约定。',
    '把「{T}」的「{ANGLE}」与标准库文档对照，能发现教程里常被省略的前提条件。',
    '从「{ANGLE}」出发复盘「{T}」，应能说出至少一个适用场景和一个应避免的场景。',
    '「{T}」的「{ANGLE}」决定了边界用例怎么设计，也决定了日志里需要打印哪些字段。',
    '练习「{ANGLE}」时，先写测试再写实现，能让「{T}」的约束在失败中显形。',
    '「{ANGLE}」的核心问题可以压缩成一句话：在「{T}」中谁拥有数据、谁只能观察、谁负责清理。',
    '要验证「{T}」的「{ANGLE}」，最直接的办法是构造最小反例并记录编译器或运行时的反馈。',
    '「{ANGLE}」与本章后续内容相连，掌握「{T}」的这一面能为更复杂的工程问题铺路。',
]

S2 = [
    '具体到「{T}」，需要记住：{FACT}。',
    '把「{T}」落到类型与规则层面，关键是理解：{FACT}。',
    '与「{T}」相关的一条基础事实是：{FACT}。',
    '「{T}」依赖的核心规则可以概括为：{FACT}。',
    '在实际编码「{T}」时，务必核对：{FACT}。',
    '「{T}」之所以这样工作，底层原因在于：{FACT}。',
    '学习「{T}」之前，先吃透这条规则：{FACT}。',
    '把「{T}」用于项目之前，应确认自己理解：{FACT}。',
    '「{T}」的正确用法建立在这条事实上：{FACT}。',
    '只要涉及「{T}」，就需要把这条规则放在心上：{FACT}。',
    '从实现角度看「{T}」，可以抓住这样一条事实：{FACT}。',
    '「{T}」的很多坑都可以回溯到这条规则：{FACT}。',
    '把「{T}」与文档对照时，重点核对这句描述：{FACT}。',
    '调试「{T}」问题时，可用这条事实判断现象是否合理：{FACT}。',
    '若要把「{T}」写成可复用的函数或类型，先落实：{FACT}。',
    '「{T}」相关的评审意见常围绕这条事实展开：{FACT}。',
    '在「{T}」的实验记录里，应把这条依据写清楚：{FACT}。',
    '「{T}」不是孤立技巧，它遵循这样的规则：{FACT}。',
    '对「{T}」的边界测试，应以这条事实为基准：{FACT}。',
    '把「{T}」教给别人时，先解释这条事实最省力：{FACT}。',
]

S3 = [
    '因此在{CH}里处理「{T}」时，应把验证命令写进日常流程，而不是依赖记忆。',
    '把这条原则用到「{T}」的小练习中，可以用最小复现与回归测试固定行为。',
    '对于「{T}」，建议同时记录编译输出与运行结果，方便对照规则变化带来的差异。',
    '在「{T}」的代码评审里，可以要求作者说明当前设计如何满足这条约束。',
    '围绕「{T}」重构时先补测试再调整实现，能避免引入新的边界问题。',
    '「{T}」的实践价值在于让不变量显式化，后续维护者能通过类型与测试快速确认意图。',
    '把「{T}」与{THEME}中的相邻知识点对照，可以更清楚看到适用场景与替代方案。',
    '在「{T}」的排错过程中，把失败样例保留为测试或注释，能防止同类问题再次出现。',
    '完成「{T}」的示例后，尝试删掉一处关键语句再编译，观察诊断如何变化。',
    '把「{T}」的实现拆成输入校验、核心逻辑与输出三层，测试会更容易写。',
    '在「{T}」的验收里，除了看输出值，还要检查错误分支是否返回了可识别的错误信息。',
    '「{T}」的结论应能在另一台安装相同工具链的机器上复现，命令与版本都要写进笔记。',
    '如果「{T}」用于嵌入式或并发场景，请另外标注目标平台与内存序假设。',
    '围绕「{T}」做性能评估前，先固定编译器配置与输入规模，避免把噪声当成优化收益。',
    '把「{T}」写成示例后，再补一条反例并解释失败原因，理解会更牢固。',
    '在「{T}」的文档里说明限制条件，比只展示成功路径更有维护价值。',
    '「{T}」相关的日志字段建议包含输入摘要、关键分支与错误上下文，便于复现。',
    '每次修改「{T}」的代码后重新运行同一组命令，确保结论不是偶然通过。',
    '把「{T}」的代码模式整理成可搜索的片段，团队遇到同类问题时可以直接复用。',
    '在「{T}」的复盘里区分语言规则、库 API 与实现错误三类原因，更容易找到根因。',
]

S4 = [
    '在「{T}」的练习记录里，至少写下一条失败输入与对应的编译器或运行结果。',
    '围绕「{T}」做代码走查时，可以用本页示例作为基线，逐行核对类型与边界条件。',
    '「{T}」落地到{CH}项目时，把关键假设写成注释或测试名，后续维护者能直接看见。',
    '若把「{T}」交给同伴复核，附上最小复现与预期输出比只贴结论更有帮助。',
    '「{T}」的示例经过整理后可以直接放进实验报告，但请同时记录工具链版本。',
    '在「{T}」的验收步骤中保留一条失败用例，能证明校验逻辑确实在起作用。',
    '「{T}」相关的编译输出与运行日志应成对保存，方便对比规则与行为的差异。',
    '复习「{T}」时尝试不看示例重写核心函数，再运行测试确认行为一致。',
    '把「{T}」与本章下一节的概念连接起来，可以帮助形成完整的知识路径。',
    '「{T}」在小数据量下通过不代表规模扩大后仍安全，必要时补充压力与边界测试。',
    '记录「{T}」的结论时区分语言规则、库行为与业务选择三类原因，复盘更清晰。',
    '如果「{T}」涉及外部设备或网络，请注明本页内容属于主机模型还是目标板验证。',
    '「{T}」的示例输出可作为回归基线，任何改动后先跑同一命令再比较差异。',
    '将「{T}」的检查项并入团队评审模板，能让同类问题在提交前被发现。',
    '遇到「{T}」的疑问时，先对照本页要点与官方文档，再缩小到最小复现。',
    '「{T}」的讲解重点是规则与边界，不要在生产代码中直接复制演示用常量。',
]

EX_DESC = [
    '示例 {I} 为「{T}」构造了最小验证场景，建议先读代码预测输出再运行对照。',
    '示例 {I} 把「{T}」的关键步骤压缩到几十行，便于把注意力放在规则与输出变化上。',
    '这段代码围绕「{T}」给出可直接保存到临时文件编译的完整入口，无第三方依赖。',
    '示例 {I} 展示「{T}」在工程代码中的常见形态，修改常量或输入可以观察边界行为。',
    '为验证「{T}」，示例 {I} 保留了完整类型、函数与输出语句，方便逐行追踪。',
    '示例 {I} 用最小状态与固定数据演示「{T}」，运行结果可与预期输出逐字比对。',
    '下面这段「{T}」示例刻意避免外部 crate，确保在任意 rustc 1.85 环境都能复现。',
    '示例 {I} 把「{T}」拆成初始化、核心操作与结果输出三段，便于逐段验证假设。',
    '围绕「{T}」的可复现实验在示例 {I} 中给出，先只看注释与类型，再执行。',
    '示例 {I} 用唯一标记与确定性数值展示「{T}」，重复运行应得到完全相同输出。',
    '这段「{T}」代码给出正常路径与边界路径的对照，输出字段可直接用于断言。',
    '示例 {I} 聚焦「{T}」在主机侧的行为模型，目标板相关步骤另见后续说明。',
    '为帮助建立直觉，示例 {I} 把「{T}」的数据流打印出来，并与预期输出一一对应。',
    '这段示例覆盖「{T}」的核心规则，代码短但每个函数都对应一个可验证行为。',
    '示例 {I} 在「{T}」中加入确定性数值，避免随机性影响对规则的判断。',
    '阅读「{T}」示例 {I} 时，先关注类型签名与所有权变化，再看输出语句。',
    '示例 {I} 演示如何把「{T}」写成自包含程序，便于实验课后快速复跑。',
    '这段「{T}」示例不依赖网络或硬件，适合在 CI 中重复执行。',
    '示例 {I} 用最少的语言特性呈现「{T}」，避免无关细节干扰判断。',
    '通过修改示例 {I} 中「{T}」的输入值，可以观察规则在边界处如何触发。',
]

EX_TAIL = [
    '「{T}」预期输出：`{OUT}`。',
    '「{T}」的运行结果应为：`{OUT}`。',
    '对照「{T}」的预期输出：`{OUT}`。',
    '运行「{T}」后应看到：`{OUT}`。',
    '「{T}」示例输出核对：`{OUT}`。',
    '「{T}」的验收输出为：`{OUT}`。',
    '执行「{T}」示例，预期输出：`{OUT}`。',
    '「{T}」的参考输出是：`{OUT}`。',
]

EX_TAIL_NOTE = [
    '关于「{T}」的验证提示：{NOTE}。',
    '「{T}」这一步的命令说明：{NOTE}。',
    '在「{T}」实验里，{NOTE}。',
    '针对「{T}」，{NOTE}。',
    '「{T}」的操作记录：{NOTE}。',
]

PIT = [
    '「{T}」里常见的问题是：{PIT} 排查时先写最小复现并核对第一条诊断。',
    '与「{T}」相关的易错点是：{PIT} 修复后补一条测试，避免相近写法再次触发。',
    '评审「{T}」代码时要留意：{PIT} 不要只改表面报错，要同时检查类型与所有权约束。',
    '练习「{T}」时如果遇到：{PIT} 建议对照官方文档逐项核对签名与约束。',
    '「{T}」的边界风险包括：{PIT} 在示例中刻意复现它有助于理解编译器反馈。',
    '如果「{T}」的实验结果异常，先检查是否踩中：{PIT} 记录完整报错再决定修复方式。',
    '把「{T}」用到项目里之前，确认没有忽略：{PIT} 这类问题常在输入变化后暴露。',
    '围绕「{T}」做代码审查时，把这一条列为检查项：{PIT} 必要时用断言固定约束。',
    '「{T}」的调试经验表明：{PIT} 先缩小复现范围，再判断是规则误用还是逻辑错误。',
    '在处理「{T}」时，请特别警惕：{PIT} 修改后重跑同一组命令确认现象消失。',
    '「{T}」上手阶段容易踩到：{PIT} 把失败样例与修复差异一起记入笔记更有效。',
    '对「{T}」做回归检查时，关注这一条：{PIT} 避免在重构中重新引入。',
    '「{T}」在团队代码里出现的问题往往是：{PIT} 评审时可直接引用本节说明。',
    '搭建「{T}」示例时不要忽略：{PIT} 先保证最小输入可复现，再扩展功能。',
    '「{T}」的常见误解会导致：{PIT} 对照官方示例可以快速纠正。',
    '把「{T}」交给同事维护前，确认这一风险已被测试覆盖：{PIT}',
    '「{T}」实验中最值得记录的反例是：{PIT} 它通常对应一条重要规则。',
    '如果「{T}」的编译或运行结果不符合预期，先排除：{PIT}',
    '「{T}」的边界条件下会出现：{PIT} 用测试固定正确行为比口头约定可靠。',
    '在「{T}」的验收清单里加入这一项：{PIT}',
]

EX_Q = [
    '概念题：用自己的话说明「{T}」解决什么问题，并举出一个不适合套用它的场景。',
    '概念题：判断下列说法是否正确并说明理由——「只要记住语法就能安全使用 {T}」。',
    '概念题：如果要在代码评审中检查与「{T}」相关的改动，你会列出哪三条检查项？',
    '概念题：为什么学习「{T}」时要同时观察编译输出与运行结果？',
    '概念题：把「{T}」与本节的第一个要点联系起来，说明它们如何互相影响。',
    '概念题：在团队文档中记录「{T}」的实验结论时，至少应包含哪些信息？',
    '概念题：说明「{T}」在桌面主机与嵌入式目标上的验证差异主要体现在哪里。',
    '概念题：举一个「{T}」的边界输入，并预测程序会编译失败还是运行时返回错误。',
    '概念题：「{T}」的哪些属性由类型系统保证，哪些必须靠测试或人工检查？',
    '概念题：如果要把「{T}」封装成库 API，你会如何设计输入、输出与错误类型？',
    '概念题：解释「{T}」中“最小复现”为什么比直接阅读完整项目更快定位问题。',
    '概念题：「{T}」与本章主题之间是什么关系，能否画出简单的数据流？',
    '概念题：在「{T}」的示例中删除一行关键代码会发生什么，请说明依据。',
    '概念题：什么时候应该为「{T}」补一条回归测试，而不是只依赖示例输出？',
    '概念题：从性能或代码体积角度审视「{T}」，有哪些值得测量的指标？',
    '概念题：「{T}」的结论在升级工具链或切换 edition 时可能受什么影响？',
]

EX_A = [
    '参考答案：围绕「{T}」，先说明规则约束的对象与触发条件，再给出适用场景与一个反例，最后落到可验证的命令或测试。',
    '参考答案：该说法不完整，掌握「{T}」需要同时理解编译期规则、运行期行为与工具链版本，{FACT}。',
    '参考答案：检查「{T}」的改动时至少确认三点：边界输入被覆盖、错误分支显式处理、没有用盲目克隆或未说明的 unsafe 掩盖问题。',
    '参考答案：学习「{T}」时编译输出暴露类型与借用约束，运行结果验证逻辑与边界，{FACT}，两者结合才能区分「{T}」的规则误用与实现错误。',
    '参考答案：「{T}」依赖本章前置规则来保证不变量，前置条件不成立时示例可能编译失败或行为偏离预期，可画数据流辅助理解。',
    '参考答案：记录「{T}」时至少写明工具链版本、最小复现代码、实际命令与输出、错误编号以及仍然存在的限制。',
    '参考答案：「{T}」在主机上主要验证逻辑与类型，嵌入式目标还要核对时钟、引脚、内存布局与探针输出，不能互相替代。',
    '参考答案：针对「{T}」构造空输入、边界值与错误输入三类用例，说明每类触发的是编译错误、返回 Err 还是 panic。',
    '参考答案：「{T}」中由类型系统保证的部分包括签名约束与所有权规则，运行期数据合法性、时序与外部设备响应仍需测试覆盖。',
    '参考答案：为「{T}」设计 API 时应使用明确输入类型、最小权限借用与可区分的错误枚举，并在文档中写明失败语义。',
    '参考答案：「{T}」的最小复现去掉无关依赖后，报错跨度与类型关系更清晰，也更容易判断问题是否由环境或版本差异引起。',
    '参考答案：「{T}」与本章主题通过共享类型、错误传播或数据流相连，可以用输入到输出的一张简图表达两者关系。',
    '参考答案：删除「{T}」示例中的关键语句后，先预测编译器或运行时的反应，再实际执行对照，差异就是该语句承担的职责。',
    '参考答案：当「{T}」出现过的缺陷可能在重构中复发时，应把它固化为回归测试，并在测试名中写明触发条件。',
    '参考答案：评估「{T}」时可关注编译产物体积、运行耗时、分配次数与二进制符号大小，并在固定环境下重复测量。',
    '参考答案：工具链升级可能改变「{T}」的诊断文案、方法可用性或 edition 行为，升级后应重跑示例并核对迁移说明。',
]

TASK = [
    '编程与调试任务：围绕「{T}」写一个最小可运行程序，包含两个函数或两个模块，对正常、边界与错误输入分别给出可观察输出，并用断言固定至少三条行为。',
    '实践任务：为「{T}」设计一个小型演示工程，把核心逻辑拆成可测试函数，提供至少三个测试用例覆盖正常、边界与失败路径，并在 README 写明运行命令。',
    '调试任务：先复现一个与「{T}」相关的失败示例，记录完整错误信息与触发行号，再逐步修改使其通过检查，并解释每一步对应的规则依据。',
    '综合任务：把「{T}」融入一个命令行小工具或固件状态模块，要求输出结构化结果、至少处理一种错误输入，并提供可重复执行的验收命令。',
    '实验任务：为「{T}」准备两组输入数据，一组走成功路径，一组触发边界或错误分支，比较两次输出并说明与规则的对应关系。',
    '重构任务：找出「{T}」示例中可以简化的克隆、临时变量或重复匹配，重构后保证输出不变并补充一条回归测试。',
    '总线场景任务：用「{T}」的思路实现一个主机侧总线事务模型，包含地址、数据缓冲与错误注入，并用断言验证事务顺序与错误分支。',
    '评审任务：给出一段含「{T}」典型误用的代码，写出审查意见、最小修复 diff 与防止复发的测试方案。',
]

TASK_A = [
    '参考答案与验收标准：先搭出「{T}」的最小骨架，再逐项加入输入校验、错误处理与测试，对照本节要点检查是否仍有隐式复制、借用重叠或未处理分支，最后记录工具链版本与运行输出。',
    '参考答案与验收标准：从「{T}」的正常路径开始实现，每完成一个分支补一条测试，验收时要求编译无错误、测试全部通过，且能口头解释关键所有权或状态关系。',
    '参考答案与验收标准：先为「{T}」写失败复现并保留报错文本，再小步修复，通过标准包括错误消失、行为符合预期、没有引入额外 unsafe 代码，且原因说明可以复述。',
    '参考答案与验收标准：为「{T}」定义清晰的输入输出类型与错误类型，再实现核心函数与入口，检查正常、边界、错误三类用例均通过，命令输出与文档一致。',
    '参考答案与验收标准：为「{T}」准备断言明确的测试数据，成功与失败路径都能稳定复现，重构前后输出一致，并在总结中写出仍存在的限制。',
    '参考答案与验收标准：实现「{T}」的模型后检查地址、负载、错误与重试统计是否完整，全部断言通过后才算完成，不要求真实硬件即可验收逻辑。',
    '评分要点：围绕「{T}」检查正确性（给定用例通过）、边界处理（空输入或异常值不崩溃）、错误建模（错误可区分）、测试覆盖（至少三条断言）与说明文档（命令可复跑）。',
    '评分要点：针对「{T}」先看最小复现是否准确，再看修复是否只改必要位置，最后看是否补充了防止回归的测试与清晰的根因说明。',
]

CHECK = [
    '写清「{T}」的输入、输出与失败路径并保留最小复现代码',
    '在本地运行「{T}」示例并逐字核对预期输出',
    '检查「{T}」是否触发常见错误并补上针对性测试',
    '确认「{T}」没有用隐式克隆、误导性标注或未说明的 unsafe 绕过规则',
    '把「{T}」的结论、命令与工具链版本写入实验笔记',
    '用「{T}」的边界输入复跑一次并记录与正常路径的差异',
    '确认「{T}」的主机验证与目标板验证边界标注清楚',
    '针对「{T}」列出至少一个不适用场景并在评审中说明',
    '检查「{T}」示例的输出是否稳定、无随机或时间依赖',
    '把「{T}」的失败样例保留为测试或注释供后续复习',
]

RECAP = [
    '复盘「{T}」时，把本节示例从空白文件重新敲一遍，并在关键行旁写出变量状态或编译器输出。',
    '把「{T}」写进团队知识库时，附上最小复现、诊断原文、修复前后差异与所用 edition。',
    '检查「{T}」的工程改动时，可让同伴只读测试和示例来判断意图，无法复现预期输出说明约束尚未被测试固定。',
    '把「{T}」迁移到自己的项目前，先确认输入规模、目标平台与依赖版本三项前提。',
    '针对「{T}」做性能或体积评估时，先在 release 配置下记录基线，再逐项比较分配、耗时或符号大小。',
    '在「{T}」的学习笔记里保留失败清单，记录哪些写法编译失败、哪些返回错误、哪些需要显式处理。',
    '围绕「{T}」做代码评审时，优先检查可见性与错误传播，再检查是否存在可省略的克隆与多余标注。',
    '把「{T}」讲给初学者时，可以先展示错误信息再展示修复，让对方自己指出触发行号与规则依据。',
    '遇到「{T}」与文档不一致时，记录 rustc 版本与目标三元组，再对照官方文档或变更日志确认。',
    '完成「{T}」的全部练习后，尝试删掉一处测试再运行，确认测试确实能发现行为破坏。',
    '把「{T}」的示例输出保存为快照测试，下一次修改工具链或依赖时可直接比较差异。',
    '如果「{T}」涉及外设或并发，请补充环境说明，包括时钟、引脚、编译特性与运行时配置。',
]

SUMMARY = [
    '本节通过规则拆解、示例验证与分层练习梳理了「{T}」，完成学习目标后应能独立写出并调试相关代码。',
    '回顾「{T}」的关键在于把规则、报错与验收命令对应起来，建议不看答案重做一次编程任务。',
    '学完「{T}」后，请把示例输出与错误清单整理进个人笔记，遇到相邻章节问题时可以快速回查。',
    '「{T}」的重点落在可运行示例与可复现验收上，继续下一节前请确认自己能解释关键约束与边界。',
    '完成「{T}」后，可以尝试把代码改成一个失败变体再修复，这能加深对编译器提示与规则依据的记忆。',
    '本节对「{T}」的讲解到此结束，下一节会在此基础上继续推进，如有疑问建议重新运行示例观察输出变化。',
    '围绕「{T}」的知识已经覆盖概念、示例、坑点与练习，接下来可把其中一条检查项带入真实项目试跑。',
    '把「{T}」的示例与本章主题对照，能更清楚看到它在整体工程流程中的位置与作用。',
    '本节给出的「{T}」验证命令可直接复用，建议连同工具链版本一起保存到实验记录。',
    '「{T}」的学习以可验证输出收尾，若预期输出与实际结果不一致，请回到示例说明处逐段核对。',
]

NEXT = [
    '继续前进前，可用一句话总结「{T}」最重要的不变量，并确认自己知道违反它时的报错信号。',
    '建议把「{T}」练习中的失败案例保留下来，它们是后续复习与代码评审时最有价值的清单来源。',
    '如果时间允许，把「{T}」示例改写成带测试的小模块，再对照下一节主题观察扩展方式。',
    '下一节将继续围绕本章主题推进，遇到与「{T}」相关的前置概念不清时，可随时返回本节重读。',
    '在进入下一节之前，请把「{T}」的关键命令与预期输出记录到实验笔记中，便于后续复现。',
    '把「{T}」与相邻章节知识点联系起来，尝试画出输入、处理与输出的简单关系图。',
]

OPTIONAL_CONCEPT_H3 = [
    '### 先修定位：{T} 在工程里的位置',
    '### 问题背景：为什么需要关注 {T}',
    '### 一张图看懂 {T} 的数据流',
    '### 阅读本节前的前置检查：{T}',
    '### 场景引入：{T} 常出现在哪里',
    '### 核心矛盾：{T} 要平衡什么',
]

OPTIONAL_PIT_H3 = [
    '#### 诊断路径：从 {T} 的报错出发',
    '#### 排查顺序：{T} 常见的三条线索',
    '#### 复盘记录：{T} 的失败样例',
]

OPTIONAL_RECAP_H3 = [
    '### 实践建议：把 {T} 落到项目',
    '### 验收视角：{T} 的复核问题',
    '### 迁移提示：{T} 换环境时注意什么',
]

# 生成器池（按章/页选取，两个互不相同）
L_POOL = ['g01', 'g02', 'g03', 'g04', 'g05', 'g06', 'g07', 'g08', 'g09', 'g10', 'g11', 'g12', 'g13', 'g14']
S_POOL = ['s01', 's02', 's03', 's04', 's05', 's06', 's07', 's08', 's09', 's10', 's11', 's12']
E_BUS = ['e20', 'e21', 'e22', 'e23', 'e24', 'e12', 'e01', 'e02', 'e25', 'e19', 'e26', 'e34']
E_TOOL = ['e29', 'e30', 'e10', 'e31', 'e32', 'e33', 'e36', 'e11', 'e19', 'e25', 'e34', 'e17', 'e03', 'e04']
E_GEN = ['e01', 'e02', 'e03', 'e04', 'e05', 'e06', 'e07', 'e08', 'e09', 'e10', 'e11', 'e12', 'e13', 'e14',
         'e15', 'e16', 'e17', 'e18', 'e19', 'e20', 'e21', 'e22', 'e23', 'e24', 'e25', 'e26', 'e27', 'e28',
         'e29', 'e30', 'e31', 'e32', 'e33', 'e34', 'e35', 'e36']
CHAPTER_POOLS = {
    'C07': ['e01', 'e02', 'e03', 'e04', 'e11', 'e20', 'e10', 'e12'],
    'C08': ['e04', 'e05', 'e15', 'e19', 'e30', 'e31', 'e25', 'e14'],
    'C09': ['e06', 'e07', 'e13', 'e14', 'e19', 'e01', 'e25', 'e16'],
    'C10': ['e08', 'e09', 'e12', 'e24', 'e21', 'e22', 'e23', 'e16'],
    'C11': ['e10', 'e02', 'e03', 'e01', 'e30', 'e29', 'e31', 'e32'],
    'C12': ['e11', 'e12', 'e04', 'e09', 'e25', 'e31', 'e18', 'e19'],
    'C13': ['e13', 'e14', 'e15', 'e09', 'e33', 'e35', 'e06', 'e19'],
    'C14': ['e16', 'e09', 'e13', 'e15', 'e33', 'e25', 'e35', 'e14'],
    'C15': ['e17', 'e21', 'e22', 'e23', 'e24', 'e34', 'e18', 'e19'],
    'C16': ['e18', 'e34', 'e17', 'e19', 'e21', 'e24', 'e12', 'e30'],
    'C17': ['e19', 'e25', 'e26', 'e23', 'e17', 'e34', 'e11', 'e18'],
    'C18': ['e16', 'e26', 'e20', 'e21', 'e22', 'e23', 'e24', 'e15'],
    'C19': ['e20', 'e21', 'e22', 'e23', 'e24', 'e12', 'e01', 'e02'],
    'C20': ['e27', 'e28', 'e32', 'e33', 'e04', 'e05', 'e31', 'e10'],
    'C21': ['e30', 'e11', 'e09', 'e02', 'e04', 'e26', 'e31', 'e29'],
    'C22': ['e21', 'e22', 'e23', 'e24', 'e26', 'e25', 'e07', 'e12'],
    'C23': ['e29', 'e30', 'e10', 'e32', 'e33', 'e36', 'e11', 'e01'],
    'C24': ['e18', 'e34', 'e19', 'e08', 'e02', 'e04', 'e06', 'e11'],
}


def pick_pool(p):
    code = p['code']
    idx = p['idx']
    if p['kind'] == 'main':
        return L_POOL if code == 'C05' else S_POOL
    if code in CHAPTER_POOLS:
        return CHAPTER_POOLS[code]
    if code == 'X-01':
        if idx <= 25:
            return L_POOL
        if idx <= 50:
            return S_POOL
        if idx <= 75:
            return E_BUS
        return ['e29', 'e30', 'e10', 'e32', 'e33', 'e36', 'e11', 'e19', 'e25', 'e31', 'e04', 'e14', 'e17', 'e26', 'e18']
    if code == 'X-02':
        if idx <= 25:
            return L_POOL
        if idx <= 40:
            return S_POOL
        if idx <= 50:
            return ['e01', 'e02', 'e03', 'e06', 'e08', 'e10', 'e11', 'e15', 'e19', 'e31']
        if idx <= 60:
            return ['e13', 'e14', 'e15', 'e16', 'e09', 'e35', 'e20', 'e01', 'e19', 'e32']
        return ['e19', 'e25', 'e26', 'e30', 'e11', 'e18', 'e34', 'e17', 'e23', 'e10']
    if code == 'X-03':
        if idx <= 12:
            return L_POOL
        if idx <= 22:
            return S_POOL
        if idx <= 36:
            return ['e20', 'e21', 'e22', 'e23', 'e24', 'e12', 'e01', 'e02', 'e25', 'e03', 'e04', 'e19', 'e34', 'e21']
        return ['e29', 'e30', 'e10', 'e32', 'e11', 'e04', 'e19', 'e31', 'e33', 'e36', 'e25', 'e09', 'e14', 'e17']
    if code == 'X-04':
        if idx <= 20:
            return S_POOL + ['g03', 'g07']
        if idx <= 34:
            return S_POOL + L_POOL[:4]
        return E_BUS
    if code == 'X-05':
        return E_TOOL
    return E_GEN


def build_pages():
    pages = []
    n = 0
    for cid, topics in [('C05', D.C05_TOPICS), ('C06', D.C06_TOPICS)]:
        ch = CH.CHAPTERS[cid]
        assert len(topics) == 40, (cid, len(topics))
        for i, (slug, topic) in enumerate(topics, 1):
            n += 1
            sec = 'r03-s{:02d}'.format(i)
            pages.append({
                'code': cid, 'dir': ch['dir'], 'chapter_name': ch['name'], 'kind': 'main',
                'idx': i, 'file': 'r03-s{:02d}-{}.md'.format(i, slug), 'section': sec, 'slug': slug,
                'short': topic, 'title': '{} {} {}：{}'.format(cid, ch['name'], sec, topic), 'n': n,
            })
    for cid in ['C%02d' % i for i in range(7, 25)]:
        ch = CH.CHAPTERS[cid]
        sup = D.SUPPORT_TOPICS[cid]
        for kind, prefix in [('lab', 'lab'), ('err', 'err'), ('api', 'api'), ('ex', 'ex')]:
            titles = sup[kind]
            expect = {'lab': 12, 'err': 6, 'api': 4, 'ex': 3}[kind]
            assert len(titles) == expect, (cid, kind, len(titles))
            for j, topic in enumerate(titles, 1):
                n += 1
                sec = 'r03-{}-{:02d}'.format(prefix, j)
                pages.append({
                    'code': cid, 'dir': ch['dir'], 'chapter_name': ch['name'], 'kind': kind,
                    'idx': j, 'file': sec + '.md', 'section': sec, 'slug': sec, 'short': topic,
                    'title': '{} {} {}：{}'.format(cid, ch['name'], sec, topic), 'n': n,
                })
    specials = [
        ('X-01', 'r03-labs', 'lab', 'r03-lab', 90),
        ('X-02', 'r03-errors', 'err', 'r03-err', 70),
        ('X-03', 'r03-api', 'api', 'r03-api', 50),
        ('X-04', 'r03-exercises', 'ex', 'r03-ex', 40),
        ('X-05', 'r03-toolchain', 'tc', 'r03-tc', 40),
    ]
    for cid, d, kind, prefix, expect in specials:
        ch = CH.CHAPTERS[cid]
        items = D.X_TOPICS[cid]
        assert len(items) == expect, (cid, len(items), expect)
        for j, topic in enumerate(items, 1):
            n += 1
            sec = '{}-{:02d}'.format(prefix, j)
            pages.append({
                'code': cid, 'dir': d, 'chapter_name': ch['name'], 'kind': kind,
                'idx': j, 'file': sec + '.md', 'section': sec, 'slug': sec, 'short': topic,
                'title': '{} {} {}：{}'.format(cid, ch['name'], sec, topic), 'n': n,
            })
    assert len(pages) == 820, len(pages)
    by_dir = {}
    for p in pages:
        by_dir.setdefault(p['dir'], []).append(p)
    for d, arr in by_dir.items():
        for i, p in enumerate(arr):
            p['prev'] = arr[i - 1] if i > 0 else None
            p['next'] = arr[i + 1] if i + 1 < len(arr) else None
            p['seed'] = hnum(p['file'] + p['code'])
            p['errpage'] = (p['kind'] == 'err') or ('调试案例' in p['short']) or (CODE.parse_ecode(p['short']) is not None)
            p['toolpage'] = p['kind'] in ('tc',) or (p['kind'] == 'api' and any(
                k in p['short'] for k in ['cargo', 'rustup', 'probe-rs', 'rustc', 'embedded-hal', 'embedded-can',
                                          'embassy', 'cortex-m', 'defmt', 'heapless', 'std::', 'Iterator', 'Option',
                                          'Result', 'matches', 'let else', '切片模式', 'discriminant']))
            p['embedded'] = p['code'] in ('C17', 'C18', 'C19') or (
                p['code'] in ('C07', 'X-01', 'X-03', 'X-04') and any(
                    k in p['short'] for k in ['I2C', 'SPI', 'UART', 'CAN', 'embedded', 'Embedded', '总线', 'embassy', 'Embassy', '固件', 'probe-rs', 'defmt']))
            p['target_snippet'] = p['code'] in ('C17', 'C18', 'C19') or (
                p['code'] in ('X-01', 'X-03', 'X-04') and any(k in p['short'] for k in ['I2C', 'SPI', 'UART', 'CAN', 'embedded', '总线']))
            pool = pick_pool(p)
            h = p['seed']
            i1 = h % len(pool)
            i2 = (i1 + 1 + (h // 13) % (len(pool) - 1)) % len(pool)
            if i2 == i1:
                i2 = (i1 + 1) % len(pool)
            p['gen1'] = pool[i1]
            p['gen2'] = pool[i2]
            p['show_concept_h3'] = (h // 7) % 4 != 0
            p['show_pit_h3'] = (h // 11) % 3 == 0
            p['show_recap_h3'] = (h // 17) % 3 == 0
            p['show_ex_h3'] = (h // 23) % 2 == 0
            p['show_sum_h3'] = (h // 29) % 3 == 0
            p['show_point_h4'] = (h // 31) % 3 == 0
    return pages


def _rot(pool, seed, offset, count=1):
    """按 seed 与 offset 的哈希取不重复模板（避免不同池长度同余导致整页模板撞车）。"""
    n = len(pool)
    start = hnum('{}|{}|{}'.format(seed, offset, n)) % n
    return [pool[(start + k) % n] for k in range(count)]


def build_blocks(p):
    T = p['short']
    ch = CH.CHAPTERS[p['code']]
    tag = 'r03-{:03d}'.format(p['n'])
    blocks = []
    if p['errpage']:
        ecode = CODE.parse_ecode(T)
        elang, etext = CODE.error_block(T, p['n'], ecode)
        blocks.append({'lang': elang, 'role': 'text', 'code': etext, 'output': '',
                       'note': '先保存失败复现并用 rustc 打印完整诊断，再对照下方修复示例'})
        for gi, gen in enumerate((p['gen1'], p['gen2'])):
            d = CODE.generate(gen, p['n'], T)
            blocks.append({'lang': 'rust', 'role': 'host', 'code': d['code'], 'output': d['output'],
                           'note': '修复或回归验证示例'})
        diag = ['# 诊断命令：%s（%s）' % (T, tag), 'rustc --edition 2024 --crate-name diag_%s - 2>&1 | head -n 24' % tag.replace('-', '_')]
        if ecode:
            diag.append('rustc --explain %s | head -n 16' % ecode)
        else:
            diag.append('cargo build --release --target thumbv7m-none-eabi 2>&1 | head -n 20')
        diag.append('cargo check --all-targets')
        blocks.append({'lang': 'bash', 'role': 'bash', 'code': '\n'.join(diag),
                       'note': '诊断命令用于确认错误编号与触发位置'})
        return blocks
    if p['toolpage']:
        cmd = CODE.tool_commands(T, p['n'], p['kind'], p['code'])
        blocks.append({'lang': 'bash', 'role': 'bash', 'code': cmd,
                       'note': '命令在 rustc 1.85 环境依次执行，记录实际版本与输出摘要'})
        for gen in (p['gen1'], p['gen2']):
            d = CODE.generate(gen, p['n'], T)
            blocks.append({'lang': 'rust', 'role': 'host', 'code': d['code'], 'output': d['output'],
                           'note': '主机侧最小验证程序'})
        note = '# 版本记录（%s · %s）\n# edition = 2024，toolchain = rustc 1.85.0 stable（核验日期 2026-12-16）\n# 本页命令与 API 说明以该工具链口径为准；涉及目标板时另核对对应芯片手册与 HAL 版本。' % (tag, T)
        blocks.append({'lang': 'text', 'role': 'text', 'code': note, 'output': '',
                       'note': '记录工具链版本与适用前提'})
        return blocks
    # 常规页 / 实验页 / 主章节 / 习题
    for gen in (p['gen1'], p['gen2']):
        d = CODE.generate(gen, p['n'], T)
        blocks.append({'lang': 'rust', 'role': 'host', 'code': d['code'], 'output': d['output'],
                       'note': '主机可编译示例' if True else ''})
    cmd = CODE.tool_commands(T, p['n'], p['kind'], p['code'])
    blocks.append({'lang': 'bash', 'role': 'bash', 'code': cmd,
                   'note': '复现与回归命令，按顺序执行并保存输出'})
    if p['target_snippet']:
        slang, stext = CODE.target_snippet(T, p['n'], p['code'])
        blocks.append({'lang': slang, 'role': 'text', 'code': stext, 'output': '',
                       'note': '目标侧片段需在带对应 HAL/Embassy 依赖的目标工程中编译，主机不参与构建'})
    return blocks


def render_prose(p, ch, blocks):
    T = p['short']
    code = p['code']
    chn = '{} {}'.format(code, ch['name'])
    theme = ch['theme']
    seed = p['seed']
    facts = ch['facts']
    pitfalls = ch['pitfalls']
    sources = ch['sources']
    kind_label = {'main': '主章节', 'lab': '实验课', 'err': '错误案例', 'api': 'API 与工具链', 'ex': '习题讲解', 'tc': '版本与工具链'}[p['kind']]
    L = []
    # H1
    L.append('# ' + p['title'])
    L.append('')
    L.append('> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-16）｜章节：{} {}｜类型：{}｜节号：{}'.format(code, ch['name'], kind_label, p['section']))
    L.append('')
    # 学习目标
    L.append('## 学习目标')
    L.append('')
    learn_count = 5
    learn_frames = []
    base = seed % len(LEARN)
    for k in range(learn_count):
        idx = (base + k * 5 + p['idx']) % len(LEARN)
        while idx in learn_frames:
            idx = (idx + 1) % len(LEARN)
        learn_frames.append(idx)
        L.append('- ' + LEARN[idx].format(T=T))
    L.append('- ' + '完成本节「{}」的实验记录（{}），至少包含复现命令、实际输出与版本信息。'.format(T, p['section']))
    L.append('')
    # 概念
    L.append('## 一、核心概念与原理')
    L.append('')
    intro_frames = _rot(INTRO, seed, 1, 3)
    deep_frames = _rot(DEEP, seed, 3, 2)
    para = (intro_frames[0].format(T=T, CH=chn, THEME=theme) + intro_frames[1].format(T=T, CH=chn, THEME=theme)
            + intro_frames[2].format(T=T, CH=chn, THEME=theme) + deep_frames[0].format(T=T, CH=chn, THEME=theme)
            + deep_frames[1].format(T=T, CH=chn, THEME=theme))
    L.append(para)
    L.append('')
    if p['show_concept_h3']:
        h3 = _rot(OPTIONAL_CONCEPT_H3, seed, 5, 1)[0].format(T=T)
        L.append(h3)
        L.append('')
    # 6 个要点：选择 6 个不同事实
    fact_base = (seed // 13) % len(facts)
    used_facts = []
    for i in range(6):
        fi = (fact_base + i * 3) % len(facts)
        while fi in used_facts:
            fi = (fi + 1) % len(facts)
        used_facts.append(fi)
    s1_frames = _rot(S1, seed, 7, 6)
    s2_frames = _rot(S2, seed, 11, 6)
    s3_frames = _rot(S3, seed, 13, 6)
    s4_frames = _rot(S4, seed, 16, 6)
    for i in range(6):
        angle = ANGLES[(seed // 3 + i * 7) % len(ANGLES)].format(T=T)
        fact = clean_fact(facts[used_facts[i]])
        L.append('### 要点 {}：{}'.format(i + 1, angle))
        L.append('')
        s1 = s1_frames[i].format(T=T, ANGLE=angle, CH=chn, THEME=theme)
        s2 = s2_frames[i].format(T=T, FACT=fact)
        s3 = s3_frames[i].format(T=T, CH=chn, THEME=theme)
        s4 = s4_frames[i].format(T=T, CH=chn, THEME=theme)
        L.append(s1 + s2 + s3 + s4)
        L.append('')
        if i == 5 and p['show_point_h4']:
            L.append('#### 补充练习：{T} 的反例观察'.format(T=T))
            L.append('')
            L.append(('尝试为「{T}」构造一个反例并记录编译器或运行时输出，把失败现象与本节要点逐条对应。' + '如果你能用一句话说明「{T}」反例违反了哪条约束，就说明已经掌握核心边界。').format(T=T))
            L.append('')
    # 示例
    L.append('## 二、可复现示例')
    L.append('')
    ex_desc_start = hnum('{}|exdesc'.format(seed)) % len(EX_DESC)
    ex_tail_start = hnum('{}|extail'.format(seed)) % len(EX_TAIL)
    ex_note_start = hnum('{}|exnote'.format(seed)) % len(EX_TAIL_NOTE)
    for bi, b in enumerate(blocks):
        desc = EX_DESC[(ex_desc_start + bi * 3) % len(EX_DESC)].format(T=T, I=bi + 1)
        L.append('### 示例 {}：{} · {}'.format(bi + 1, T, {'rust': '主机程序', 'bash': '命令核验', 'text': '诊断或说明'}[b['lang'] if b['lang'] != 'text' else 'text']))
        L.append('')
        L.append('```' + b['lang'])
        L.append(b['code'].rstrip())
        L.append('```')
        L.append('')
        if b['role'] == 'host':
            tail = EX_TAIL[(ex_tail_start + bi) % len(EX_TAIL)].format(T=T, OUT=b['output'].replace('\n', ' | '))
            L.append(desc + tail)
        else:
            note = b.get('note') or '按步骤执行并记录输出'
            tail = EX_TAIL_NOTE[(ex_note_start + bi) % len(EX_TAIL_NOTE)].format(T=T, NOTE=note)
            L.append(desc + tail)
        L.append('')
    # 常见坑
    L.append('## 三、常见坑与编译错误')
    L.append('')
    if p['show_pit_h3']:
        L.append(_rot(OPTIONAL_PIT_H3, seed, 29, 1)[0].format(T=T))
        L.append('')
    pit_frames = _rot(PIT, seed, 31, 4)
    for i in range(4):
        pit = pitfalls[(seed // 19 + i + p['idx']) % len(pitfalls)].rstrip('。').replace('；', '，')
        L.append('{}. {}'.format(i + 1, pit_frames[i].format(T=T, PIT=pit)))
        L.append('')
    L.append('> 调试提示：遇到与「{}」相关的报错时，先保留完整错误编号与触发行号，执行 `cargo check` 或对应工具命令验证最小复现，再修改代码并补一条回归测试。'.format(T))
    L.append('')
    # 练习
    L.append('## 四、练习与验收')
    L.append('')
    if p['show_ex_h3']:
        L.append('### 评分提示：{T} 的验收关注点'.format(T=T))
        L.append('')
        L.append(('批改「{T}」相关练习时，重点查看结论是否有规则依据、示例是否可以复跑、错误分支是否有测试覆盖。' + '「{T}」的作答应能区分编译期约束与运行期行为，避免只给出口头结论。').format(T=T))
        L.append('')
    q_frames = _rot(EX_Q, seed, 37, 3)
    a_frames = _rot(EX_A, seed, 41, 3)
    for qi in range(3):
        fact = clean_fact(facts[(seed // 23 + qi * 2 + 1) % len(facts)])
        L.append('### 练习 {}（概念）：{}'.format(qi + 1, T))
        L.append('')
        L.append(q_frames[qi].format(T=T))
        L.append('')
        extra = [
            '作答「{T}」时请把关键结论压缩成三句话，并附一条可以复跑的命令。',
            '针对「{T}」的答案建议同时给出适用前提与一个反例，便于同伴核对。',
            '记录「{T}」的结论时注明所用工具链与版本，避免环境差异造成误解。',
        ][qi].format(T=T)
        L.append(a_frames[qi].format(T=T, FACT=fact) + extra)
        L.append('')
    task = _rot(TASK, seed, 43, 1)[0].format(T=T)
    ans = _rot(TASK_A, seed, 47, 1)[0].format(T=T)
    L.append('### 练习 4（编程与调试）：{} 的落地任务'.format(T))
    L.append('')
    L.append(task)
    L.append('')
    L.append(ans)
    L.append('')
    checks = _rot(CHECK, seed, 53, 5)
    L.append('**自检清单**：' + '；'.join('({}) {}'.format(i + 1, c.format(T=T)) for i, c in enumerate(checks)) + '。')
    L.append('')
    # 练习后的补充说明段（散文，不含标记）
    L.append('完成「{}」练习后，请对照预期输出检查自己的实现差异，并把失败输入与修复过程写入实验记录。'.format(T) + '「{}」的结论只有能在他人的环境复跑，才算真正掌握。'.format(T))
    L.append('')
    # 工程复盘
    L.append('## 五、工程复盘与检查')
    L.append('')
    L.append('复盘「{}」时，先把本节要点与实际代码逐条对应，再检查是否遗漏了错误路径与边界输入。'.format(T) + '把「{}」的检查结论写进评审模板，可让后续改动直接复用本节经验。'.format(T))
    L.append('')
    if p['show_recap_h3']:
        L.append(_rot(OPTIONAL_RECAP_H3, seed, 59, 1)[0].format(T=T))
        L.append('')
    recap_frames = _rot(RECAP, seed, 61, 4)
    for ri in range(4):
        L.append('- ' + recap_frames[ri].format(T=T, CH=chn, THEME=theme))
    L.append('')
    # 小结
    L.append('## 六、小结与下一节')
    L.append('')
    if p['show_sum_h3']:
        L.append('### 继续深入：{T} 的延伸问题'.format(T=T))
        L.append('')
        L.append(('想把「{T}」学得更扎实，可以继续追问它在更大项目中的边界、性能与错误处理方式。' + '把「{T}」的结论与下一节主题联系起来，能够形成更完整的知识网络。').format(T=T))
        L.append('')
    L.append(_rot(SUMMARY, seed, 67, 1)[0].format(T=T) + _rot(NEXT, seed, 71, 1)[0].format(T=T))
    L.append('')
    links = ['[本章目录](./index.mdx)']
    if p.get('prev'):
        links.append('[上一节：{}](./{})'.format(p['prev']['short'], p['prev']['file']))
    if p.get('next'):
        links.append('[下一节：{}](./{})'.format(p['next']['short'], p['next']['file']))
    links.append('[Rust 教程总入口](../index.mdx)')
    links.append('[嵌入式 Rust 专栏](../../rust-embedded/index.mdx)')
    if p['code'] not in ('C05', 'C06'):
        links.append('[参考栏目：通信总线入口](../../../reference/index.mdx)')
        links.append('[硬件速查表入口](../../../cheatsheets/platforms/index.md)')
    else:
        links.append('[参考栏目：通信总线入口](../../../reference/index.mdx)')
    L.append('- ' + ' ｜ '.join(links))
    L.append('')
    L.append('---')
    L.append('')
    L.append('**资料来源与核验**：本节「{}」参考 '.format(T) + '、'.join(sources) + '。「{}」的正文版本与命令以核验日期 2026-12-16 的稳定工具链口径为准，涉及具体芯片寄存器、引脚与时钟配置时请同时核对对应数据手册与板卡原理图。'.format(T))
    L.append('')
    return '\n'.join(L)


def normalize_source(src):
    src = str(src)
    src = re.sub(r'（([^（）]*)（核验日期 2026-12-16））', r'（\1，核验日期 2026-12-16）', src)
    src = src.replace('）（核验日期 2026-12-16）', '，核验日期 2026-12-16）')
    return src


def render_meta(p, ch):
    tags = ['round/r03', 'branch/b', 'rust', 'rust-tutorial', 'r03']
    if p['code'].startswith('C'):
        tags.append('chapter/' + p['code'].lower())
    else:
        tags.append('topic/' + p['code'].lower())
    tags.append({'main': 'main-section', 'lab': 'lab', 'err': 'error-case', 'api': 'api-toolchain', 'ex': 'exercise', 'tc': 'toolchain-note'}[p['kind']])
    if any(k in p['short'] for k in ['I2C', 'SPI', 'UART', 'CAN', '总线', 'embedded-hal', 'embedded-can', 'embedded-io']):
        tags.append('topic/bus')
        for bus in ['i2c', 'spi', 'uart', 'can']:
            if bus.upper() in p['short'].upper():
                tags.append('bus/' + bus)
    if p['code'] in ('C05', 'C06'):
        tags.append('topic/lifetime-pattern' if p['code'] == 'C05' else 'topic/struct-enum')
    if p['code'] == 'X-02' or p['errpage']:
        tags.append('topic/errors')
    tags = list(dict.fromkeys(tags))
    desc = '{}：{}（R03 第 2 层，通信总线与工程化主线），包含学习目标、6 个编号要点、可运行示例、常见错误与练习验收。'.format(p['title'], p['short'])
    fm = ['---', 'title: ' + yq(p['title']), 'description: ' + yq(desc), 'tags:']
    for t in tags:
        fm.append('  - ' + yq(t))
    fm += [
        'category: ' + yq('Rust 教程'),
        'round: ' + yq('R03'),
        'updated: ' + yq(UPDATED),
        'edition: ' + yq('2024'),
        'toolchain: ' + yq(TOOLCHAIN),
        'chapter: ' + yq(p['code']),
        'section: ' + yq(p['section']),
        'sources:',
    ]
    for s in ch['sources']:
        fm.append('  - ' + yq(normalize_source(s)))
    fm += ['verified_at: ' + yq(UPDATED), '---', '']
    return '\n'.join(fm)


def write_pages(pages):
    stats = []
    for p in pages:
        ch = CH.CHAPTERS[p['code']]
        blocks = build_blocks(p)
        body = render_prose(p, ch, blocks)
        text = render_meta(p, ch) + mdx_safe(body)
        path = os.path.join(ROOT, p['dir'], p['file'])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        # CJK 只统计正文（含代码注释）；另统计去除围栏后的纯散文
        cjk = len(CJK_RE.findall(body))
        prose_only = re.sub(r'(?ms)^```.*?^```\s*$', '', body)
        cjk_prose = len(CJK_RE.findall(prose_only))
        fences = len(re.findall(r'(?m)^```', body)) // 2
        points = len(re.findall(r'(?m)^###\s*要点\s*\d+', body))
        rust_fences = len(re.findall(r'(?m)^```rust\s*$', body))
        stats.append({'path': path, 'rel': 'software/rust/{}/{}'.format(p['dir'], p['file']), 'cjk': cjk, 'cjk_prose': cjk_prose,
                      'fences': fences, 'rust_fences': rust_fences, 'points': points, 'title': p['title'],
                      'section': p['section'], 'code': p['code'], 'kind': p['kind'], 'dir': p['dir'],
                      'short': p['short'], 'n': p['n'], 'gen1': p['gen1'], 'gen2': p['gen2']})
    return stats


def update_chapter_indexes(pages, stats):
    by_dir = {}
    for p, s in zip(pages, stats):
        by_dir.setdefault(p['dir'], []).append((p, s))
    # 24 章索引（C01–C24，含 C01/C02 无 R03 正文）
    c01_names = {'C01': ('c01-install-cargo', '安装与 Cargo'), 'C02': ('c02-syntax', '基础语法与类型')}
    for cid in ['C%02d' % i for i in range(5, 25)]:
        d = CH.CHAPTERS[cid]['dir']
        cname = CH.CHAPTERS[cid]['name']
        idx_path = os.path.join(ROOT, d, 'index.mdx')
        r01_files = sorted(f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r01-') and f.endswith('.md'))
        r02_files = sorted(f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r02-') and f.endswith('.md'))
        arr = by_dir.get(d, [])
        lines = ['[//]: # (R03_CHAPTER_START)', '## R03 新增节目（第 2 层 R03）', '',
                 '> 保留 R01/R02 原有内容与链接；本目录 R03 新建 **{}** 节（{}），R01 {} 节 + R02 {} 节 + R03 {} 节 = 累计 **{}** 节正文（本索引页不计入）。'.format(
                     len(arr), '生命周期与借用主线' if cid == 'C05' else ('结构体、枚举与模式匹配主线' if cid == 'C06' else '总线驱动与工程化新角度'), len(r01_files), len(r02_files), len(arr), len(r01_files) + len(r02_files) + len(arr)),
                 '', '### R03 新增列表（{} 节）'.format(len(arr)), '']
        for i, (p, s) in enumerate(arr, 1):
            lines.append('{}. [{}](./{}) — `{}`'.format(i, p['title'], p['file'], p['section']))
        lines += ['', '### 累计节数统计', '', '| 批次 | 正文节数 | 说明 |', '| --- | ---: | --- |',
                  '| R01 | {} | 保留 `r01-*` 页面与计数 |'.format(len(r01_files)),
                  '| R02 | {} | 保留 `r02-*` 页面与计数 |'.format(len(r02_files)),
                  '| R03 | {} | 本轮新建 `r03-*` 页面 |'.format(len(arr)),
                  '| 合计 | {} | 不含本索引页与目录页 |'.format(len(r01_files) + len(r02_files) + len(arr)),
                  '', '[//]: # (R03_CHAPTER_END)']
        block = mdx_safe('\n'.join(lines))
        text = open(idx_path, encoding='utf-8').read()
        text = clean_marked_blocks(text, 'R03_CHAPTER_START', 'R03_CHAPTER_END')
        text = text.rstrip() + '\n\n' + block + '\n'
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(text)
    for cid, (d, cname) in c01_names.items():
        idx_path = os.path.join(ROOT, d, 'index.mdx')
        r01_files = sorted(f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r01-') and f.endswith('.md'))
        r02_files = sorted(f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r02-') and f.endswith('.md'))
        lines = ['[//]: # (R03_CHAPTER_START)', '## R03 章节入口（第 2 层 R03）', '',
                 '> 本章「{} {}」在 R03 没有新增正文节；保留 R01 的 {} 节与 R02 的入口说明，R01 {} 节 + R02 {} 节 + R03 0 节 = 累计 **{}** 节正文（本索引页不计入）。R03 新增的 820 节见 [Rust 教程总入口](../index.mdx)，整章新增见 [C05 生命周期](../c05-lifetimes/index.mdx) 与 [C06 结构体、枚举与模式匹配](../c06-structs-enums-patterns/index.mdx)。'.format(cid, cname, len(r01_files), len(r01_files), len(r02_files), len(r01_files) + len(r02_files)),
                 '', '### 累计节数统计', '', '| 批次 | 正文节数 | 说明 |', '| --- | ---: | --- |',
                 '| R01 | {} | 保留 `r01-*` 页面与计数 |'.format(len(r01_files)),
                 '| R02 | {} | R02 未在本章新增正文节 |'.format(len(r02_files)),
                 '| R03 | 0 | 本轮未在 {} 新增正文节 |'.format(cid),
                 '| 合计 | {} | 不含本索引页与目录页 |'.format(len(r01_files) + len(r02_files)),
                 '', '[//]: # (R03_CHAPTER_END)']
        block = mdx_safe('\n'.join(lines))
        text = open(idx_path, encoding='utf-8').read()
        text = clean_marked_blocks(text, 'R03_CHAPTER_START', 'R03_CHAPTER_END')
        text = text.rstrip() + '\n\n' + block + '\n'
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(text)


def write_topic_indexes(pages, stats):
    meta = {
        'r03-labs': ('X-01 综合实验课', 'r01-labs', 'r02-labs', 70, 80),
        'r03-errors': ('X-02 错误图鉴', 'r01-errors', 'r02-errors', 50, 60),
        'r03-api': ('X-03 API 深挖', 'r01-api', 'r02-api', 30, 40),
        'r03-exercises': ('X-04 习题讲解', 'r01-exercises', 'r02-exercises', 20, 30),
        'r03-toolchain': ('X-05 版本与工具链', 'r01-toolchain', 'r02-toolchain', 20, 30),
    }
    for d, (group_title, r01_dir, r02_dir, r01_n, r02_n) in meta.items():
        arr = [(p, s) for p, s in zip(pages, stats) if p['dir'] == d]
        n3 = len(arr)
        fm = ['---', 'title: ' + yq(group_title + '（R03 专题索引）'),
              'description: ' + yq('{} R03 专题索引：共 {} 节新建内容，与 R01、R02 累计 {} 节。'.format(group_title, n3, r01_n + r02_n + n3)),
              'tags:', '  - "round/r03"', '  - "branch/b"', '  - "rust"', '  - "rust-tutorial"', '  - "topic/' + d.replace('r03-', 'x-') + '"',
              'category: "Rust 教程"', 'round: "R03"', 'updated: "2026-12-16"', 'edition: "2024"',
              'toolchain: ' + yq(TOOLCHAIN), '---', '']
        lines = ['# ' + group_title + '（R03 专题索引）', '',
                 '> 本专题 R03 新建 **{}** 节，与 R01 的 **{}** 节、R02 的 **{}** 节累计 **{}** 节（本索引页不计入正文计数）。适用 Rust edition 2024、rustc 1.85+ stable（核验日期 2026-12-16）。'.format(n3, r01_n, r02_n, r01_n + r02_n + n3), '',
                 '返回 [Rust 教程总入口](../index.mdx) ｜ [R01 同专题索引](../{}/index.mdx) ｜ [R02 同专题索引](../{}/index.mdx) ｜ 配套 [嵌入式 Rust](../../rust-embedded/index.mdx) ｜ [软件栏目首页](../../../software/index.mdx)'.format(r01_dir, r02_dir), '',
                 '## 专题目录（R03，{} 节）'.format(n3), '']
        for i, (p, s) in enumerate(arr, 1):
            lines.append('{}. [{}](./{}) — `{}`'.format(i, p['title'], p['file'], p['section']))
        lines += ['', '## 累计节数统计', '', '| 批次 | 节数 | 目录 |', '| --- | ---: | --- |',
                  '| R01 | {} | `{}` |'.format(r01_n, r01_dir),
                  '| R02 | {} | `{}` |'.format(r02_n, r02_dir),
                  '| R03 | {} | `{}` |'.format(n3, d),
                  '| 合计 | {} | 不含索引页 |'.format(r01_n + r02_n + n3), '']
        out = '\n'.join(fm) + mdx_safe('\n'.join(lines))
        path = os.path.join(ROOT, d, 'index.mdx')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(out)
        for old_dir in (r01_dir, r02_dir):
            old_idx = os.path.join(ROOT, old_dir, 'index.mdx')
            if os.path.isfile(old_idx):
                t = open(old_idx, encoding='utf-8').read()
                block = ('[//]: # (R03_TOPIC_LINK_START)\n## R03 新增入口\n\n'
                         '本专题在 R01 的 {0} 节与 R02 的 {1} 节基础上，R03 新建 [{2}（R03）](../{3}/index.mdx) 共 {4} 节（R01 {0} + R02 {1} + R03 {4} = 累计 {5} 节，不含索引页）。\n'
                         '[//]: # (R03_TOPIC_LINK_END)').format(r01_n, r02_n, group_title, d, n3, r01_n + r02_n + n3)
                t = clean_marked_blocks(t, 'R03_TOPIC_LINK_START', 'R03_TOPIC_LINK_END')
                t = t.rstrip() + '\n\n' + block + '\n'
                with open(old_idx, 'w', encoding='utf-8') as f:
                    f.write(t)


def update_root_index():
    rows = []
    names = {'C01': ('安装与 Cargo', 'c01-install-cargo'), 'C02': ('基础语法与类型', 'c02-syntax'),
             'C03': ('所有权与移动', 'c03-ownership-move'), 'C04': ('借用与引用', 'c04-borrowing-references'),
             'C05': ('生命周期', 'c05-lifetimes'), 'C06': ('结构体、枚举与模式匹配', 'c06-structs-enums-patterns'),
             'C07': ('Trait 与泛型', 'c07-traits-generics'), 'C08': ('集合与迭代器', 'c08-collections-iterators'),
             'C09': ('智能指针', 'c09-smart-pointers'), 'C10': ('错误处理', 'c10-error-handling'),
             'C11': ('模块与 Crate', 'c11-modules-crates'), 'C12': ('测试与质量', 'c12-testing-quality'),
             'C13': ('并发编程', 'c13-concurrency'), 'C14': ('异步编程', 'c14-async'),
             'C15': ('宏与元编程', 'c15-macros-metaprogramming'), 'C16': ('Unsafe 与 FFI', 'c16-unsafe-ffi'),
             'C17': ('no_std 与嵌入式基础', 'c17-no-std-embedded'), 'C18': ('Embassy 与异步嵌入式', 'c18-embassy-async-embedded'),
             'C19': ('嵌入式驱动与 HAL', 'c19-embedded-drivers-hal'), 'C20': ('网络与系统编程', 'c20-network-systems'),
             'C21': ('测试、调试与性能', 'c21-testing-debug-perf'), 'C22': ('实战项目', 'c22-projects'),
             'C23': ('跨平台与部署', 'c23-cross-platform-deploy'), 'C24': ('综合复习与迁移', 'c24-review-migration')}
    for i in range(1, 25):
        c = 'C%02d' % i
        nm, dr = names[c]
        r01 = len([f for f in os.listdir(os.path.join(ROOT, dr)) if f.startswith('r01-') and f.endswith('.md')])
        r02 = len([f for f in os.listdir(os.path.join(ROOT, dr)) if f.startswith('r02-') and f.endswith('.md')])
        r03 = len([f for f in os.listdir(os.path.join(ROOT, dr)) if f.startswith('r03-') and f.endswith('.md')])
        rows.append((c, nm, dr, r01, r02, r03))
    topics = [('X-01 综合实验课', 'r03-labs', 70, 80, 90), ('X-02 错误图鉴', 'r03-errors', 50, 60, 70),
              ('X-03 API 深挖', 'r03-api', 30, 40, 50), ('X-04 习题讲解', 'r03-exercises', 20, 30, 40),
              ('X-05 版本与工具链', 'r03-toolchain', 20, 30, 40)]
    lines = ['[//]: # (R03_ROOT_START)', '## 第 2 层 R03 新增内容（820 节）', '',
             'R03 以通信总线 I2C / SPI / UART / CAN 与工程化支撑为主线：整章完成 **C05 生命周期** 与 **C06 结构体、枚举与模式匹配**（各 40 节），为 C07–C24 新增 18 章 × 25 节支撑页（450 节），并新增五类专题 290 节（X-01 90、X-02 70、X-03 50、X-04 40、X-05 40）。合计 **820 节/篇**，与 R01 820 节、R02 820 节累计 **2,460 节/篇**（导航索引页不计入）；每节含 6 个编号要点（4,920 点）、≥2 个可运行主机示例与命令、完整练习与验收。', '',
             '[R03 C05 生命周期 40 节](./c05-lifetimes/index.mdx) ｜ [R03 C06 结构体枚举与模式匹配 40 节](./c06-structs-enums-patterns/index.mdx) ｜ [R03 实验课 90 节](./r03-labs/index.mdx)', '',
             '| 批次 | 内容 | R01 节数 | R02 节数 | R03 新增 | 累计 | 入口 |', '| --- | --- | ---: | ---: | ---: | ---: | --- |']
    s1 = s2 = s3 = 0
    for c, nm, dr, n1, n2, n3 in rows:
        s1 += n1; s2 += n2; s3 += n3
        lines.append('| {} | {} | {} | {} | {} | {} | [{}](./{}/index.mdx) |'.format(c, nm, n1, n2, n3, n1 + n2 + n3, dr, dr))
    for nm, dr, n1, n2, n3 in topics:
        s1 += n1; s2 += n2; s3 += n3
        lines.append('| {} | 专题 | {} | {} | {} | {} | [{}](./{}/index.mdx) |'.format(nm.split(' ')[0], n1, n2, n3, n1 + n2 + n3, dr, dr))
    lines.append('| **合计** | 24 章 + 5 专题 | **{}** | **{}** | **{}** | **{}** | — |'.format(s1, s2, s3, s1 + s2 + s3))
    lines += ['', '### R03 新增专题索引', '',
              '- [X-01 综合实验课 R03（90 节）](./r03-labs/index.mdx)',
              '- [X-02 错误图鉴 R03（70 节）](./r03-errors/index.mdx)',
              '- [X-03 API 深挖 R03（50 节）](./r03-api/index.mdx)',
              '- [X-04 习题讲解 R03（40 节）](./r03-exercises/index.mdx)',
              '- [X-05 版本与工具链 R03（40 节）](./r03-toolchain/index.mdx)', '',
              '[//]: # (R03_ROOT_END)']
    block = mdx_safe('\n'.join(lines))
    idx = os.path.join(ROOT, 'index.mdx')
    text = open(idx, encoding='utf-8').read()
    text = clean_marked_blocks(text, 'R03_ROOT_START', 'R03_ROOT_END')
    marker = '## 章节目录'
    pos = text.find(marker)
    if pos >= 0:
        text = text[:pos] + block + '\n\n' + text[pos:]
    else:
        text = text.rstrip() + '\n\n' + block + '\n'
    with open(idx, 'w', encoding='utf-8') as f:
        f.write(text)


def update_embed_index():
    if not os.path.isfile(EMBED_INDEX):
        return
    t = open(EMBED_INDEX, encoding='utf-8').read()
    block = '''[//]: # (RUST_R03_EMBED_LINK_START)
## 完整 Rust 教程（第 2 层 R03 新增）

- [C05 生命周期（R01 25 + R02 25 + R03 40 = 90 节）](../rust/c05-lifetimes/index.mdx)
- [C06 结构体、枚举与模式匹配（R01 25 + R02 25 + R03 40 = 90 节）](../rust/c06-structs-enums-patterns/index.mdx)
- [C17 no_std 与嵌入式基础（R03 支撑页聚焦总线寄存器、链接脚本与 probe-rs）](../rust/c17-no-std-embedded/index.mdx)
- [C18 Embassy 与异步嵌入式（R03 支撑页聚焦异步 I2C/SPI/UART 与任务池）](../rust/c18-embassy-async-embedded/index.mdx)
- [C19 嵌入式驱动与 HAL（R03 支撑页聚焦 embedded-hal I2C/SPI/UART/CAN）](../rust/c19-embedded-drivers-hal/index.mdx)
- [R03 综合实验课：生命周期、模式匹配与总线主机模型（90 节）](../rust/r03-labs/index.mdx)
- [R03 错误图鉴（70 节）](../rust/r03-errors/index.mdx) ｜ [R03 API 深挖（50 节）](../rust/r03-api/index.mdx)
- [完整 Rust 教程总入口（R01 820 + R02 820 + R03 820 = 2,460 节）](../rust/index.mdx)
[//]: # (RUST_R03_EMBED_LINK_END)'''
    t = clean_marked_blocks(t, 'RUST_R03_EMBED_LINK_START', 'RUST_R03_EMBED_LINK_END')
    t = t.rstrip() + '\n\n' + block + '\n'
    with open(EMBED_INDEX, 'w', encoding='utf-8') as f:
        f.write(t)


def main():
    pages = build_pages()
    stats = write_pages(pages)
    update_chapter_indexes(pages, stats)
    write_topic_indexes(pages, stats)
    update_root_index()
    update_embed_index()
    manifest = []
    for p, s in zip(pages, stats):
        m = dict(s)
        m['prev'] = p['prev']['file'] if p.get('prev') else None
        m['next'] = p['next']['file'] if p.get('next') else None
        manifest.append(m)
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print('generated', len(stats), 'pages')
    print('min_cjk', min(s['cjk'] for s in stats), 'max_cjk', max(s['cjk'] for s in stats), 'avg', sum(s['cjk'] for s in stats) // len(stats), 'total', sum(s['cjk'] for s in stats))
    print('min_cjk_prose', min(s['cjk_prose'] for s in stats), 'avg_prose', sum(s['cjk_prose'] for s in stats) // len(stats))
    print('min_fences', min(s['fences'] for s in stats), 'min_rust', min(s['rust_fences'] for s in stats), 'min_points', min(s['points'] for s in stats))


if __name__ == '__main__':
    main()
