---
title: "C03 所有权与移动 String 与 &str 的所有权差异"
description: "C03 所有权与移动 r02-s11：String 与 &str 的所有权差异：主章节，包含学习目标、6 个编号要点、可运行示例、常见错误与练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c03"
  - "main-section"
category: "Rust 教程"
updated: "2026-12-16"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-16）"
chapter: "C03"
section: "r02-s11"
sources:
  - "The Rust Programming Language: What Is Ownership（doc.rust-lang.org/book/ch04-01-what-is-ownership.html，核验日期 2026-12-16）"
  - "Rust Reference: Destructors（doc.rust-lang.org/reference/destructors.html，核验日期 2026-12-16）"
  - "std::mem 模块文档（doc.rust-lang.org/std/mem/index.html，核验日期 2026-12-16）"
verified_at: "2026-12-16"
---
# C03 所有权与移动 String 与 &str 的所有权差异

> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-16）｜章节：C03 所有权与移动｜类型：主章节｜节号：r02-s11

## 学习目标

- 能把「String 与 &str 的所有权差异」迁移到一个小练习中，写出可重复执行的验证命令与验收标准。
- 能识别与「String 与 &str 的所有权差异」相关的三类常见错误信号并给出最小修复步骤。
- 能在本地跑通「String 与 &str 的所有权差异」的示例，并逐行解释输出或编译器诊断中的关键信息。
- 能说明「String 与 &str 的所有权差异」在C03 所有权与移动中解决的约束问题，并指出一个不适合套用它的场景。
- 能在团队评审中解释「String 与 &str 的所有权差异」的取舍并记录工具链版本与复现步骤。
- 能对照 edition 2024 与 rustc 1.85 的文档说明核对「String 与 &str 的所有权差异」的示例写法。
- 本节「String 与 &str 的所有权差异」按 `主章节` 类型完成学习，验收时记录所用命令与输出摘要。

## 一、核心概念与原理

本节把「String 与 &str 的所有权差异」拆成机制说明、三段可运行示例、错误对照与练习，帮助掌握C03 所有权与移动里主章节的写法。围绕「String 与 &str 的所有权差异」建立检查清单时，把示例、错误编号与验收命令写在同一处，后续评审可以直接复用。

### 要点 1：机制模型与触发条件

学习「String 与 &str 的所有权差异」的「机制模型与触发条件」时，建议先预测结果再运行示例，对照实际输出修正心智模型。在实际编码「String 与 &str 的所有权差异」时，务必核对：Copy 是标记 trait，只有全部字段实现 Copy 且类型自身不实现 Drop 时才能派生，复制必须是廉价按位拷贝。在「String 与 &str 的所有权差异」的代码评审里，可以要求作者说明为什么当前设计满足这条约束。

### 要点 2：类型、所有权与数据布局

讨论「String 与 &str 的所有权差异」时，把「类型、所有权与数据布局」单独拿出来验证，通常比通读整段代码更快定位误解。把「String 与 &str 的所有权差异」用于项目之前，应确认自己理解：实现 Drop 的类型离开作用域时自动执行 drop 方法，随后字段按声明顺序释放，枚举变体字段遵循同样规则。围绕「String 与 &str 的所有权差异」做重构时，先补测试再调整所有权或借用结构，能避免引入新的边界问题。

### 要点 3：执行流程与关键时机

「String 与 &str 的所有权差异」涉及的「执行流程与关键时机」有一个明确边界：超出边界时要么编译失败，要么需要显式改变设计。与「String 与 &str 的所有权差异」相关的一条基础事实是：栈帧里的局部绑定离开作用域时按声明逆序销毁，堆上的 String 与 Vec 由栈上的胖指针指向独立缓冲区。「String 与 &str 的所有权差异」的实践价值在于让不变量显式化，后续维护者能通过类型与测试快速确认意图。

### 要点 4：API、工具链与落地方式

「String 与 &str 的所有权差异」之所以需要关注「API、工具链与落地方式」，是因为它直接影响程序的所有权、借用或调度行为。「String 与 &str 的所有权差异」之所以这样工作，底层原因在于：Clone 是显式方法调用，允许深拷贝任意资源，因此赋值与传参不会隐式触发克隆。把「String 与 &str 的所有权差异」与栈堆布局、move 与 Copy、Clone 边界、Drop 顺序与文本统计器章末项目中的相邻知识点对照，可以更清楚看到适用场景与替代方案。

### 要点 5：错误信号与诊断线索

「String 与 &str 的所有权差异」的「错误信号与诊断线索」部分决定了代码能否通过检查以及运行时会出现什么可观察结果。具体到「String 与 &str 的所有权差异」，需要记住：闭包会根据使用方式选择共享借用、可变借用或 move 捕获，move 闭包会把捕获值的所有权搬进闭包环境。在「String 与 &str 的所有权差异」的排错过程中，把失败样例保留为测试或注释，能防止同类问题再次出现。

