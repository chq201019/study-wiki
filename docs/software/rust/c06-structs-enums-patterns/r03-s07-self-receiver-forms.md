---
title: "C06 结构体、枚举与模式匹配 self、&self 与 &mut self 的接收者选择"
description: "C06 结构体、枚举与模式匹配 r03-s07：self、&self 与 &mut self 的接收者选择：self、&self 与 &mut self 的接收者选择（通信总线与工程化主线），包含学习目标、6 个编号要点、可运行示例、常见错误与练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c06"
  - "main-section"
  - "topic/struct-enum"
category: "Rust 教程"
updated: "2026-12-16"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-16）"
chapter: "C06"
section: "r03-s07"
sources:
  - "The Rust Programming Language（doc.rust-lang.org/book）：Using Structs to Structure Related Data（ch05-00-structs.html，核验日期 2026-12-16）"
  - "The Rust Programming Language（doc.rust-lang.org/book）：Enums and Pattern Matching（ch06-00-enums.html，核验日期 2026-12-16）"
  - "Rust Reference（doc.rust-lang.org/reference）：Patterns（patterns.html，核验日期 2026-12-16）"
verified_at: "2026-12-16"
---
# C06 结构体、枚举与模式匹配 self、&self 与 &mut self 的接收者选择

> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-16）｜章节：C06 结构体、枚举与模式匹配｜类型：主章节｜节号：r03-s07

## 学习目标

- 能设计一个包含正常、边界与失败路径的「self、&self 与 &mut self 的接收者选择」小实验并记录结果。
- 能把「self、&self 与 &mut self 的接收者选择」的规则整理成三条检查项，用于评审同伴提交的 Rust 代码。
- 能识别「self、&self 与 &mut self 的接收者选择」中哪些约束由类型系统保证，哪些仍需运行时测试兜底。
- 能说明「self、&self 与 &mut self 的接收者选择」在嵌入式目标与桌面主机上的验证差异，并列出需要核对的硬件前提。
- 能从「self、&self 与 &mut self 的接收者选择」的示例输出反推程序行为，发现其中隐藏的边界假设。
- 完成本节「self、&self 与 &mut self 的接收者选择」的实验记录（r03-s07），至少包含复现命令、实际输出与版本信息。

## 一、核心概念与原理

「self、&self 与 &mut self 的接收者选择」看似是一个局部技巧，实际上牵动方法接收者、带数据枚举、match 穷尽性、guards 与 @ 绑定、命令解析与状态机项目中的类型关系与错误处理策略。把「self、&self 与 &mut self 的接收者选择」放回真实工程，它解决的是方法接收者、带数据枚举、match 穷尽性、guards 与 @ 绑定、命令解析与状态机项目里一个高频出现的具体问题。这一节用「self、&self 与 &mut self 的接收者选择」作为切入口，带领读者在C06 结构体、枚举与模式匹配中练习从规则到代码再到验证的完整闭环。围绕「self、&self 与 &mut self 的接收者选择」做笔记，把最小复现、实际命令、预期输出与诊断原文放在同一段，复习效率最高。如果要把「self、&self 与 &mut self 的接收者选择」讲给同伴听，准备一个正常样例、一个失败变体和一个修复版本就足够。

### 阅读本节前的前置检查：self、&self 与 &mut self 的接收者选择

### 要点 1：self、&self 与 &mut self 的接收者选择的常见误区

「self、&self 与 &mut self 的接收者选择的常见误区」的核心问题可以压缩成一句话：在「self、&self 与 &mut self 的接收者选择」中谁拥有数据、谁只能观察、谁负责清理。在「self、&self 与 &mut self 的接收者选择」的实验记录里，应把这条依据写清楚：结构体更新语法用剩余字段填充新实例，但部分移动或实现 Drop 的类型不能使用整结构体更新。在「self、&self 与 &mut self 的接收者选择」的排错过程中，把失败样例保留为测试或注释，能防止同类问题再次出现。「self、&self 与 &mut self 的接收者选择」的示例经过整理后可以直接放进实验报告，但请同时记录工具链版本。

### 要点 2：self、&self 与 &mut self 的接收者选择的抽象层次

要验证「self、&self 与 &mut self 的接收者选择」的「self、&self 与 &mut self 的接收者选择的抽象层次」，最直接的办法是构造最小反例并记录编译器或运行时的反馈。「self、&self 与 &mut self 的接收者选择」不是孤立技巧，它遵循这样的规则：if let 与 while let 只处理单一模式，链式 if let 适合顺序校验多个可选值，遇到不匹配时会直接跳过分支。完成「self、&self 与 &mut self 的接收者选择」的示例后，尝试删掉一处关键语句再编译，观察诊断如何变化。在「self、&self 与 &mut self 的接收者选择」的验收步骤中保留一条失败用例，能证明校验逻辑确实在起作用。

