---
title: "C04 借用与引用结构体方法中的 &self 与 &mut self"
description: "C04 借用与引用 r02-s22：结构体方法中的 &self 与 &mut self：主章节，包含学习目标、6 个编号要点、可运行示例、常见错误与练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c04"
  - "main-section"
category: "Rust 教程"
updated: "2026-12-16"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-16）"
chapter: "C04"
section: "r02-s22"
sources:
  - "The Rust Programming Language: References and Borrowing（doc.rust-lang.org/book/ch04-02-references-and-borrowing.html，核验日期 2026-12-16）"
  - "Rust Reference: References（doc.rust-lang.org/reference/types/pointer.html，核验日期 2026-12-16）"
  - "std::borrow 模块文档（doc.rust-lang.org/std/borrow/index.html，核验日期 2026-12-16）"
verified_at: "2026-12-16"
---
# C04 借用与引用结构体方法中的 &self 与 &mut self

> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-16）｜章节：C04 借用与引用｜类型：主章节｜节号：r02-s22

## 学习目标

- 能把「结构体方法中的 &self 与 &mut self」迁移到一个小练习中，写出可重复执行的验证命令与验收标准。
- 能识别与「结构体方法中的 &self 与 &mut self」相关的三类常见错误信号并给出最小修复步骤。
- 能在本地跑通「结构体方法中的 &self 与 &mut self」的示例，并逐行解释输出或编译器诊断中的关键信息。
- 能说明「结构体方法中的 &self 与 &mut self」在C04 借用与引用中解决的约束问题，并指出一个不适合套用它的场景。
- 能在团队评审中解释「结构体方法中的 &self 与 &mut self」的取舍并记录工具链版本与复现步骤。
- 能对照 edition 2024 与 rustc 1.85 的文档说明核对「结构体方法中的 &self 与 &mut self」的示例写法。
- 本节「结构体方法中的 &self 与 &mut self」按 `主章节` 类型完成学习，验收时记录所用命令与输出摘要。

## 一、核心概念与原理

「结构体方法中的 &self 与 &mut self」属于C04 借用与引用中的主章节内容，核心是把共享与可变借用、NLL、切片解析、内部可变性与迷你日志切片解析器项目落到可观察、可复现的代码行为上。遇到「结构体方法中的 &self 与 &mut self」的报错时，先保留完整错误编号与跨度信息，再缩减到最小复现，避免一次改动多个因素。

### 要点 1：机制模型与触发条件

在「结构体方法中的 &self 与 &mut self」中，先要弄清「机制模型与触发条件」约束的对象与触发时机，再讨论具体写法。把「结构体方法中的 &self 与 &mut self」用于项目之前，应确认自己理解：iter 借用集合、iter_mut 可变借用集合、into_iter 消费集合，循环体内能否再访问原集合取决于适配器选择。把「结构体方法中的 &self 与 &mut self」与共享与可变借用、NLL、切片解析、内部可变性与迷你日志切片解析器项目中的相邻知识点对照，可以更清楚看到适用场景与替代方案。

### 要点 2：类型、所有权与数据布局

学习「结构体方法中的 &self 与 &mut self」的「类型、所有权与数据布局」时，建议先预测结果再运行示例，对照实际输出修正心智模型。与「结构体方法中的 &self 与 &mut self」相关的一条基础事实是：共享引用 &T 实现 Copy，可以同时存在多个读者，但只允许读取且不能超出所有者的存活范围。在「结构体方法中的 &self 与 &mut self」的排错过程中，把失败样例保留为测试或注释，能防止同类问题再次出现。

### 要点 3：执行流程与关键时机

讨论「结构体方法中的 &self 与 &mut self」时，把「执行流程与关键时机」单独拿出来验证，通常比通读整段代码更快定位误解。「结构体方法中的 &self 与 &mut self」之所以这样工作，底层原因在于：切片是连续内存的视图，&str 必须落在 UTF-8 字符边界，越界或切在字符中间都会 panic。因此在C04 借用与引用里处理「结构体方法中的 &self 与 &mut self」时，应把验证步骤写进日常命令而不是依赖记忆。

### 要点 4：API、工具链与落地方式

「结构体方法中的 &self 与 &mut self」涉及的「API、工具链与落地方式」有一个明确边界：超出边界时要么编译失败，要么需要显式改变设计。具体到「结构体方法中的 &self 与 &mut self」，需要记住：临时值通常在语句结束时销毁，把引用指向临时 String 的切片会触发 E0716，需要先绑定到局部变量。把这条原则应用到「结构体方法中的 &self 与 &mut self」的小练习中，可以用最小复现与回归测试固定行为。

### 要点 5：错误信号与诊断线索