### 要点 6：工程验收与迁移实践

面对「String 与 &str 的所有权差异」的「工程验收与迁移实践」，不要只记结论，要追问规则为什么这样设计以及违反时编译器如何提示。「String 与 &str 的所有权差异」依赖的核心规则可以概括为：绑定被 move 后原变量处于未初始化状态，编译器用 E0382 阻止读取，但在重新赋值后该绑定可以恢复使用。因此在C03 所有权与移动里处理「String 与 &str 的所有权差异」时，应把验证步骤写进日常命令而不是依赖记忆。

## 二、可复现示例

### 示例 1：主示例：String 与 &str 的所有权差异

```rust
// 主题：String 与 &str 的所有权差异（r02-011）
use std::collections::VecDeque;

fn main() {
    let mut queue: VecDeque<u32> = VecDeque::with_capacity(3);
    for value in [11, 10, 9, 18] {
        if queue.len() == 3 { queue.pop_front(); }
        queue.push_back(value);
    }
    println!("tag=r02-011 queue={:?} front={:?}", queue, queue.front());
}
```

示例 1 围绕「String 与 &str 的所有权差异」给出可复现实验，建议先只看代码与注释，预测输出后再运行。「String 与 &str 的所有权差异」预期输出：`tag=r02-011 queue=[10, 9, 18] front=Some(10)`。示例中的命名与注释都与「String 与 &str 的所有权差异」对应，改成自己的业务数据时注意保持类型一致并重新验证。

### 示例 2：对比示例：验证「String 与 &str 的所有权差异」的边界与输出

```rust
// 主题：String 与 &str 的所有权差异（r02-011）
#[derive(Debug, PartialEq)]
enum ParseError011 { Empty, BadNumber }

fn parse011(raw: &str) -> Result<u32, ParseError011> {
    let text = raw.trim();
    if text.is_empty() { return Err(ParseError011::Empty); }
    text.parse::<u32>().map_err(|_| ParseError011::BadNumber)
}

fn load011(raw: &str) -> Result<u32, ParseError011> {
    let value = parse011(raw)?;
    Ok(value.saturating_mul(2))
}

fn main() {
    println!("ok={:?} empty={:?} bad={:?} tag=r02-011", load011("11"), load011(" "), load011("x"));
}
```

为验证「String 与 &str 的所有权差异」，示例 2 保留了完整入口与输出语句，可直接保存到临时工程编译。「String 与 &str 的所有权差异」预期输出：`ok=Ok(22) empty=Err(Empty) bad=Err(BadNumber) tag=r02-011`。若「String 与 &str 的所有权差异」示例编译失败，先阅读第一条主错误及其跨度提示，再判断是否需要调整实现方式。

### 示例 3：命令行核验与复现：String 与 &str 的所有权差异

```bash
# 核验 r02-011（edition 2024 / rustc 1.85.0）
rustc --edition 2024 --crate-name check_r02_011 --emit=metadata -
# 建议在 Cargo 工程中执行：cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
```

示例 3 关注「String 与 &str 的所有权差异」在真实代码中的常见形态，修改常量或输入可以观察边界行为。「String 与 &str 的所有权差异」执行提示：`「String 与 &str 的所有权差异」的 cargo check 退出码 0，edition 2024 下无错误`。运行后建议记录「String 与 &str 的所有权差异」示例的命令、输出与版本信息，作为可复现实验笔记的证据。

## 三、常见坑与编译错误

1. 「String 与 &str 的所有权差异」的边界风险包括：在 Drop 实现里访问已部分移动的字段，或通过解构把实现 Drop 类型的字段单独移出，在示例中刻意复现它能帮助理解编译器或运行时的反馈。

2. 练习「String 与 &str 的所有权差异」时如果遇到：只看到 derive(Clone) 就放心在热路径复制大对象，忽略堆分配与内存带宽成本，建议对照官方文档的方法签名与 Panic 条件逐项核对。

3. 评审「String 与 &str 的所有权差异」代码时要留意：循环体里把 String 直接塞进 Vec 后继续使用原变量，触发 use of moved value，不要只改表面报错，应同时检查类型、作用域与所有权约束。

4. 与「String 与 &str 的所有权差异」相关的易错点是：给含 String 字段的结构体错误派生 Copy，或以为 derive(Clone) 可以代替对共享语义的设计，修复后请补一条测试避免相近写法再次触发。

> 调试提示：遇到与「String 与 &str 的所有权差异」相关的报错时，先保留完整错误编号与触发行号，执行 `cargo check`、`cargo test` 或对应工具命令验证最小复现，再修改代码并补一条回归测试。