### 要点 3：self、&self 与 &mut self 的接收者选择的错误建模

「self、&self 与 &mut self 的接收者选择的错误建模」与本章后续内容相连，掌握「self、&self 与 &mut self 的接收者选择」的这一面能为更复杂的工程问题铺路。对「self、&self 与 &mut self 的接收者选择」的边界测试，应以这条事实为基准：方法接收者写成 self 会消耗值，写成 &self 共享借用，写成 &mut self 独占借用，调用后原值是否可用由接收者决定。把「self、&self 与 &mut self 的接收者选择」的实现拆成输入校验、核心逻辑与输出三层，测试会更容易写。「self、&self 与 &mut self 的接收者选择」相关的编译输出与运行日志应成对保存，方便对比规则与行为的差异。

### 要点 4：self、&self 与 &mut self 的接收者选择的规则边界

理解「self、&self 与 &mut self 的接收者选择」的「self、&self 与 &mut self 的接收者选择的规则边界」，先要明确它约束的对象、发生的时机以及违反后的表现。把「self、&self 与 &mut self 的接收者选择」教给别人时，先解释这条事实最省力：模式匹配支持解构结构体、元组、枚举与切片，@ 绑定同时保留整体与子模式，守卫为分支追加布尔条件。在「self、&self 与 &mut self 的接收者选择」的验收里，除了看输出值，还要检查错误分支是否返回了可识别的错误信息。复习「self、&self 与 &mut self 的接收者选择」时尝试不看示例重写核心函数，再运行测试确认行为一致。

### 要点 5：self、&self 与 &mut self 的接收者选择的测试切口

从「self、&self 与 &mut self 的接收者选择的测试切口」切入「self、&self 与 &mut self 的接收者选择」，可以把语言规则、编译器反馈与工程实践串成同一条推理链。具体到「self、&self 与 &mut self 的接收者选择」，需要记住：元组结构体与单元结构体在零运行时开销下区分单位与状态，newtype 可防止引脚号、通道号与毫秒数互相混用。「self、&self 与 &mut self 的接收者选择」的结论应能在另一台安装相同工具链的机器上复现，命令与版本都要写进笔记。把「self、&self 与 &mut self 的接收者选择」与本章下一节的概念连接起来，可以帮助形成完整的知识路径。

### 要点 6：self、&self 与 &mut self 的接收者选择的边界输入

讨论「self、&self 与 &mut self 的接收者选择」时把「self、&self 与 &mut self 的接收者选择的边界输入」单独拿出来做实验，比通读整段代码更容易发现理解偏差。把「self、&self 与 &mut self 的接收者选择」落到类型与规则层面，关键是理解：枚举判别值可通过 std::mem::discriminant 比较，matches感叹号宏适合把模式判断压缩成布尔表达式。如果「self、&self 与 &mut self 的接收者选择」用于嵌入式或并发场景，请另外标注目标平台与内存序假设。「self、&self 与 &mut self 的接收者选择」在小数据量下通过不代表规模扩大后仍安全，必要时补充压力与边界测试。

## 二、可复现示例

### 示例 1：self、&self 与 &mut self 的接收者选择 · 主机程序

```rust
// 主题：self、&self 与 &mut self 的接收者选择（r03-047 示例 · edition 2024 · rustc 1.85）
use std::mem::discriminant;

#[derive(Debug, Clone, Copy, PartialEq)]
enum Evt047 {
    Press(u32),
    Release,
    Tick,
}

fn main() {
    let evt = Evt047::Press(8);
    let is_press = matches!(evt, Evt047::Press(_));
    let same_variant = discriminant(&evt) == discriminant(&Evt047::Release);
    let code = match evt {
        Evt047::Press(n) => n as i32,
        Evt047::Release => -1,
        Evt047::Tick => 0,
    };
    println!("tag=r03-047 press={} same={} code={}", is_press, same_variant, code);
}
```

围绕「self、&self 与 &mut self 的接收者选择」的可复现实验在示例 1 中给出，先只看注释与类型，再执行。「self、&self 与 &mut self 的接收者选择」的验收输出为：`tag=r03-047 press=true same=false code=8`。

### 示例 2：self、&self 与 &mut self 的接收者选择 · 主机程序

