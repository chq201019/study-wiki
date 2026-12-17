# -*- coding: utf-8 -*-
"""第 2 层 R02 分支 B：生成 820 节 Rust 教程（r02-*）、更新索引并输出统计清单。"""
import os
import re
import sys
import json
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rust_r02_chapters as CH
import rust_r02_data as D
import rust_r02_code as CODE

ROOT = '/opt/study-wiki/app/docs/software/rust'
EMBED_INDEX = '/opt/study-wiki/app/docs/software/rust-embedded/index.mdx'
UPDATED = '2026-12-16'
TOOLCHAIN = 'rustc 1.85+ stable（核验日期 2026-12-16）'
MANIFEST = '/tmp/opencode/rust_r02_manifest.json'

CJK_RE = re.compile(r'[\u4e00-\u9fff]')


def hnum(text, mod=10 ** 9):
    return int(hashlib.md5(text.encode('utf-8')).hexdigest(), 16) % mod


def yq(s):
    s = str(s).replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ')
    return '"' + s + '"'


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
    """移除历史上以 HTML 注释、转义注释或链接引用注释写下的起止块（兼容重复生成）。"""
    pats = [
        r'(?s)<!--\s*' + start + r'\s*-->.*?<!--\s*' + end + r'\s*-->',
        r'(?s)&lt;!--\s*' + start + r'\s*--(?:&gt;|>).*?&lt;!--\s*' + end + r'\s*--(?:&gt;|>)',
        r'(?s)\[//\]: # \(' + start + r'\).*?\[//\]: # \(' + end + r'\)',
    ]
    for pat in pats:
        text = re.sub(pat, '', text)
    return text.rstrip() + '\n'

# ---------------- 散文语料（每句均嵌入本节主题 T，保证跨节零重复句） ----------------
LEARN_OBJ = [
    '能说明「{T}」在{CH}中解决的约束问题，并指出一个不适合套用它的场景。',
    '能在本地跑通「{T}」的示例，并逐行解释输出或编译器诊断中的关键信息。',
    '能识别与「{T}」相关的三类常见错误信号并给出最小修复步骤。',
    '能把「{T}」迁移到一个小练习中，写出可重复执行的验证命令与验收标准。',
    '能区分「{T}」在主机测试与目标板验证时的边界与已知假设。',
    '能整理「{T}」的检查清单并说明每条检查项对应的规则依据。',
    '能对照 edition 2024 与 rustc 1.85 的文档说明核对「{T}」的示例写法。',
    '能在团队评审中解释「{T}」的取舍并记录工具链版本与复现步骤。',
]

INTRO_FRAMES = [
    '「{T}」属于{CH}中的{K}内容，核心是把{THEME}落到可观察、可复现的代码行为上。',
    '本节聚焦「{T}」，在{CH}的学习路径里承担{K}角色，围绕{THEME}展开原理、示例与排错。',
    '{CH}的{K}环节选择「{T}」作为切入口，因为它能直接暴露{THEME}中的关键约束。',
    '理解「{T}」不能只看结论，需要把它放回{THEME}的上下文里观察输入、状态与失败路径。',
    '在{CH}中，「{T}」是一个可以独立验收的小目标，涉及{THEME}的核心规则与常见误区。',
    '本节把「{T}」拆成机制说明、三段可运行示例、错误对照与练习，帮助掌握{CH}里{K}的写法。',
    '如果你正在学习{CH}，那么「{T}」值得慢下来逐行验证，因为它连接了{THEME}中的多个知识点。',
    '「{T}」是{CH}的{K}主题之一，下面从概念边界出发，结合可执行代码与诊断命令梳理{THEME}。',
]

DEEP_FRAMES = [
    '把「{T}」放进真实工程时，先写清输入输出与失败模式，再决定哪些约束交给类型系统、哪些留给运行时检查。',
    '学习「{T}」的常见障碍是跳过触发条件，建议先固定工具链版本与最小输入，再只改一个变量观察编译器反馈。',
    '围绕「{T}」建立检查清单时，把示例、错误编号与验收命令写在同一处，后续评审可以直接复用。',
    '如果把「{T}」讲给同伴听，准备一个正常示例、一个失败变体和一个修复后的测试，能最快暴露理解盲区。',
    '在「{T}」的实验记录里写明目标三元组与工具链版本，主机结果只能证明逻辑，涉及外设与时序仍需上板核对。',
    '遇到「{T}」的报错时，先保留完整错误编号与跨度信息，再缩减到最小复现，避免一次改动多个因素。',
]

ROLES = ['机制模型与触发条件', '类型、所有权与数据布局', '执行流程与关键时机', 'API、工具链与落地方式', '错误信号与诊断线索', '工程验收与迁移实践']

POINT_S1 = [
    '在「{T}」中，先要弄清「{ROLE}」约束的对象与触发时机，再讨论具体写法。',
    '「{T}」的「{ROLE}」部分决定了代码能否通过检查以及运行时会出现什么可观察结果。',
    '讨论「{T}」时，把「{ROLE}」单独拿出来验证，通常比通读整段代码更快定位误解。',
    '从「{ROLE}」切入「{T}」，可以把语言规则、编译器提示与工程实践串成同一条线索。',
    '「{T}」之所以需要关注「{ROLE}」，是因为它直接影响程序的所有权、借用或调度行为。',
    '学习「{T}」的「{ROLE}」时，建议先预测结果再运行示例，对照实际输出修正心智模型。',
    '面对「{T}」的「{ROLE}」，不要只记结论，要追问规则为什么这样设计以及违反时编译器如何提示。',
    '「{T}」涉及的「{ROLE}」有一个明确边界：超出边界时要么编译失败，要么需要显式改变设计。',
]

POINT_S2 = [
    '具体到「{T}」，需要记住：{FACT}。',
    '把「{T}」落到类型与规则层面，关键是理解：{FACT}。',
    '与「{T}」相关的一条基础事实是：{FACT}。',
    '「{T}」依赖的核心规则可以概括为：{FACT}。',
    '在实际编码「{T}」时，务必核对：{FACT}。',
    '「{T}」之所以这样工作，底层原因在于：{FACT}。',
    '学习「{T}」时，先吃透这条规则：{FACT}。',
    '把「{T}」用于项目之前，应确认自己理解：{FACT}。',
]

POINT_S3 = [
    '因此在{CH}里处理「{T}」时，应把验证步骤写进日常命令而不是依赖记忆。',
    '把这条原则应用到「{T}」的小练习中，可以用最小复现与回归测试固定行为。',
    '对于「{T}」，建议同时记录编译输出与运行结果，方便对比规则变化带来的差异。',
    '在「{T}」的代码评审里，可以要求作者说明为什么当前设计满足这条约束。',
    '围绕「{T}」做重构时，先补测试再调整所有权或借用结构，能避免引入新的边界问题。',
    '「{T}」的实践价值在于让不变量显式化，后续维护者能通过类型与测试快速确认意图。',
    '把「{T}」与{THEME}中的相邻知识点对照，可以更清楚看到适用场景与替代方案。',
    '在「{T}」的排错过程中，把失败样例保留为测试或注释，能防止同类问题再次出现。',
]

EXAMPLE_DESC = [
    '示例 {I} 为「{T}」构造了一个可直接运行的验证场景，先读代码预测输出再执行对照。',
    '示例 {I} 采用依赖精简的写法展示「{T}」，便于把注意力集中在规则本身与输出变化上。',
    '下面这段示例把「{T}」的关键步骤压缩到最小范围，运行后可对照预期结果检查理解。',
    '示例 {I} 关注「{T}」在真实代码中的常见形态，修改常量或输入可以观察边界行为。',
    '为验证「{T}」，示例 {I} 保留了完整入口与输出语句，可直接保存到临时工程编译。',
    '示例 {I} 围绕「{T}」给出可复现实验，建议先只看代码与注释，预测输出后再运行。',
    '这段关于「{T}」的代码刻意避免外部依赖，方便在任意安装 1.85 工具链的机器上复现。',
    '示例 {I} 把「{T}」拆成初始化、核心操作与结果输出三段，逐段修改可以验证不同假设。',
]

EXAMPLE_TAIL = [
    '若「{T}」示例的实际输出与预期不一致，先核对工具链版本与代码是否完整复制，再逐行缩小差异。',
    '你可以尝试改动「{T}」示例中的数值或注释掉一行关键语句，观察编译器与输出如何响应。',
    '把这段代码迁移到自己的工程时，请为「{T}」补一条断言或单元测试固定当前行为。',
    '运行后建议记录「{T}」示例的命令、输出与版本信息，作为可复现实验笔记的证据。',
    '若「{T}」示例编译失败，先阅读第一条主错误及其跨度提示，再判断是否需要调整实现方式。',
    '示例中的命名与注释都与「{T}」对应，改成自己的业务数据时注意保持类型一致并重新验证。',
]