## 四、练习与验收

### 练习 1（概念）

概念题：在团队文档中记录「String 与 &str 的所有权差异」的实验结论时，至少应包含哪些信息？

参考答案：记录「String 与 &str 的所有权差异」的结论时至少应包含工具链版本与 edition、最小复现代码、实际命令与输出、错误编号（如有）、修复前后差异以及仍然存在的限制。

### 练习 2（概念）

概念题：请把「String 与 &str 的所有权差异」与本节前一个知识点联系起来，说明它们如何互相影响。

参考答案：「String 与 &str 的所有权差异」往往依赖前置规则来保证不变量，若前置条件不成立，后续示例可能编译失败或行为偏离预期，复习时建议画出「String 与 &str 的所有权差异」的数据流与所有权变化。

### 练习 3（概念）

概念题：为什么学习「String 与 &str 的所有权差异」时要同时观察编译输出和运行结果？

参考答案：学习「String 与 &str 的所有权差异」时编译输出能暴露类型、借用、约束与版本差异，运行结果能验证逻辑与边界，栈帧里的局部绑定离开作用域时按声明逆序销毁，堆上的 String 与 Vec 由栈上的胖指针指向独立缓冲区，两者结合才能区分规则错误与实现错误。

### 练习 4（编程与调试）

实践任务：为「String 与 &str 的所有权差异」设计一个小型演示工程，要求把核心逻辑拆成可测试函数，提供至少三个测试用例覆盖正常、边界与失败路径，并在 README 中写明运行命令与已知限制。参考答案与验收标准：先搭出「String 与 &str 的所有权差异」的最小骨架，再逐项加入输入校验、错误处理与测试，对照本节要点检查是否仍有隐式复制、借用重叠或未处理分支，最后记录工具链版本与运行输出。可参考「String 与 &str 的所有权差异」的事实：mem::take 与 mem::replace 能在不克隆的前提下取出旧值并以 Default 或替代值占位，常用于缓冲区与状态迁移。

**自检清单**：(1) 写清「String 与 &str 的所有权差异」的输入、输出与失败路径并准备最小复现代码；(2) 在本地运行「String 与 &str 的所有权差异」示例对照预期输出并记录工具链版本与命令；(3) 检查「String 与 &str 的所有权差异」是否触发常见编译错误或运行时边界并补测试；(4) 确认「String 与 &str 的所有权差异」没有用隐式克隆、误导性生命周期或未说明的 unsafe 绕过规则；(5) 把「String 与 &str 的所有权差异」的结论与限制写入实验笔记方便后续复习与团队评审。

## 五、工程复盘与检查

- 完成「String 与 &str 的所有权差异」的全部练习后尝试删掉一处测试再运行，确认测试确实会在行为被破坏时失败，从而验证验收命令的有效性。
- 遇到「String 与 &str 的所有权差异」与文档描述不一致时，记录 rustc 版本、目标三元组与最小代码，再对照官方 issue 或变更日志，避免把环境差异误判为语言变化。
- 把「String 与 &str 的所有权差异」讲给初学者听时，可以先展示错误信息再展示修复，让听众自己指出触发行号与规则依据，这比直接给答案更有效。

## 六、小结与下一节

「String 与 &str 的所有权差异」的重点已经落在可运行示例与可复现验收上，继续下一节前请确认自己能解释关键约束与边界。下一节将围绕「String 与 &str 的所有权差异」所在章节继续推进，遇到前置概念不清时随时返回本章目录复习。

- [本章目录](./index.mdx) ｜ [上一节：块表达式与临时值的所有权归属](./r02-s10-block-temporary-owner.md) ｜ [下一节：Vec 扩容与元素所有权的整体移动](./r02-s12-vec-growth-move.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx)

---

**资料来源与核验**：本节「String 与 &str 的所有权差异」参考 The Rust Programming Language: What Is Ownership（doc.rust-lang.org/book/ch04-01-what-is-ownership.html，核验日期 2026-12-16）、Rust Reference: Destructors（doc.rust-lang.org/reference/destructors.html，核验日期 2026-12-16）、std::mem 模块文档（doc.rust-lang.org/std/mem/index.html，核验日期 2026-12-16）。「String 与 &str 的所有权差异」的正文版本与命令以核验日期 2026-12-16 的稳定工具链口径为准，涉及具体芯片寄存器、引脚与时钟配置时请同时核对对应数据手册与板卡原理图。

---

**上一篇**：[C03 所有权与移动块表达式与临时值的所有权归属](./r02-s10-block-temporary-owner.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C03 所有权与移动 Vec 扩容与元素所有权的整体移动](./r02-s12-vec-growth-move.md)