```rust
// 主题：self、&self 与 &mut self 的接收者选择（r03-047 示例 · edition 2024 · rustc 1.85）
fn classify047(n: u32) -> &'static str {
    match n {
        0 => "zero",
        x @ 1..=9 => if x % 2 == 0 { "small-even" } else { "small-odd" },
        x if x >= 1000 => "large",
        x if x % 2 == 0 => "even",
        _ => "odd",
    }
}

fn main() {
    println!("tag=r03-047 a={} b={}", classify047(8), classify047(7));
}
```

示例 2 聚焦「self、&self 与 &mut self 的接收者选择」在主机侧的行为模型，目标板相关步骤另见后续说明。执行「self、&self 与 &mut self 的接收者选择」示例，预期输出：`tag=r03-047 a=small-even b=small-odd`。

### 示例 3：self、&self 与 &mut self 的接收者选择 · 命令核验

```bash
# 核验命令（r03-047 · self、&self 与 &mut self 的接收者选择 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo check --all-targets
cargo test --all-targets
```

示例 3 在「self、&self 与 &mut self 的接收者选择」中加入确定性数值，避免随机性影响对规则的判断。「self、&self 与 &mut self 的接收者选择」的操作记录：复现与回归命令，按顺序执行并保存输出。

## 三、常见坑与编译错误

#### 诊断路径：从 self、&self 与 &mut self 的接收者选择的报错出发

1. 「self、&self 与 &mut self 的接收者选择」的调试经验表明：match 用下划线通配符吞掉所有未列出的变体，后续新增状态时行为静默错误而编译器不提醒先缩小复现范围，再判断是规则误用还是逻辑错误。

2. 在处理「self、&self 与 &mut self 的接收者选择」时，请特别警惕：结构体已部分移动后仍尝试整体使用或使用字段更新语法，触发借用检查错误修改后重跑同一组命令确认现象消失。

3. 「self、&self 与 &mut self 的接收者选择」上手阶段容易踩到：给含 String 或 Vec 字段的类型派生 Copy，或只凭 derive 默认相等与哈希语义而不检查业务定义把失败样例与修复差异一起记入笔记更有效。

4. 对「self、&self 与 &mut self 的接收者选择」做回归检查时，关注这一条：在 let else 分支写普通表达式而不发散，导致编译错误，或过度使用嵌套 if let 破坏可读性避免在重构中重新引入。

> 调试提示：遇到与「self、&self 与 &mut self 的接收者选择」相关的报错时，先保留完整错误编号与触发行号，执行 `cargo check` 或对应工具命令验证最小复现，再修改代码并补一条回归测试。

## 四、练习与验收

### 评分提示：self、&self 与 &mut self 的接收者选择的验收关注点

批改「self、&self 与 &mut self 的接收者选择」相关练习时，重点查看结论是否有规则依据、示例是否可以复跑、错误分支是否有测试覆盖。「self、&self 与 &mut self 的接收者选择」的作答应能区分编译期约束与运行期行为，避免只给出口头结论。

### 练习 1（概念）：self、&self 与 &mut self 的接收者选择

概念题：把「self、&self 与 &mut self 的接收者选择」与本节的第一个要点联系起来，说明它们如何互相影响。

参考答案：围绕「self、&self 与 &mut self 的接收者选择」，先说明规则约束的对象与触发条件，再给出适用场景与一个反例，最后落到可验证的命令或测试。作答「self、&self 与 &mut self 的接收者选择」时请把关键结论压缩成三句话，并附一条可以复跑的命令。

### 练习 2（概念）：self、&self 与 &mut self 的接收者选择

概念题：在团队文档中记录「self、&self 与 &mut self 的接收者选择」的实验结论时，至少应包含哪些信息？

参考答案：该说法不完整，掌握「self、&self 与 &mut self 的接收者选择」需要同时理解编译期规则、运行期行为与工具链版本，if let 与 while let 只处理单一模式，链式 if let 适合顺序校验多个可选值，遇到不匹配时会直接跳过分支。针对「self、&self 与 &mut self 的接收者选择」的答案建议同时给出适用前提与一个反例，便于同伴核对。

### 练习 3（概念）：self、&self 与 &mut self 的接收者选择

概念题：说明「self、&self 与 &mut self 的接收者选择」在桌面主机与嵌入式目标上的验证差异主要体现在哪里。

参考答案：检查「self、&self 与 &mut self 的接收者选择」的改动时至少确认三点：边界输入被覆盖、错误分支显式处理、没有用盲目克隆或未说明的 unsafe 掩盖问题。记录「self、&self 与 &mut self 的接收者选择」的结论时注明所用工具链与版本，避免环境差异造成误解。