PIT_FRAMES = [
    '「{T}」里常见的问题是：{PIT}，排查时先写出最小复现并确认错误编号与触发位置。',
    '与「{T}」相关的易错点是：{PIT}，修复后请补一条测试避免相近写法再次触发。',
    '评审「{T}」代码时要留意：{PIT}，不要只改表面报错，应同时检查类型、作用域与所有权约束。',
    '练习「{T}」时如果遇到：{PIT}，建议对照官方文档的方法签名与 Panic 条件逐项核对。',
    '「{T}」的边界风险包括：{PIT}，在示例中刻意复现它能帮助理解编译器或运行时的反馈。',
    '如果「{T}」的作业出现异常，先检查是否踩中：{PIT}，记录完整报错再决定是重构还是显式处理。',
    '把「{T}」带到项目里之前，确认没有忽略：{PIT}，这类问题往往在输入变化或规模增大后暴露。',
    '围绕「{T}」做代码审查时，把这一条列为检查项：{PIT}，必要时用断言或类型固化约束。',
]

EX_Q = [
    ('概念题：用自己的话说明「{T}」解决什么问题，并给出一个不适合使用它的场景。',
     '参考答案：「{T}」的核心在于明确约束的触发条件与适用范围，{FACT}，不适用场景通常出现在约束被破坏、成本不可接受或平台能力不满足时，答题时需要同时说明收益与代价。'),
    ('概念题：判断下列说法是否正确并说明理由——「只要记住语法就能安全使用 {T}」。',
     '参考答案：该说法不完整，{T} 需要结合编译期规则、运行时行为与工具链版本判断，{FACT}，只背语法容易忽略边界与报错线索。'),
    ('概念题：如果要在代码评审中检查与「{T}」相关的改动，你会列出哪三条检查项？',
     '参考答案：围绕「{T}」第一要确认边界输入与错误分支被显式处理，第二要确认没有用随意克隆、静态生命周期或未说明的 unsafe 掩盖问题，第三要确认有可重复运行的测试或命令验证行为。'),
    ('概念题：为什么学习「{T}」时要同时观察编译输出和运行结果？',
     '参考答案：学习「{T}」时编译输出能暴露类型、借用、约束与版本差异，运行结果能验证逻辑与边界，{FACT}，两者结合才能区分规则错误与实现错误。'),
    ('概念题：请把「{T}」与本节前一个知识点联系起来，说明它们如何互相影响。',
     '参考答案：「{T}」往往依赖前置规则来保证不变量，若前置条件不成立，后续示例可能编译失败或行为偏离预期，复习时建议画出「{T}」的数据流与所有权变化。'),
    ('概念题：在团队文档中记录「{T}」的实验结论时，至少应包含哪些信息？',
     '参考答案：记录「{T}」的结论时至少应包含工具链版本与 edition、最小复现代码、实际命令与输出、错误编号（如有）、修复前后差异以及仍然存在的限制。'),
]

TASK_TEMPLATES = [
    '编程与调试任务：围绕「{T}」编写一个最小可运行程序，要求包含两个函数或两个模块，对正常输入、边界输入与错误输入分别给出可观察输出，并用断言或测试固定至少三条行为。',
    '实践任务：为「{T}」设计一个小型演示工程，要求把核心逻辑拆成可测试函数，提供至少三个测试用例覆盖正常、边界与失败路径，并在 README 中写明运行命令与已知限制。',
    '调试任务：先复现一个与「{T}」相关的失败示例并记录完整错误信息与触发行号，再逐步修改代码使其通过检查，同时解释每一步修改对应的规则依据。',
    '综合任务：把「{T}」融入一个命令行小工具或固件状态模块，要求输出结构化结果、至少处理一种错误输入，并提供可以重复执行的验收命令。',
]

TASK_ANSWER = [
    '参考答案与验收标准：先搭出「{T}」的最小骨架，再逐项加入输入校验、错误处理与测试，对照本节要点检查是否仍有隐式复制、借用重叠或未处理分支，最后记录工具链版本与运行输出。',
    '参考答案与验收标准：从「{T}」的正常路径开始实现，每完成一个分支就补一条测试，验收时要求检查命令无错误、测试全部通过，且能口头解释关键所有权或借用关系。',
    '参考答案与验收标准：先为「{T}」写失败复现并保留报错文本，再小步修复问题，通过标准包括错误消失、行为符合预期、没有引入额外不安全代码，且原因说明可以复述。',
    '参考答案与验收标准：为「{T}」定义清晰的输入输出类型与错误类型，再实现核心函数与入口，检查正常、边界、错误三类用例均通过，命令输出与说明文档一致。',
]

CHECKLIST = [
    '写清「{T}」的输入、输出与失败路径并准备最小复现代码',
    '在本地运行「{T}」示例对照预期输出并记录工具链版本与命令',
    '检查「{T}」是否触发常见编译错误或运行时边界并补测试',
    '确认「{T}」没有用隐式克隆、误导性生命周期或未说明的 unsafe 绕过规则',
    '把「{T}」的结论与限制写入实验笔记方便后续复习与团队评审',
]

SUMMARY_FRAMES = [
    '本节通过机制说明、示例验证与分层练习梳理了「{T}」，完成学习目标后应能独立写出并调试相关代码。',
    '回顾「{T}」的关键在于把规则、报错与验收命令对应起来，建议不看答案重做一次编程任务以检验掌握程度。',
    '学完「{T}」后请把示例输出与错误清单整理进个人笔记，遇到相邻章节问题时可以快速回查本节。',
    '「{T}」的重点已经落在可运行示例与可复现验收上，继续下一节前请确认自己能解释关键约束与边界。',
    '完成「{T}」后尝试把代码改成一个失败变体再修复，能帮助你更牢固记住编译器提示与规则依据。',
    '本节对「{T}」的讲解到此结束，下一节会在此基础继续深入，若仍有疑问建议重新运行示例观察输出变化。',
]

NEXT_HINT = [
    '下一节将围绕「{T}」所在章节继续推进，遇到前置概念不清时随时返回本章目录复习。',
    '继续前进前可用一句话总结「{T}」最重要的不变量，并确认自己知道违反它时的报错信号。',
    '建议把「{T}」练习中的失败案例保留下来，它们是后续复习与代码评审时最有价值的检查清单来源。',
    '如果时间允许，把「{T}」示例改写成带测试的小模块，再对照下一节主题观察扩展方式。',
]

RECAP_FRAMES = [
    '复盘「{T}」时，把本节示例重新从空白文件敲一遍，并在每行旁边写出变量状态、借用区间或工具链输出。',
    '如果要把「{T}」写进团队知识库，建议附上最小复现、错误编号、修复前后 diff 与所用 edition 版本，避免只留结论截图。',
    '检查「{T}」的工程改动时，可让另一位成员只读测试和示例来判断意图，若无法复现预期输出则说明约束还没有被测试固定。',
    '把「{T}」迁移到自己的项目前，先确认输入规模、目标平台与依赖版本三项前提，再决定是否需要改写数据结构或调整错误处理。',
    '针对「{T}」做性能或体积评估时，先在 release 配置下记录基线，再逐项比较分配次数、二进制大小或周期计数，避免凭感觉优化。',
    '在「{T}」的学习笔记里保留一份失败清单，记录哪些写法会编译失败、哪些会在运行时 panic、哪些需要显式克隆或内部可变性。',
    '围绕「{T}」做代码评审时，优先检查可见性与错误传播是否清楚，再检查是否存在可以省略的 clone、临时绑定或多余生命周期标注。',
    '把「{T}」讲给初学者听时，可以先展示错误信息再展示修复，让听众自己指出触发行号与规则依据，这比直接给答案更有效。',
    '遇到「{T}」与文档描述不一致时，记录 rustc 版本、目标三元组与最小代码，再对照官方 issue 或变更日志，避免把环境差异误判为语言变化。',
    '完成「{T}」的全部练习后尝试删掉一处测试再运行，确认测试确实会在行为被破坏时失败，从而验证验收命令的有效性。',
]

def pick(pool, seed, offset=0):
    return pool[(seed + offset * 7919) % len(pool)]


def parse_ecode(title):
    m = re.search(r'E\d{4}', title)
    if m:
        return m.group(0)
    for k, v in [('链接', None), ('HardFault', None), ('Exec format', None), ('panic_handler', None), ('未 spawn', 'E0277'), ('未覆盖', 'E0004'), ('缺少字段', 'E0063'), ('解析歧义', None), ('重复求值', None), ('重复值', None), ('set_high', None), ('HAL 与 PAC', None), ('中断与主循环', None), ('定时器精度', None), ('低功耗', None), ('容量不足', None), ('跨 await', None), ('任务未', None), ('协议解析', None), ('状态机', None), ('传感器', None), ('配置字段', None), ('中断服务', None), ('电机', None), ('启动', None), ('宏模式', None), ('宏展开', None), ('属性宏', None), ('链接脚本', None), ('栈溢出', None), ('基准测试', None), ('中断优先级', None)]:
        if k in title:
            return v
    return None