「结构体方法中的 &self 与 &mut self」之所以需要关注「错误信号与诊断线索」，是因为它直接影响程序的所有权、借用或调度行为。「结构体方法中的 &self 与 &mut self」依赖的核心规则可以概括为：可变引用 &mut T 在同一时刻只能存在一个，原所有者在此期间不能读写，从而在编译期排除数据竞争。对于「结构体方法中的 &self 与 &mut self」，建议同时记录编译输出与运行结果，方便对比规则变化带来的差异。

### 要点 6：工程验收与迁移实践

「结构体方法中的 &self 与 &mut self」的「工程验收与迁移实践」部分决定了代码能否通过检查以及运行时会出现什么可观察结果。学习「结构体方法中的 &self 与 &mut self」时，先吃透这条规则：结构体不同字段可以同时被借用，编译器按字段计算冲突，但通过返回整体引用的方法会丢失这种精度。在「结构体方法中的 &self 与 &mut self」的代码评审里，可以要求作者说明为什么当前设计满足这条约束。

## 二、可复现示例

### 示例 1：主示例：结构体方法中的 &self 与 &mut self

```rust
// 主题：结构体方法中的 &self 与 &mut self（r02-062）
use std::borrow::Cow;

fn clean062(input: &str) -> Cow<'_, str> {
    if input.contains(' ') {
        Cow::Owned(input.replace(' ', "_"))
    } else {
        Cow::Borrowed(input)
    }
}

fn main() {
    let plain = "r02-062";
    let spaced = "r02-062 raw value";
    let a = clean062(plain);
    let b = clean062(spaced);
    println!("a={} borrowed={} b={} borrowed={}", a, matches!(a, Cow::Borrowed(_)), b, matches!(b, Cow::Borrowed(_)));
}
```

示例 1 为「结构体方法中的 &self 与 &mut self」构造了一个可直接运行的验证场景，先读代码预测输出再执行对照。「结构体方法中的 &self 与 &mut self」预期输出：`a=r02-062 borrowed=true b=r02-062_raw_value borrowed=false`。把这段代码迁移到自己的工程时，请为「结构体方法中的 &self 与 &mut self」补一条断言或单元测试固定当前行为。

### 示例 2：对比示例：验证「结构体方法中的 &self 与 &mut self」的边界与输出

```rust
// 主题：结构体方法中的 &self 与 &mut self（r02-062）
fn main() {
    let mut values = vec![11, 20, 5, 15];
    values.retain(|v| v % 2 == 1);
    values.sort_unstable();
    let missing = values.is_empty();
    println!("tag=r02-062 values={:?} missing={}", values, missing);
}
```

示例 2 把「结构体方法中的 &self 与 &mut self」拆成初始化、核心操作与结果输出三段，逐段修改可以验证不同假设。「结构体方法中的 &self 与 &mut self」预期输出：`tag=r02-062 values=[5, 11, 15] missing=false`。你可以尝试改动「结构体方法中的 &self 与 &mut self」示例中的数值或注释掉一行关键语句，观察编译器与输出如何响应。

### 示例 3：命令行核验与复现：结构体方法中的 &self 与 &mut self

```bash
# 核验 r02-062（edition 2024 / rustc 1.85.0）
rustc --edition 2024 --crate-name check_r02_062 --emit=metadata -
# 建议在 Cargo 工程中执行：cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
```

这段关于「结构体方法中的 &self 与 &mut self」的代码刻意避免外部依赖，方便在任意安装 1.85 工具链的机器上复现。「结构体方法中的 &self 与 &mut self」执行提示：`「结构体方法中的 &self 与 &mut self」的 cargo check 退出码 0，edition 2024 下无错误`。若「结构体方法中的 &self 与 &mut self」示例的实际输出与预期不一致，先核对工具链版本与代码是否完整复制，再逐行缩小差异。

## 三、常见坑与编译错误

1. 围绕「结构体方法中的 &self 与 &mut self」做代码审查时，把这一条列为检查项：同时创建两个 &mut 引用或让 & 与 &mut 的区间重叠，即使运行顺序看似安全也会被拒绝，必要时用断言或类型固化约束。

2. 把「结构体方法中的 &self 与 &mut self」带到项目里之前，确认没有忽略：遍历 Vec 时调用 push 或原地修改元素，触发 E0502 或迭代器失效类错误，这类问题往往在输入变化或规模增大后暴露。

3. 如果「结构体方法中的 &self 与 &mut self」的作业出现异常，先检查是否踩中：函数参数一律写成 String 导致调用方被迫移动所有权，改成 &str 或 &String 更通用，记录完整报错再决定是重构还是显式处理。

4. 「结构体方法中的 &self 与 &mut self」的边界风险包括：返回局部变量内部缓冲区的切片，编译报 cannot return reference to local variable，在示例中刻意复现它能帮助理解编译器或运行时的反馈。

> 调试提示：遇到与「结构体方法中的 &self 与 &mut self」相关的报错时，先保留完整错误编号与触发行号，执行 `cargo check`、`cargo test` 或对应工具命令验证最小复现，再修改代码并补一条回归测试。

## 四、练习与验收

### 练习 1（概念）