### 练习 4（编程与调试）：self、&self 与 &mut self 的接收者选择的落地任务

编程与调试任务：围绕「self、&self 与 &mut self 的接收者选择」写一个最小可运行程序，包含两个函数或两个模块，对正常、边界与错误输入分别给出可观察输出，并用断言固定至少三条行为。

评分要点：围绕「self、&self 与 &mut self 的接收者选择」检查正确性（给定用例通过）、边界处理（空输入或异常值不崩溃）、错误建模（错误可区分）、测试覆盖（至少三条断言）与说明文档（命令可复跑）。

**自检清单**：(1) 把「self、&self 与 &mut self 的接收者选择」的结论、命令与工具链版本写入实验笔记；(2) 用「self、&self 与 &mut self 的接收者选择」的边界输入复跑一次并记录与正常路径的差异；(3) 确认「self、&self 与 &mut self 的接收者选择」的主机验证与目标板验证边界标注清楚；(4) 针对「self、&self 与 &mut self 的接收者选择」列出至少一个不适用场景并在评审中说明；(5) 检查「self、&self 与 &mut self 的接收者选择」示例的输出是否稳定、无随机或时间依赖。

完成「self、&self 与 &mut self 的接收者选择」练习后，请对照预期输出检查自己的实现差异，并把失败输入与修复过程写入实验记录。「self、&self 与 &mut self 的接收者选择」的结论只有能在他人的环境复跑，才算真正掌握。

## 五、工程复盘与检查

复盘「self、&self 与 &mut self 的接收者选择」时，先把本节要点与实际代码逐条对应，再检查是否遗漏了错误路径与边界输入。把「self、&self 与 &mut self 的接收者选择」的检查结论写进评审模板，可让后续改动直接复用本节经验。

### 实践建议：把 self、&self 与 &mut self 的接收者选择落到项目

- 把「self、&self 与 &mut self 的接收者选择」写进团队知识库时，附上最小复现、诊断原文、修复前后差异与所用 edition。
- 检查「self、&self 与 &mut self 的接收者选择」的工程改动时，可让同伴只读测试和示例来判断意图，无法复现预期输出说明约束尚未被测试固定。
- 把「self、&self 与 &mut self 的接收者选择」迁移到自己的项目前，先确认输入规模、目标平台与依赖版本三项前提。
- 针对「self、&self 与 &mut self 的接收者选择」做性能或体积评估时，先在 release 配置下记录基线，再逐项比较分配、耗时或符号大小。

## 六、小结与下一节

### 继续深入：self、&self 与 &mut self 的接收者选择的延伸问题

想把「self、&self 与 &mut self 的接收者选择」学得更扎实，可以继续追问它在更大项目中的边界、性能与错误处理方式。把「self、&self 与 &mut self 的接收者选择」的结论与下一节主题联系起来，能够形成更完整的知识网络。

本节通过规则拆解、示例验证与分层练习梳理了「self、&self 与 &mut self 的接收者选择」，完成学习目标后应能独立写出并调试相关代码。把「self、&self 与 &mut self 的接收者选择」与相邻章节知识点联系起来，尝试画出输入、处理与输出的简单关系图。

- [本章目录](./index.mdx) ｜ [上一节：方法与关联函数的职责划分](./r03-s06-methods-associated-fn.md) ｜ [下一节：构造器与字段校验失败返回 Result](./r03-s08-constructor-validation.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)

---

**资料来源与核验**：本节「self、&self 与 &mut self 的接收者选择」参考 The Rust Programming Language（doc.rust-lang.org/book）：Using Structs to Structure Related Data（ch05-00-structs.html（核验日期 2026-12-16））、The Rust Programming Language（doc.rust-lang.org/book）：Enums and Pattern Matching（ch06-00-enums.html（核验日期 2026-12-16））、Rust Reference（doc.rust-lang.org/reference）：Patterns（patterns.html（核验日期 2026-12-16））。「self、&self 与 &mut self 的接收者选择」的正文版本与命令以核验日期 2026-12-16 的稳定工具链口径为准，涉及具体芯片寄存器、引脚与时钟配置时请同时核对对应数据手册与板卡原理图。

---

**上一篇**：[C06 结构体、枚举与模式匹配方法与关联函数的职责划分](./r03-s06-methods-associated-fn.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C06 结构体、枚举与模式匹配构造器与字段校验失败返回 Result](./r03-s08-constructor-validation.md)