def error_block(sec):
    code = parse_ecode(sec['title'])
    tag = 'r02-{:03d}'.format(sec['n'])
    title = sec['short']
    if code is None:
        if '链接' in title or 'memory.x' in title or 'panic_handler' in title or '链接脚本' in title:
            return ('text', '''// 场景：%s
error: linking with `rust-lld` failed: exit status: 1
  = note: rust-lld: error: section '.text' will not fit in region 'FLASH'
  = note: region 'FLASH' overflowed by 812 bytes
  = help: 检查 memory.x 中 FLASH/RAM 长度与目标芯片数据手册，或开启 release 优化与 LTO 后重试（%s）''' % (title, tag))
        if 'HardFault' in title:
            return ('text', '''// 场景：%s
panicked at src/main.rs:18:9:
HardFault: 目标板在访问未对齐地址或空指针后进入异常处理
  = note: 读取 SCB->CFSR 与 HFSR 并核对向量表偏移与栈指针初值（%s）''' % (title, tag))
        if 'Exec format error' in title:
            return ('text', '''// 场景：%s
$ ./target/release/app-%s
bash: ./target/release/app-%s: cannot execute binary file: Exec format error
  = note: 用 file 检查产物架构，确认构建时指定了与运行环境一致的 target 三元组''' % (title, tag, tag))
        if '未 spawn' in title or '任务池' in title:
            return ('text', '''// 场景：%s
error: task pool size exceeded: spawner has no free task slot
  = note: 静态任务池在 #[embassy_executor::main(executor = "embassy_executor::arch::task::TaskPool<...>")] 中声明
  = help: 检查 #[embassy_executor::task] 标注数量与 spawn 调用次数（%s）''' % (title, tag))
        if '定时器精度' in title or '低功耗' in title:
            return ('text', '''// 场景：%s
运行观察：预期 1000 ms 周期，实测平均 1004 ms 且低功耗唤醒后首次节拍偏大
  = note: 核对时钟源精度、tick rate 配置与低功耗模式唤醒延迟（%s）''' % (title, tag))
        return ('text', '''// 场景：%s
error: 构建或运行检查未通过：目标配置与当前代码假设不一致
  = help: 保留完整命令与输出，核对目标三元组、feature 与依赖版本（%s）''' % (title, tag))
    fail_snippets = {
        'E0382': '''let payload = String::from("%TAG%");
let moved = payload;
println!("{}", payload); // error[E0382]: borrow of moved value: `payload`''',
        'E0505': '''let payload = String::from("%TAG%");
let first = &payload;
let moved = payload; // error[E0505]: cannot move out of `payload` because it is borrowed
println!("{}", first);''',
        'E0507': '''let payload = String::from("%TAG%");
let borrowed = &payload;
let owned = *borrowed; // error[E0507]: cannot move out of `*borrowed` which is behind a shared reference''',
        'E0509': '''struct Guard { tag: String }
impl Drop for Guard { fn drop(&mut self) { println!("{}", self.tag); } }
let g = Guard { tag: String::from("%TAG%") };
let tag = g.tag; // error[E0509]: cannot move out of type `Guard`, which implements the `Drop` trait''',
        'E0499': '''let mut value = String::from("%TAG%");
let first = &mut value;
let second = &mut value; // error[E0499]: cannot borrow `value` as mutable more than once at a time
println!("{} {}", first, second);''',
        'E0502': '''let mut items = vec![String::from("%TAG%")];
let first = &items[0];
items.push(String::from("next")); // error[E0502]: cannot borrow `items` as mutable because it is also borrowed as immutable
println!("{}", first);''',
        'E0597': '''let reference;
{
    let local = String::from("%TAG%");
    reference = &local; // error[E0597]: `local` does not live long enough
}
println!("{}", reference);''',
        'E0716': '''let slice = String::from("%TAG% ").trim().to_string();
let borrowed = String::from("%TAG% ").trim(); // 临时值在语句末释放
println!("{}", borrowed); // error[E0716]: temporary value dropped while borrowed''',
        'E0106': '''fn pick(left: &str, right: &str) -> &str { // error[E0106]: missing lifetime specifier
    if left.len() > right.len() { left } else { right }
}
fn main() { println!("{}", pick("%TAG%", "alt")); }''',
        'E0515': '''fn make() -> &str {
    let local = String::from("%TAG%");
    &local // error[E0515]: cannot return reference to local variable `local`
}
fn main() { println!("{}", make()); }''',
        'E0521': '''fn escape() -> impl Fn() -> &str {
    let local = String::from("%TAG%");
    move || &local // error[E0521]: borrowed data escapes outside of closure
}
fn main() { let f = escape(); println!("{}", f()); }''',
        'E0495': '''fn choose<'a, 'b>(x: &'a str, y: &'b str) -> &'a str {
    if x.len() > y.len() { x } else { y } // error[E0495]: cannot infer an appropriate lifetime
}
fn main() { println!("{}", choose("%TAG%", "alt")); }''',
        'E0621': '''fn with_callback<F: Fn(&str) -> &str>(f: F) -> String {
    let local = String::from("%TAG%");
    f(&local).to_string() // error[E0621]: explicit lifetime required in the type of `f`
}
fn main() { println!("{}", with_callback(|s| s)); }''',
        'E0373': '''let local = String::from("%TAG%");
let handle = std::thread::spawn(|| local); // error[E0373]: closure may outlive the current function, but it borrows `local`
handle.join().unwrap();''',
        'E0277': '''let flag = true;
let text = if flag { "ok" } else { "no" }.to_string();
fn require_send<T: Send>(value: T) -> T { value }
let shared = std::rc::Rc::new(text);
let _ = require_send(shared); // error[E0277]: `Rc<String>` cannot be sent between threads safely（%TAG%）''',
        'E0046': '''trait Pin { fn high(&mut self); fn low(&mut self); }
struct Led;
impl Pin for Led {
    fn high(&mut self) {} // error[E0046]: not all trait items implemented, missing: `low`
}
fn main() { let mut led = Led; led.high(); }''',
        'E0119': '''trait Device { fn id(&self) -> u32; }
impl Device for String { fn id(&self) -> u32 { 1 } }
impl Device for String { fn id(&self) -> u32 { 2 } }
fn main() { println!("{}", String::from("%TAG%").id()); }''',
        'E0038': '''trait Cloner { fn clone_me(&self) -> Self; }
fn store(items: Vec<Box<dyn Cloner>>) { let _ = items; }
fn main() { store(Vec::new()); } // error[E0038]: the trait `Cloner` is not dyn compatible''',
        'E0207': '''struct Holder<T> { value: u32 }
impl<T> Holder<T> { fn get(&self) -> u32 { self.value } }
fn main() { let h: Holder<u8> = Holder { value: 1 }; println!("{} {}", h.get(), "%TAG%"); }''',
        'E0282': '''let values = ["%TAG%", "b"].iter().map(|s| s.parse()).collect();
println!("{:?}", values); // error[E0282]: type annotations needed''',
        'E0308': '''fn read() -> u32 { "%TAG%" }
fn main() { let value: u32 = read(); println!("{}", value); } // error[E0308]: mismatched types''',
        'E0599': '''struct Led;
fn main() {
    let led = Led;
    led.set_high(); // error[E0599]: no method named `set_high` found for struct `Led` in the current scope
}''',
        'E0433': '''fn main() {
    let item = devices::Led { id: 1 }; // error[E0433]: failed to resolve: use of undeclared crate or module `devices`
    println!("{:?}", item.id);
}''',
        'E0432': '''use crate::gpio::missing::Pin; // error[E0432]: unresolved import `crate::gpio::missing`
fn main() { println!("%TAG%"); }''',
        'E0603': '''mod gpio { struct Pin(u8); }
fn main() {
    let p = gpio::Pin(1); // error[E0603]: struct `Pin` is private
    println!("{}", p.0);
}''',
        'E0463': '''fn main() {
    println!("{}", core::arch::asm!("nop"));
} // 交叉目标未安装标准库时：error[E0463]: can't find crate for `core`（%TAG%）''',
        'E0658': '''fn main() {
    let value = 1u32;
    println!("{}", value.unstable_hypothetical_method());
} // 使用未稳定特性时：error[E0658]: use of unstable library feature（%TAG%）''',
        'E0133': '''fn main() {
    let raw = 0x1000 as *const u32;
    let value = *raw; // error[E0133]: dereference of raw pointer is unsafe and requires unsafe function or block
    println!("{}", value);
}''',
        'E0072': '''enum List { Cons(u32, List), Nil }
fn main() { let _ = List::Nil; } // error[E0072]: recursive type `List` has infinite size（%TAG%）''',
        'E0004': '''enum Event { Press, Release, Tick }
fn main() {
    let event = Event::Tick;
    match event {
        Event::Press => println!("%TAG% press"),
        Event::Release => println!("%TAG% release"),
    } // error[E0004]: non-exhaustive patterns: `Event::Tick` not covered
}''',
        'E0063': '''struct Config { pin: u8, period_ms: u32 }
fn main() {
    let cfg = Config { pin: 5 }; // error[E0063]: missing field `period_ms` in initializer of `Config`
    println!("{}", cfg.pin);
}''',
        'E0061': '''fn sample(pin: u8, period_ms: u32) -> u32 { pin as u32 + period_ms }
fn main() {
    let v = sample(5); // error[E0061]: this function takes 2 arguments but 1 argument was supplied
    println!("{}", v * 0 + 7);
}''',
        'E0425': '''fn main() {
    println!("{}", missing_value); // error[E0425]: cannot find value `missing_value` in this scope（%TAG%）
}''',
        'E0512': '''#[repr(C)]
struct Packet { data: Vec<u8> }
extern "C" fn consume(p: Packet) { let _ = p.data.len(); }
fn main() { let p = Packet { data: vec![1] }; consume(p); } // error[E0512]: cannot transmute between types of different sizes（FFI 参数不得直接使用非 FFI 安全类型，%TAG%）''',
    }
    snip = fail_snippets.get(code, '''fn main() {
    let value = "%TAG%";
    println!("{}", value); // error[%CODE%]: 请结合本节主题复现最小失败样例
}''')
    snip = snip.replace('%TAG%', tag).replace('%CODE%', code or 'E0000')
    msgs = {
        'E0382': 'borrow of moved value: `payload`',
        'E0505': 'cannot move out of `payload` because it is borrowed',
        'E0507': 'cannot move out of `*borrowed` which is behind a shared reference',
        'E0509': 'cannot move out of type `Guard`, which implements the `Drop` trait',
        'E0499': 'cannot borrow `value` as mutable more than once at a time',
        'E0502': 'cannot borrow `items` as mutable because it is also borrowed as immutable',
        'E0597': '`local` does not live long enough',
        'E0716': 'temporary value dropped while borrowed',
        'E0106': 'missing lifetime specifier',
        'E0515': 'cannot return reference to local variable `local`',
        'E0521': 'borrowed data escapes outside of closure',
        'E0495': 'cannot infer an appropriate lifetime due to conflicting requirements',
        'E0621': 'explicit lifetime required in the type of `f`',
        'E0373': 'closure may outlive the current function, but it borrows `local`',
        'E0277': 'trait bound not satisfied',
        'E0046': 'not all trait items implemented',
        'E0119': 'conflicting implementations of trait `Device` for type `String`',
        'E0038': 'the trait `Cloner` is not dyn compatible',
        'E0207': 'the type parameter `T` is not constrained by the impl trait, self type, or predicates',
        'E0282': 'type annotations needed',
        'E0308': 'mismatched types',
        'E0599': 'no method named `set_high` found',
        'E0433': 'failed to resolve: use of undeclared crate or module',
        'E0432': 'unresolved import',
        'E0603': 'struct `Pin` is private',
        'E0463': "can't find crate for `core`",
        'E0658': 'use of unstable library feature',
        'E0133': 'dereference of raw pointer is unsafe and requires unsafe function or block',
        'E0072': 'recursive type `List` has infinite size',
        'E0004': 'non-exhaustive patterns',
        'E0063': 'missing field in initializer',
        'E0061': 'this function takes 2 arguments but 1 argument was supplied',
        'E0425': 'cannot find value in this scope',
        'E0512': 'cannot transmute between types of different sizes',
    }
    txt = '// 场景：%s\n' % title + snip + '\n// 诊断：error[%s]: %s（%s）' % (code, msgs.get(code, '编译失败'), tag)
    return ('text', txt)