概念题：为什么学习「结构体方法中的 &self 与 &mut self」时要同时观察编译输出和运行结果？

参考答案：学习「结构体方法中的 &self 与 &mut self」时编译输出能暴露类型、借用、约束与版本差异，运行结果能验证逻辑与边界，可变引用 &mut T 在同一时刻只能存在一个，原所有者在此期间不能读写，从而在编译期排除数据竞争，两者结合才能区分规则错误与实现错误。

### 练习 2（概念）

概念题：如果要在代码评审中检查与「结构体方法中的 &self 与 &mut self」相关的改动，你会列出哪三条检查项？

参考答案：围绕「结构体方法中的 &self 与 &mut self」第一要确认边界输入与错误分支被显式处理，第二要确认没有用随意克隆、静态生命周期或未说明的 unsafe 掩盖问题，第三要确认有可重复运行的测试或命令验证行为。

### 练习 3（概念）

概念题：判断下列说法是否正确并说明理由——「只要记住语法就能安全使用结构体方法中的 &self 与 &mut self」。

参考答案：该说法不完整，结构体方法中的 &self 与 &mut self 需要结合编译期规则、运行时行为与工具链版本判断，iter 借用集合、iter_mut 可变借用集合、into_iter 消费集合，循环体内能否再访问原集合取决于适配器选择，只背语法容易忽略边界与报错线索。

### 练习 4（编程与调试）

编程与调试任务：围绕「结构体方法中的 &self 与 &mut self」编写一个最小可运行程序，要求包含两个函数或两个模块，对正常输入、边界输入与错误输入分别给出可观察输出，并用断言或测试固定至少三条行为。参考答案与验收标准：为「结构体方法中的 &self 与 &mut self」定义清晰的输入输出类型与错误类型，再实现核心函数与入口，检查正常、边界、错误三类用例均通过，命令输出与说明文档一致。可参考「结构体方法中的 &self 与 &mut self」的事实：iter 借用集合、iter_mut 可变借用集合、into_iter 消费集合，循环体内能否再访问原集合取决于适配器选择。

**自检清单**：(1) 写清「结构体方法中的 &self 与 &mut self」的输入、输出与失败路径并准备最小复现代码；(2) 在本地运行「结构体方法中的 &self 与 &mut self」示例对照预期输出并记录工具链版本与命令；(3) 检查「结构体方法中的 &self 与 &mut self」是否触发常见编译错误或运行时边界并补测试；(4) 确认「结构体方法中的 &self 与 &mut self」没有用隐式克隆、误导性生命周期或未说明的 unsafe 绕过规则；(5) 把「结构体方法中的 &self 与 &mut self」的结论与限制写入实验笔记方便后续复习与团队评审。

## 五、工程复盘与检查

- 完成「结构体方法中的 &self 与 &mut self」的全部练习后尝试删掉一处测试再运行，确认测试确实会在行为被破坏时失败，从而验证验收命令的有效性。
- 遇到「结构体方法中的 &self 与 &mut self」与文档描述不一致时，记录 rustc 版本、目标三元组与最小代码，再对照官方 issue 或变更日志，避免把环境差异误判为语言变化。
- 把「结构体方法中的 &self 与 &mut self」讲给初学者听时，可以先展示错误信息再展示修复，让听众自己指出触发行号与规则依据，这比直接给答案更有效。

## 六、小结与下一节

本节通过机制说明、示例验证与分层练习梳理了「结构体方法中的 &self 与 &mut self」，完成学习目标后应能独立写出并调试相关代码。如果时间允许，把「结构体方法中的 &self 与 &mut self」示例改写成带测试的小模块，再对照下一节主题观察扩展方式。

- [本章目录](./index.mdx) ｜ [上一节：借用冲突实战：遍历时修改集合](./r02-s21-borrow-conflict-iterate-modify.md) ｜ [下一节：字段级借用拆分：同一结构体多字段同时借用](./r02-s23-field-split-borrow.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx)

---

**资料来源与核验**：本节「结构体方法中的 &self 与 &mut self」参考 The Rust Programming Language: References and Borrowing（doc.rust-lang.org/book/ch04-02-references-and-borrowing.html，核验日期 2026-12-16）、Rust Reference: References（doc.rust-lang.org/reference/types/pointer.html，核验日期 2026-12-16）、std::borrow 模块文档（doc.rust-lang.org/std/borrow/index.html，核验日期 2026-12-16）。「结构体方法中的 &self 与 &mut self」的正文版本与命令以核验日期 2026-12-16 的稳定工具链口径为准，涉及具体芯片寄存器、引脚与时钟配置时请同时核对对应数据手册与板卡原理图。

---

**上一篇**：[C04 借用与引用借用冲突实战：遍历时修改集合](./r02-s21-borrow-conflict-iterate-modify.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C04 借用与引用字段级借用拆分：同一结构体多字段同时借用](./r02-s23-field-split-borrow.md)