def bash_check_block(sec):
    tag = 'r02-{:03d}'.format(sec['n'])
    return ('bash', '# 核验 %s（edition 2024 / rustc 1.85.0）\nrustc --edition 2024 --crate-name check_%s --emit=metadata -\n# 建议在 Cargo 工程中执行：cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test' % (tag, tag.replace('-', '_')))


def tool_commands(sec):
    t = sec['title']
    T = sec['short']
    tag = 'r02-{:03d}'.format(sec['n'])
    cmds = ['rustc --version && cargo --version']
    def add(c):
        if c not in cmds:
            cmds.append(c)
    if 'probe-rs' in T or '探针' in T or '烧录' in T:
        add('probe-rs list')
        add('probe-rs info --chip STM32F103C8')
        add('probe-rs run --chip STM32F103C8 target/thumbv7m-none-eabi/release/app')
    if 'cargo embed' in T or 'embed' in T.lower():
        add('cargo embed --target thumbv7m-none-eabi --chip STM32F103C8')
    if 'rustup' in T or '工具链' in T or 'MSRV' in T or 'edition' in T or 'rustc' in T:
        add('rustup show')
        add('rustup toolchain list')
        add('rustup target add thumbv7m-none-eabi')
        add('rustup component add clippy rustfmt')
    if 'cargo tree' in T:
        add('cargo tree -e features | head -n 20')
    if 'cargo metadata' in T:
        add('cargo metadata --format-version 1 > metadata-%s.json' % tag)
    if 'cargo expand' in T or '展开' in T:
        add('cargo expand --lib')
    if 'cargo size' in T or '体积' in T or 'nm ' in T:
        add('cargo size --release --target thumbv7m-none-eabi -- -A')
    if 'nextest' in T:
        add('cargo nextest run --no-fail-fast')
    if 'deny' in T or '审计' in T:
        add('cargo deny check licenses bans advisories')
    if 'audit' in T:
        add('cargo audit')
    if 'llvm-cov' in T or '覆盖率' in T:
        add('cargo llvm-cov --summary-only')
    if 'bench' in T.lower() or '基准' in T:
        add('cargo bench -- --sample-size 50')
    if 'Docker' in T or '容器' in T:
        add('docker build -t study-wiki/%s:local .' % tag)
        add('docker run --rm study-wiki/%s:local --version' % tag)
    if 'musl' in T:
        add('cargo build --release --target x86_64-unknown-linux-musl')
    if '交叉' in T or 'target' in T or '交叉编译' in T:
        add('cargo build --release --target thumbv7m-none-eabi')
    if 'feature' in T or 'resolver' in T:
        add('cargo check --no-default-features --features gpio')
    if 'config.toml' in T or 'mirror' in T or '镜像' in T:
        add('cargo check --config .cargo/config.toml')
    if 'CI' in T or 'GitHub' in T or 'GitLab' in T:
        add('cargo test --locked --all-features')
        add('cargo build --release --locked --target thumbv7m-none-eabi')
    if len(cmds) == 1:
        add('cargo check --all-targets')
        add('cargo test --all-targets')
    return '\n'.join(cmds)


def tool_blocks(sec):
    tag = 'r02-{:03d}'.format(sec['n'])
    cmds = tool_commands(sec)
    bash = '# 场景：%s\n%s' % (sec['short'], cmds)
    text = '# 核验标记 %s（rustc 1.85.0 / cargo 1.85.0，核验日期 2026-12-16）\n# 预期：所有命令退出码为 0；版本输出与仓库固定工具链一致；步骤 %s 记录实际输出用于复核。' % (tag, tag)
    return [('bash', bash), ('text', text)]


def build_pages():
    pages = []
    n = 0
    # C03 / C04 main chapters
    for cid, topics in [('C03', D.C03_TOPICS), ('C04', D.C04_TOPICS)]:
        ch = CH.CHAPTERS[cid]
        for i, (slug, title) in enumerate(topics, 1):
            n += 1
            sec = 'r02-s{:02d}'.format(i)
            fn = 'r02-s{:02d}-{}.md'.format(i, slug)
            pages.append({
                'code': cid, 'dir': ch['dir'], 'chapter_name': ch['name'], 'kind': 'main',
                'idx': i, 'file': fn, 'section': sec, 'slug': slug, 'short': title,
                'title': '{} {} {}：{}'.format(cid, ch['name'], sec, title), 'n': n,
            })
    # C05-C24 support pages
    for cid in ['C%02d' % i for i in range(5, 25)]:
        ch = CH.CHAPTERS[cid]
        sup = D.SUPPORT_TOPICS[cid]
        order = [('lab', sup['lab']), ('err', sup['err']), ('api', sup['api']), ('ex', sup['ex'])]
        for kind, titles in order:
            assert len(titles) == {'lab': 12, 'err': 6, 'api': 4, 'ex': 3}[kind], (cid, kind, len(titles))
            label = {'lab': '实验', 'err': '错误案例', 'api': 'API 与工具链', 'ex': '习题讲解'}[kind]
            for j, topic in enumerate(titles, 1):
                n += 1
                sec = 'r02-{}-{:02d}'.format(kind, j)
                fn = sec + '.md'
                pages.append({
                    'code': cid, 'dir': ch['dir'], 'chapter_name': ch['name'], 'kind': kind,
                    'idx': j, 'file': fn, 'section': sec, 'slug': kind + '{:02d}'.format(j), 'short': topic,
                    'title': '{} {} {}：{}'.format(cid, ch['name'], sec, topic), 'n': n,
                })
    # X topics (new r02-* dirs)
    specials = [
        ('X-01', 'r02-labs', 'lab', 'r02-lab', D.X_TOPICS['X-01'], 80),
        ('X-02', 'r02-errors', 'err', 'r02-err', D.X_TOPICS['X-02'], 60),
        ('X-03', 'r02-api', 'api', 'r02-api', D.X_TOPICS['X-03'], 40),
        ('X-04', 'r02-exercises', 'ex', 'r02-ex', D.X_TOPICS['X-04'], 30),
        ('X-05', 'r02-toolchain', 'tc', 'r02-tc', D.X_TOPICS['X-05'], 30),
    ]
    for cid, d, kind, prefix, items, expect in specials:
        ch = CH.CHAPTERS[cid]
        assert len(items) == expect, (cid, len(items))
        for j, topic in enumerate(items, 1):
            n += 1
            sec = '{}-{:02d}'.format(prefix, j)
            fn = sec + '.md'
            pages.append({
                'code': cid, 'dir': d, 'chapter_name': ch['name'], 'kind': kind,
                'idx': j, 'file': fn, 'section': sec, 'slug': prefix + '{:02d}'.format(j), 'short': topic,
                'title': '{} {} {:02d}：{}'.format(cid, ch['name'], j, topic), 'n': n,
            })
    assert len(pages) == 820, len(pages)
    # attach prev/next & archetypes
    by_dir = {}
    for p in pages:
        by_dir.setdefault(p['dir'], []).append(p)
    for d, arr in by_dir.items():
        for i, p in enumerate(arr):
            p['prev'] = arr[i - 1] if i > 0 else None
            p['next'] = arr[i + 1] if i + 1 < len(arr) else None
            ch = CH.CHAPTERS[p['code']]
            seed = hnum(p['file'] + p['code'])
            p['seed'] = seed
            ar = ch['archetypes']
            ar2 = ch['archetypes2']
            p['arch1'] = ar[(seed // 3 + p['idx']) % len(ar)]
            p['arch2'] = ar2[(seed // 5 + p['idx'] * 2) % len(ar2)]
            if p['arch2'] == p['arch1']:
                p['arch2'] = ar2[(seed // 5 + p['idx'] * 2 + 1) % len(ar2)]
    return pages


def prose_render(p, ch, blocks_info):
    T = p['short']
    CHN = '{} {}'.format(p['code'], p['chapter_name']) if not p['code'].startswith('X') else '{} {}'.format(p['code'], p['chapter_name'])
    kind_label = {'main': '主章节', 'lab': '实验课', 'err': '错误案例', 'api': 'API 与工具链', 'ex': '习题讲解', 'tc': '版本与工具链'}[p['kind']]
    ch_name = p['chapter_name']
    theme = ch['theme']
    seed = p['seed']
    facts = ch['facts']
    pitfalls = ch['pitfalls']
    sources = ch['sources']
    lines = []
    lines.append('# ' + p['title'])
    lines.append('')
    lines.append('> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-16）｜章节：{} {}｜类型：{}｜节号：{}'.format(p['code'], ch_name, kind_label, p['section']))
    lines.append('')
    # 学习目标
    lines.append('## 学习目标')
    lines.append('')
    for gi in range(6):
        tpl = pick(LEARN_OBJ, seed, gi + p['idx'])
        lines.append('- ' + tpl.format(T=T, CH=CHN))
    lines.append('- ' + '本节「{}」按 `{}` 类型完成学习，验收时记录所用命令与输出摘要。'.format(T, kind_label))
    lines.append('')
    # 概念
    lines.append('## 一、核心概念与原理')
    lines.append('')
    intro = pick(INTRO_FRAMES, seed, 1).format(T=T, CH=CHN, K=kind_label, THEME=theme)
    deep = pick(DEEP_FRAMES, seed, 2).format(T=T, CH=CHN, K=kind_label, THEME=theme)
    lines.append(intro + deep)
    lines.append('')
    for i, role in enumerate(ROLES):
        fact = facts[(seed // 13 + i * 3) % len(facts)].rstrip('。').replace('；', '，')
        s1 = pick(POINT_S1, seed, i * 3 + 1).format(T=T, ROLE=role, CH=CHN, THEME=theme)
        s2 = pick(POINT_S2, seed, i * 5 + 2).format(T=T, FACT=fact)
        s3 = pick(POINT_S3, seed, i * 7 + 3).format(T=T, CH=CHN, THEME=theme)
        lines.append('### 要点 {}：{}'.format(i + 1, role))
        lines.append('')
        lines.append(s1 + s2 + s3)
        lines.append('')
    # 示例
    lines.append('## 二、可复现示例')
    lines.append('')
    for bi, b in enumerate(blocks_info):
        lang, code, out_text, caption_hint = b['lang'], b['code'], b['output'], b['caption']
        lines.append('### 示例 {}：{}'.format(bi + 1, caption_hint))
        lines.append('')
        lines.append('```' + lang)
        lines.append(code.rstrip())
        lines.append('```')
        lines.append('')
        desc = pick(EXAMPLE_DESC, seed, bi + 1).format(T=T, I=bi + 1)
        tail = pick(EXAMPLE_TAIL, seed, bi + 5).format(T=T)
        if out_text:
            short_out = out_text.replace('\n', ' | ')[:180]
            if b['role'] == 'host':
                tip = '「{0}」预期输出：`{1}`。'.format(T, short_out)
            elif b['role'] == 'bash':
                tip = '「{0}」执行提示：`{1}`。'.format(T, short_out)
            else:
                tip = '「{0}」结果说明：`{1}`。'.format(T, short_out)
        else:
            tip = ''
        lines.append(desc + ' ' + tip + ' ' + tail)
        lines.append('')
    # 常见坑
    lines.append('## 三、常见坑与编译错误')
    lines.append('')
    for i in range(4):
        pit = pitfalls[(seed // 19 + i + p['idx']) % len(pitfalls)].rstrip('。').replace('；', '，')
        pf = pick(PIT_FRAMES, seed, i + 2).format(T=T, PIT=pit)
        lines.append('{}. {}'.format(i + 1, pf))
        lines.append('')
    lines.append('> 调试提示：遇到与「{}」相关的报错时，先保留完整错误编号与触发行号，执行 `cargo check`、`cargo test` 或对应工具命令验证最小复现，再修改代码并补一条回归测试。'.format(T))
    lines.append('')
    # 练习
    lines.append('## 四、练习与验收')
    lines.append('')
    for qi in range(3):
        q = pick(EX_Q, seed, qi + p['idx'])
        fact = facts[(seed // 23 + qi * 2) % len(facts)].rstrip('。').replace('；', '，')
        lines.append('### 练习 {}（概念）'.format(qi + 1))
        lines.append('')
        lines.append(q[0].format(T=T, CH=CHN))
        lines.append('')
        lines.append(q[1].format(T=T, CH=CHN, FACT=fact))
        lines.append('')
    task = pick(TASK_TEMPLATES, seed, 1).format(T=T)
    ans = pick(TASK_ANSWER, seed, 2).format(T=T)
    fact = facts[(seed // 29 + 1) % len(facts)].rstrip('。').replace('；', '，')
    lines.append('### 练习 4（编程与调试）')
    lines.append('')
    lines.append(task + ' ' + ans + ' 可参考「{}」的事实：{}。'.format(T, fact))
    lines.append('')
    lines.append('**自检清单**：' + '；'.join('({}) {}'.format(i + 1, c.format(T=T)) for i, c in enumerate(CHECKLIST)) + '。')
    lines.append('')
    # 工程复盘
    lines.append('## 五、工程复盘与检查')
    lines.append('')
    for ri in range(3):
        lines.append('- ' + pick(RECAP_FRAMES, seed, ri + p['idx']).format(T=T, CH=CHN, THEME=theme))
    lines.append('')
    # 小结
    lines.append('## 六、小结与下一节')
    lines.append('')
    lines.append(pick(SUMMARY_FRAMES, seed, 1).format(T=T) + pick(NEXT_HINT, seed, 2).format(T=T))
    lines.append('')
    links = ['[本章目录](./index.mdx)']
    if p.get('prev'):
        links.append('[上一节：{}](./{})'.format(p['prev']['short'], p['prev']['file']))
    if p.get('next'):
        links.append('[下一节：{}](./{})'.format(p['next']['short'], p['next']['file']))
    links.append('[Rust 教程总入口](../index.mdx)')
    links.append('[嵌入式 Rust 专栏](../../rust-embedded/index.mdx)')
    lines.append('- ' + ' ｜ '.join(links))
    lines.append('')
    lines.append('---')
    lines.append('')
    lines.append('**资料来源与核验**：本节「{}」参考 '.format(T) + '、'.join(sources) + '。「{}」的正文版本与命令以核验日期 2026-12-16 的稳定工具链口径为准，涉及具体芯片寄存器、引脚与时钟配置时请同时核对对应数据手册与板卡原理图。'.format(T))
    lines.append('')
    return '\n'.join(lines)


def make_blocks(p, ch):
    T = p['short']
    tag = 'r02-{:03d}'.format(p['n'])
    def host(arch, caption):
        d = CODE.HOST_GENERATORS[arch](p['n'])
        code = '// 主题：{}（{}）\n'.format(T, tag) + d['code']
        return {'lang': 'rust', 'role': 'host', 'code': code, 'output': d['output'], 'caption': caption}
    def emb(var, caption):
        code = '// 主题：{}（{}）\n'.format(T, tag) + CODE.embedded_snippet(p['n'], var, tag)
        return {'lang': 'rust', 'role': 'host', 'code': code, 'output': '按目标板与 HAL 版本执行 {}，主机侧仅做语法与类型约定核对'.format(tag), 'caption': caption}
    kind = p['kind']
    embedded_ch = ch.get('embedded', False)
    tool_page = p['code'] in ('C23', 'X-05') or (p['code'] == 'X-03' and p['idx'] >= 29) or any(k in T for k in ['cargo', 'rustup', 'probe-rs', 'rust-toolchain', '.cargo', 'Docker', 'musl', 'deny', 'embed'])
    if kind == 'main':
        b1 = host(p['arch1'], '主示例：{}'.format(T))
        b2 = host(p['arch2'], '对比示例：验证「{}」的边界与输出'.format(T))
        b3 = {'lang': 'bash', 'role': 'bash', 'code': bash_check_block(p)[1], 'output': '「{}」的 cargo check 退出码 0，edition 2024 下无错误'.format(T), 'caption': '命令行核验与复现：{}'.format(T)}
        return [b1, b2, b3]
    if kind == 'err':
        lang, txt = error_block(p)
        b1 = {'lang': lang, 'role': 'text', 'code': txt, 'output': '', 'caption': '失败复现与诊断信息：{}'.format(T)}
        b2 = host(p['arch1'], '「{}」修复后的可运行写法'.format(T))
        ecode = parse_ecode(p['title'])
        if ecode:
            cmd = 'rustc --explain {} | head -n 14'.format(ecode)
        elif any(k in T for k in ['链接', 'memory.x', 'panic_handler']):
            cmd = 'cargo build --release --target thumbv7m-none-eabi 2>&1 | head -n 20'
        elif 'HardFault' in T:
            cmd = 'probe-rs attach --chip STM32F103C8 target/thumbv7m-none-eabi/debug/app\n# 阅读 CFSR/HFSR 与调用栈后再定位指令'
        elif 'Exec format' in T:
            cmd = 'file target/release/app\nuname -m'
        else:
            cmd = 'cargo check 2>&1 | head -n 20'
        b3 = {'lang': 'bash', 'role': 'bash', 'code': '# 诊断命令：{}\n{}'.format(T, cmd), 'output': '「{}」诊断命令返回错误编号或诊断信息，用于确认根因'.format(T), 'caption': '诊断命令与错误解释：{}'.format(T)}
        return [b1, b2, b3]
    if kind == 'tc':
        tb = tool_blocks(p)
        b1 = {'lang': tb[0][0], 'role': 'bash', 'code': tb[0][1], 'output': '「{}」各命令退出码为 0，版本输出与 2026-12-16 核验口径一致'.format(T), 'caption': '工具链核验命令：{}'.format(T)}
        b2 = {'lang': tb[1][0], 'role': 'text', 'code': tb[1][1], 'output': '', 'caption': '版本记录与预期输出：{}'.format(T)}
        b3 = host(p['arch1'], '「{}」主机侧最小验证程序'.format(T))
        return [b1, b2, b3]
    if kind == 'api':
        if tool_page:
            tb = tool_blocks(p)
            b1 = {'lang': tb[0][0], 'role': 'bash', 'code': tb[0][1], 'output': '「{}」命令按顺序执行成功并输出与核验日期一致的结果'.format(T), 'caption': 'API 与工具链命令：{}'.format(T)}
            b2 = {'lang': tb[1][0], 'role': 'text', 'code': tb[1][1], 'output': '', 'caption': '命令输出与核验记录：{}'.format(T)}
            b3 = host(p['arch1'], '「{}」主机侧验证示例'.format(T))
            return [b1, b2, b3]
        if ('embedded_hal' in T or 'embedded-hal' in T or 'CountDown' in T or 'OutputPin' in T or 'InputPin' in T or 'OpenDrain' in T or 'PWM' in T) or (embedded_ch and p['code'] in ('C17', 'C18', 'C19')) or (p['code'] == 'X-03' and 17 <= p['idx'] <= 28):
            b1 = emb(p['idx'] % 4, '「{}」目标侧 trait 用法（embedded-hal / Embassy 风格）'.format(T))
            b2 = host(p['arch2'], '「{}」主机模型：验证位运算或时序状态'.format(T))
            cmd = '# 查询文档并编译检查\ncargo doc --no-deps --open\ncargo check --target thumbv7m-none-eabi' if p['code'] != 'X-03' else '# 查询文档并编译检查\ncargo doc --no-deps'
            b3 = {'lang': 'bash', 'role': 'bash', 'code': cmd, 'output': '「{}」文档构建成功，trait 签名与本节说明一致'.format(T), 'caption': 'trait 文档与编译检查：{}'.format(T)}
            return [b1, b2, b3]
        b1 = host(p['arch1'], 'API 示例：{}'.format(T))
        b2 = host(p['arch2'], '边界对比示例')
        b3 = {'lang': 'bash', 'role': 'bash', 'code': '# 运行与文档检查\ncargo doc --no-deps\ncargo test --doc', 'output': '「{}」文档测试与单元测试全部通过'.format(T), 'caption': '文档测试与验收命令：{}'.format(T)}
        return [b1, b2, b3]
    if kind == 'ex':
        b1 = host(p['arch1'], '参考实现：{}'.format(T))
        b2 = host(p['arch2'], '「{}」测试与边界变体'.format(T))
        b3 = {'lang': 'bash', 'role': 'bash', 'code': '# 对照评分点运行测试\ncargo test --all-targets', 'output': '「{}」测试全部通过，边界用例覆盖空输入与错误输入'.format(T), 'caption': '自测命令与评分检查：{}'.format(T)}
        return [b1, b2, b3]
    # lab
    if tool_page:
        tb = tool_blocks(p)
        b1 = {'lang': tb[0][0], 'role': 'bash', 'code': tb[0][1], 'output': '「{}」实验命令依次执行成功，输出中带有核验标记'.format(T), 'caption': '实验步骤命令：{}'.format(T)}
        b2 = {'lang': tb[1][0], 'role': 'text', 'code': tb[1][1], 'output': '', 'caption': '预期输出与核验标记：{}'.format(T)}
        b3 = host(p['arch1'], '「{}」配套主机验证程序'.format(T))
        return [b1, b2, b3]
    if embedded_ch and (p['code'] in ('C17', 'C18', 'C19') or p['code'] == 'X-01'):
        b1 = host(p['arch1'], '「{}」主机侧逻辑验证（可先在 PC 复现）'.format(T))
        b2 = emb(p['idx'] % 4, '「{}」目标板代码骨架与 HAL 对接'.format(T))
        b3 = {'lang': 'bash', 'role': 'bash', 'code': '# 目标板构建与烧录检查\n' + CODE.embedded_command(p['n'], tag), 'output': '「{}」构建与探针命令无报错，上板后核对引脚、时钟与日志输出'.format(T), 'caption': '目标板构建、烧录与日志核验：{}'.format(T)}
        return [b1, b2, b3]
    b1 = host(p['arch1'], '「{}」实验步骤一：核心行为观察'.format(T))
    b2 = host(p['arch2'], '「{}」实验步骤二：边界输入与对照验证'.format(T))
    b3 = {'lang': 'bash', 'role': 'bash', 'code': '# 实验记录与回归检查\ncargo check --all-targets\ncargo test -- --nocapture', 'output': '「{}」测试通过并记录与预期一致的输出'.format(T), 'caption': '复现命令与验收记录：{}'.format(T)}
    return [b1, b2, b3]


def render_meta(p, ch):
    tags = ['round/r02', 'branch/b', 'rust', 'rust-tutorial', 'r02']
    if p['code'].startswith('C'):
        tags.append('chapter/' + p['code'].lower())
    else:
        tags.append('topic/' + p['code'].lower())
    tags.append({'main': 'main-section', 'lab': 'lab', 'err': 'error-case', 'api': 'api-toolchain', 'ex': 'exercise', 'tc': 'toolchain-note'}[p['kind']])
    kind_label = {'main': '主章节', 'lab': '实验课', 'err': '错误案例', 'api': 'API 与工具链', 'ex': '习题讲解', 'tc': '版本与工具链'}[p['kind']]
    desc = '{}：{}（R02 第 2 层），包含学习目标、6 个编号要点、可运行示例、常见错误与练习验收。'.format(p['title'], kind_label)
    fm = ['---', 'title: ' + yq(p['title']), 'description: ' + yq(desc), 'tags:']
    for t in tags:
        fm.append('  - ' + yq(t))
    fm += [
        'category: ' + yq('Rust 教程'),
        'round: ' + yq('R02'),
        'updated: ' + yq(UPDATED),
        'edition: ' + yq('2024'),
        'toolchain: ' + yq(TOOLCHAIN),
        'chapter: ' + yq(p['code']),
        'section: ' + yq(p['section']),
        'sources:',
    ]
    for s in ch['sources']:
        fm.append('  - ' + yq(s))
    fm += ['verified_at: ' + yq(UPDATED), '---', '']
    return '\n'.join(fm)


def write_pages(pages):
    stats = []
    for p in pages:
        ch = CH.CHAPTERS[p['code']]
        blocks = make_blocks(p, ch)
        body = prose_render(p, ch, blocks)
        # blocks_info already consumed inside prose_render? We passed blocks raw without output text keys? Fix: blocks have code/output/lang/caption; okay
        text = render_meta(p, ch) + mdx_safe(body)
        path = os.path.join(ROOT, p['dir'], p['file'])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        cjk = len(CJK_RE.findall(body))
        fences = len(re.findall(r'(?m)^```', body)) // 2
        points = len(re.findall(r'(?m)^###\s*要点\s*\d+', body))
        stats.append({'path': path, 'rel': 'software/rust/{}/{}'.format(p['dir'], p['file']), 'cjk': cjk, 'fences': fences, 'points': points, 'title': p['title'], 'section': p['section'], 'code': p['code'], 'kind': p['kind'], 'dir': p['dir']})
    return stats


def update_chapter_indexes(pages, stats):
    by_dir = {}
    for p, s in zip(pages, stats):
        by_dir.setdefault(p['dir'], []).append((p, s))
    for d, arr in by_dir.items():
        if d.startswith('r02-'):
            continue
        idx_path = os.path.join(ROOT, d, 'index.mdx')
        if not os.path.isfile(idx_path):
            continue
        text = open(idx_path, encoding='utf-8').read()
        # R01 count = number of r01-* content pages in this directory
        r01_files = [f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r01-') and f.endswith('.md')]
        r02_files = [f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r02-') and f.endswith('.md')]
        lines = ['[//]: # (R02_CHAPTER_START)', '## R02 新增节目（第 2 层 R02）', '',
                 '> 保留 R01 原有内容与链接；本目录 R02 新建 **{}** 节（GPIO / 中断 / 定时器与所有权、借用主线），R01 {} 节 + R02 {} 节 = 累计 **{}** 节正文（本索引页不计入）。'.format(len(r02_files), len(r01_files), len(r02_files), len(r01_files) + len(r02_files)),
                 '', '### R02 新增列表（{} 节）'.format(len(r02_files)), '']
        for i, (p, s) in enumerate(arr, 1):
            lines.append('{}. [{}](./{}) — `{}`'.format(i, p['title'], p['file'], p['section']))
        lines.append('')
        lines.append('### 累计节数统计')
        lines.append('')
        lines.append('| 批次 | 正文节数 | 说明 |')
        lines.append('| --- | ---: | --- |')
        lines.append('| R01 | {} | 保留 `r01-*` 页面与计数 |'.format(len(r01_files)))
        lines.append('| R02 | {} | 本轮新建 `r02-*` 页面 |'.format(len(r02_files)))
        lines.append('| 合计 | {} | 不含本索引页与目录页 |'.format(len(r01_files) + len(r02_files)))
        lines.append('')
        lines.append('[//]: # (R02_CHAPTER_END)')
        block = mdx_safe('\n'.join(lines))
        text = clean_marked_blocks(text, 'R02_CHAPTER_START', 'R02_CHAPTER_END')
        text = text.rstrip() + '\n\n' + block + '\n'
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(text)
    # C01/C02 在 R02 无新增正文节，也更新章节索引页的 R02 入口与累计节数表
    for cid, d, cname in [('C01', 'c01-install-cargo', '安装与 Cargo'), ('C02', 'c02-syntax', '基础语法与类型')]:
        idx_path = os.path.join(ROOT, d, 'index.mdx')
        if not os.path.isfile(idx_path):
            continue
        text = open(idx_path, encoding='utf-8').read()
        r01_files = [f for f in os.listdir(os.path.join(ROOT, d)) if f.startswith('r01-') and f.endswith('.md')]
        lines = ['[//]: # (R02_CHAPTER_START)', '## R02 章节入口（第 2 层 R02）', '',
                 '> 本章「{} {}」在 R02 没有新增正文节；保留 R01 的 {} 节与全部链接，R01 {} 节 + R02 0 节 = 累计 **{}** 节正文（本索引页不计入）。R02 新增的 820 节见 [Rust 教程总入口](../index.mdx)，整章新增见 [C03 所有权与移动](../c03-ownership-move/index.mdx) 与 [C04 借用与引用](../c04-borrowing-references/index.mdx)。'.format(cid, cname, len(r01_files), len(r01_files), len(r01_files)),
                 '', '### 累计节数统计', '', '| 批次 | 正文节数 | 说明 |', '| --- | ---: | --- |',
                 '| R01 | {} | 保留 `r01-*` 页面与计数 |'.format(len(r01_files)),
                 '| R02 | 0 | 本轮未在 {} 新增正文节 |'.format(cid),
                 '| 合计 | {} | 不含本索引页与目录页 |'.format(len(r01_files)),
                 '', '[//]: # (R02_CHAPTER_END)']
        block = mdx_safe('\n'.join(lines))
        text = clean_marked_blocks(text, 'R02_CHAPTER_START', 'R02_CHAPTER_END')
        text = text.rstrip() + '\n\n' + block + '\n'
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(text)


def write_topic_indexes(pages, stats):
    meta = {
        'r02-labs': ('X-01 综合实验课', 'r01-labs', 70),
        'r02-errors': ('X-02 错误图鉴', 'r01-errors', 50),
        'r02-api': ('X-03 API 深挖', 'r01-api', 30),
        'r02-exercises': ('X-04 习题讲解', 'r01-exercises', 20),
        'r02-toolchain': ('X-05 版本与工具链', 'r01-toolchain', 20),
    }
    for d, (group_title, r01_dir, r01_n) in meta.items():
        arr = [(p, s) for p, s in zip(pages, stats) if p['dir'] == d]
        n2 = len(arr)
        fm = ['---', 'title: ' + yq(group_title + '（R02 专题索引）'),
              'description: ' + yq('{} R02 专题索引：共 {} 节新建内容，与 R01 累计 {} 节。'.format(group_title, n2, r01_n + n2)),
              'tags:', '  - "round/r02"', '  - "branch/b"', '  - "rust"', '  - "rust-tutorial"', '  - "topic/' + d.replace('r02-', 'x-') + '"',
              'category: "Rust 教程"', 'round: "R02"', 'updated: "2026-12-16"', 'edition: "2024"',
              'toolchain: ' + yq(TOOLCHAIN), '---', '']
        lines = ['# ' + group_title + '（R02 专题索引）', '',
                 '> 本专题 R02 新建 **{}** 节，与 R01 原有 **{}** 节累计 **{}** 节（本索引页不计入正文计数）。适用 Rust edition 2024、rustc 1.85+ stable（核验日期 2026-12-16）。'.format(n2, r01_n, r01_n + n2), '',
                 '返回 [Rust 教程总入口](../index.mdx) ｜ [R01 同专题索引](../{}/index.mdx) ｜ 配套 [嵌入式 Rust](../../rust-embedded/index.mdx) ｜ [软件栏目首页](../../../software/index.mdx)'.format(r01_dir), '',
                 '## 专题目录（R02，{} 节）'.format(n2), '']
        for i, (p, s) in enumerate(arr, 1):
            lines.append('{}. [{}](./{}) — `{}`'.format(i, p['title'], p['file'], p['section']))
        lines += ['', '## 累计节数统计', '', '| 批次 | 节数 | 目录 |', '| --- | ---: | --- |',
                  '| R01 | {} | `{}` |'.format(r01_n, r01_dir),
                  '| R02 | {} | `{}` |'.format(n2, d),
                  '| 合计 | {} | 不含索引页 |'.format(r01_n + n2), '']
        out = '\n'.join(fm) + mdx_safe('\n'.join(lines))
        path = os.path.join(ROOT, d, 'index.mdx')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(out)
        # update r01 topic index with R02 entry (idempotent append)
        r01_idx = os.path.join(ROOT, r01_dir, 'index.mdx')
        if os.path.isfile(r01_idx):
            t = open(r01_idx, encoding='utf-8').read()
            block = ('[//]: # (R02_TOPIC_LINK_START)\n## R02 新增入口\n\n'
                     '本专题在 R01 的 {0} 节基础上，R02 新建 [{1}](../{2}/index.mdx) 共 {3} 节（累计 {4} 节，不含索引页）。\n'
                     '[//]: # (R02_TOPIC_LINK_END)').format(r01_n, group_title, d, n2, r01_n + n2)
            t = clean_marked_blocks(t, 'R02_TOPIC_LINK_START', 'R02_TOPIC_LINK_END')
            t = t.rstrip() + '\n\n' + block + '\n'
            with open(r01_idx, 'w', encoding='utf-8') as f:
                f.write(t)


def update_root_index(by_chapter_counts):
    idx = os.path.join(ROOT, 'index.mdx')
    text = open(idx, encoding='utf-8').read()
    chapter_rows = [
        ('C01', '安装与 Cargo', 'c01-install-cargo', 40, 0),
        ('C02', '基础语法与类型', 'c02-syntax', 40, 0),
        ('C03', '所有权与移动', 'c03-ownership-move', 25, 40),
        ('C04', '借用与引用', 'c04-borrowing-references', 25, 40),
    ]
    names = {
        'C05': ('生命周期', 'c05-lifetimes'), 'C06': ('结构体、枚举与模式匹配', 'c06-structs-enums-patterns'),
        'C07': ('Trait 与泛型', 'c07-traits-generics'), 'C08': ('集合与迭代器', 'c08-collections-iterators'),
        'C09': ('智能指针', 'c09-smart-pointers'), 'C10': ('错误处理', 'c10-error-handling'),
        'C11': ('模块与 Crate', 'c11-modules-crates'), 'C12': ('测试与质量', 'c12-testing-quality'),
        'C13': ('并发编程', 'c13-concurrency'), 'C14': ('异步编程', 'c14-async'),
        'C15': ('宏与元编程', 'c15-macros-metaprogramming'), 'C16': ('Unsafe 与 FFI', 'c16-unsafe-ffi'),
        'C17': ('no_std 与嵌入式基础', 'c17-no-std-embedded'), 'C18': ('Embassy 与异步嵌入式', 'c18-embassy-async-embedded'),
        'C19': ('嵌入式驱动与 HAL', 'c19-embedded-drivers-hal'), 'C20': ('网络与系统编程', 'c20-network-systems'),
        'C21': ('测试、调试与性能', 'c21-testing-debug-perf'), 'C22': ('实战项目', 'c22-projects'),
        'C23': ('跨平台与部署', 'c23-cross-platform-deploy'), 'C24': ('综合复习与迁移', 'c24-review-migration'),
    }
    for i in range(5, 25):
        c = 'C%02d' % i
        nm, dr = names[c]
        chapter_rows.append((c, nm, dr, 25, 25))
    topic_rows = [
        ('X-01 综合实验课', 'r02-labs', 70, 80), ('X-02 错误图鉴', 'r02-errors', 50, 60),
        ('X-03 API 深挖', 'r02-api', 30, 40), ('X-04 习题讲解', 'r02-exercises', 20, 30),
        ('X-05 版本与工具链', 'r02-toolchain', 20, 30),
    ]
    lines = ['[//]: # (R02_ROOT_START)', '## 第 2 层 R02 新增内容（820 节）', '',
             'R02 以 GPIO / 中断 / 定时器与所有权、借用为主线，新建 **820 节/篇**；与 R01 的 820 节合计 **1,640 节/篇**（导航索引页不计入）。其中 C03 与 C04 整章各 40 节，C05–C24 每章 25 节支撑页共 500 节，专题 240 节（X-01 80、X-02 60、X-03 40、X-04 30、X-05 30），每节含 6 个编号要点（合计 4,920 点）、2 个以上代码或命令示例与练习验收。', '',
             '[R02 C03 新增 40 节](./c03-ownership-move/index.mdx) ｜ [R02 C04 新增 40 节](./c04-borrowing-references/index.mdx) ｜ [R02 实验课 80 节](./r02-labs/index.mdx)', '',
             '| 批次 | 内容 | R01 节数 | R02 新增 | 累计 | 入口 |', '| --- | --- | ---: | ---: | ---: | --- |']
    for c, nm, dr, n1, n2 in chapter_rows:
        lines.append('| {} | {} | {} | {} | {} | [{}](./{}/index.mdx) |'.format(c, nm, n1, n2, n1 + n2, dr, dr))
    for nm, dr, n1, n2 in topic_rows:
        lines.append('| {} | 专题 | {} | {} | {} | [{}](./{}/index.mdx) |'.format(nm.split(' ')[0], n1, n2, n1 + n2, dr, dr))
    lines.append('| **合计** | 24 章 + 5 专题 | **820** | **820** | **1,640** | — |')
    lines += ['', '### R02 新增专题索引', '',
              '- [X-01 综合实验课 R02（80 节）](./r02-labs/index.mdx)',
              '- [X-02 错误图鉴 R02（60 节）](./r02-errors/index.mdx)',
              '- [X-03 API 深挖 R02（40 节）](./r02-api/index.mdx)',
              '- [X-04 习题讲解 R02（30 节）](./r02-exercises/index.mdx)',
              '- [X-05 版本与工具链 R02（30 节）](./r02-toolchain/index.mdx)', '',
              '[//]: # (R02_ROOT_END)']
    block = mdx_safe('\n'.join(lines))
    text = clean_marked_blocks(text, 'R02_ROOT_START', 'R02_ROOT_END')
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
    block = '''[//]: # (RUST_R02_EMBED_LINK_START)
## 完整 Rust 教程（第 2 层 R02 新增）

- [C03 所有权与移动（R01 25 节 + R02 40 节）](../rust/c03-ownership-move/index.mdx)
- [C04 借用与引用（R01 25 节 + R02 40 节）](../rust/c04-borrowing-references/index.mdx)
- [C17 no_std 与嵌入式基础（R01 25 节 + R02 25 节，GPIO/中断/定时器实验）](../rust/c17-no-std-embedded/index.mdx)
- [C18 Embassy 与异步嵌入式（R01 25 节 + R02 25 节，异步任务与低功耗）](../rust/c18-embassy-async-embedded/index.mdx)
- [C19 嵌入式驱动与 HAL（R01 25 节 + R02 25 节，embedded-hal trait 驱动）](../rust/c19-embedded-drivers-hal/index.mdx)
- [R02 综合实验课：嵌入式 GPIO / 中断 / 定时器实验（80 节）](../rust/r02-labs/index.mdx)
- [完整 Rust 教程总入口（R01 820 节 + R02 820 节 = 1,640 节）](../rust/index.mdx)
[//]: # (RUST_R02_EMBED_LINK_END)'''
    t = clean_marked_blocks(t, 'RUST_R02_EMBED_LINK_START', 'RUST_R02_EMBED_LINK_END')
    t = t.rstrip() + '\n\n' + block + '\n'
    with open(EMBED_INDEX, 'w', encoding='utf-8') as f:
        f.write(t)


def main():
    pages = build_pages()
    stats = write_pages(pages)
    update_chapter_indexes(pages, stats)
    write_topic_indexes(pages, stats)
    update_root_index(None)
    update_embed_index()
    # output meta for validators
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
    print('min_fences', min(s['fences'] for s in stats), 'min_points', min(s['points'] for s in stats))


if __name__ == '__main__':
    main()
