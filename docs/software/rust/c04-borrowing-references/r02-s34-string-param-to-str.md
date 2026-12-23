---
title: "C04 借用与引用重构练习：把 String 参数改为 &str"
description: "C04 借用与引用 r02-s34：重构练习：把 String 参数改为 &str：主章节，包含学习目标、6 个编号要点、可运行示例、常见错误与练习验收。"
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
section: "r02-s34"
sources:
  - "The Rust Programming Language: References and Borrowing（doc.rust-lang.org/book/ch04-02-references-and-borrowing.html，核验日期 2026-12-16）"
  - "Rust Reference: References（doc.rust-lang.org/reference/types/pointer.html，核验日期 2026-12-16）"
  - "std::borrow 模块文档（doc.rust-lang.org/std/borrow/index.html，核验日期 2026-12-16）"
verified_at: "2026-12-16"
---
# C04 借用与引用重构练习：把 String 参数改为 &str

> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-16）｜章节：C04 借用与引用｜类型：主章节｜节号：r02-s34

## 学习目标

- 能区分「重构练习：把 String 参数改为 &str」在主机测试与目标板验证时的边界与已知假设。
- 能把「重构练习：把 String 参数改为 &str」迁移到一个小练习中，写出可重复执行的验证命令与验收标准。
- 能识别与「重构练习：把 String 参数改为 &str」相关的三类常见错误信号并给出最小修复步骤。
- 能在本地跑通「重构练习：把 String 参数改为 &str」的示例，并逐行解释输出或编译器诊断中的关键信息。
- 能说明「重构练习：把 String 参数改为 &str」在C04 借用与引用中解决的约束问题，并指出一个不适合套用它的场景。
- 能在团队评审中解释「重构练习：把 String 参数改为 &str」的取舍并记录工具链版本与复现步骤。
- 本节「重构练习：把 String 参数改为 &str」按 `主章节` 类型完成学习，验收时记录所用命令与输出摘要。

## 一、核心概念与原理

本节把「重构练习：把 String 参数改为 &str」拆成机制说明、三段可运行示例、错误对照与练习，帮助掌握C04 借用与引用里主章节的写法。在「重构练习：把 String 参数改为 &str」的实验记录里写明目标三元组与工具链版本，主机结果只能证明逻辑，涉及外设与时序仍需上板核对。

### 要点 1：机制模型与触发条件

学习「重构练习：把 String 参数改为 &str」的「机制模型与触发条件」时，建议先预测结果再运行示例，对照实际输出修正心智模型。在实际编码「重构练习：把 String 参数改为 &str」时，务必核对：临时值通常在语句结束时销毁，把引用指向临时 String 的切片会触发 E0716，需要先绑定到局部变量。在「重构练习：把 String 参数改为 &str」的代码评审里，可以要求作者说明为什么当前设计满足这条约束。

### 要点 2：类型、所有权与数据布局

讨论「重构练习：把 String 参数改为 &str」时，把「类型、所有权与数据布局」单独拿出来验证，通常比通读整段代码更快定位误解。把「重构练习：把 String 参数改为 &str」用于项目之前，应确认自己理解：可变引用 &mut T 在同一时刻只能存在一个，原所有者在此期间不能读写，从而在编译期排除数据竞争。围绕「重构练习：把 String 参数改为 &str」做重构时，先补测试再调整所有权或借用结构，能避免引入新的边界问题。

### 要点 3：执行流程与关键时机

「重构练习：把 String 参数改为 &str」涉及的「执行流程与关键时机」有一个明确边界：超出边界时要么编译失败，要么需要显式改变设计。与「重构练习：把 String 参数改为 &str」相关的一条基础事实是：结构体不同字段可以同时被借用，编译器按字段计算冲突，但通过返回整体引用的方法会丢失这种精度。「重构练习：把 String 参数改为 &str」的实践价值在于让不变量显式化，后续维护者能通过类型与测试快速确认意图。

### 要点 4：API、工具链与落地方式

「重构练习：把 String 参数改为 &str」之所以需要关注「API、工具链与落地方式」，是因为它直接影响程序的所有权、借用或调度行为。「重构练习：把 String 参数改为 &str」之所以这样工作，底层原因在于：Cell 与 RefCell 把借用检查移到运行时，RefCell 冲突借用会 panic，需要容错时应使用 try_borrow。把「重构练习：把 String 参数改为 &str」与共享与可变借用、NLL、切片解析、内部可变性与迷你日志切片解析器项目中的相邻知识点对照，可以更清楚看到适用场景与替代方案。

### 要点 5：错误信号与诊断线索

「重构练习：把 String 参数改为 &str」的「错误信号与诊断线索」部分决定了代码能否通过检查以及运行时会出现什么可观察结果。具体到「重构练习：把 String 参数改为 &str」，需要记住：NLL 按最后一次使用位置计算借用区间，先借用后修改在顺序不重叠时可以通过借用检查。在「重构练习：把 String 参数改为 &str」的排错过程中，把失败样例保留为测试或注释，能防止同类问题再次出现。

### 要点 6：工程验收与迁移实践

面对「重构练习：把 String 参数改为 &str」的「工程验收与迁移实践」，不要只记结论，要追问规则为什么这样设计以及违反时编译器如何提示。「重构练习：把 String 参数改为 &str」依赖的核心规则可以概括为：iter 借用集合、iter_mut 可变借用集合、into_iter 消费集合，循环体内能否再访问原集合取决于适配器选择。因此在C04 借用与引用里处理「重构练习：把 String 参数改为 &str」时，应把验证步骤写进日常命令而不是依赖记忆。

## 二、可复现示例

### 示例 1：主示例：重构练习：把 String 参数改为 &str

```rust
// 主题：重构练习：把 String 参数改为 &str（r02-074）
use std::collections::VecDeque;

fn main() {
    let mut queue: VecDeque<u32> = VecDeque::with_capacity(3);
    for value in [10, 19, 23, 16] {
        if queue.len() == 3 { queue.pop_front(); }
        queue.push_back(value);
    }
    println!("tag=r02-074 queue={:?} front={:?}", queue, queue.front());
}
```

示例 1 围绕「重构练习：把 String 参数改为 &str」给出可复现实验，建议先只看代码与注释，预测输出后再运行。「重构练习：把 String 参数改为 &str」预期输出：`tag=r02-074 queue=[19, 23, 16] front=Some(19)`。你可以尝试改动「重构练习：把 String 参数改为 &str」示例中的数值或注释掉一行关键语句，观察编译器与输出如何响应。

### 示例 2：对比示例：验证「重构练习：把 String 参数改为 &str」的边界与输出

```rust
// 主题：重构练习：把 String 参数改为 &str（r02-074）
fn summarize074(line: &str) -> (usize, Option<u32>) {
    let mut parts = line.split('=');
    let key = parts.next().unwrap_or("");
    let value = parts.next().and_then(|s| s.trim().parse::<u32>().ok());
    (key.len(), value)
}

fn main() {
    let raw = String::from("r02-074= 10");
    let (key_len, value) = summarize074(&raw);
    let trimmed = raw.trim();
    println!("key_len={} value={:?} trimmed={}", key_len, value, trimmed);
}
```

为验证「重构练习：把 String 参数改为 &str」，示例 2 保留了完整入口与输出语句，可直接保存到临时工程编译。「重构练习：把 String 参数改为 &str」预期输出：`key_len=7 value=Some(10) trimmed=r02-074= 10`。若「重构练习：把 String 参数改为 &str」示例的实际输出与预期不一致，先核对工具链版本与代码是否完整复制，再逐行缩小差异。

### 示例 3：命令行核验与复现：重构练习：把 String 参数改为 &str

```bash
# 核验 r02-074（edition 2024 / rustc 1.85.0）
rustc --edition 2024 --crate-name check_r02_074 --emit=metadata -
# 建议在 Cargo 工程中执行：cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
```

示例 3 关注「重构练习：把 String 参数改为 &str」在真实代码中的常见形态，修改常量或输入可以观察边界行为。「重构练习：把 String 参数改为 &str」执行提示：`「重构练习：把 String 参数改为 &str」的 cargo check 退出码 0，edition 2024 下无错误`。示例中的命名与注释都与「重构练习：把 String 参数改为 &str」对应，改成自己的业务数据时注意保持类型一致并重新验证。

## 三、常见坑与编译错误

1. 「重构练习：把 String 参数改为 &str」的边界风险包括：遍历 Vec 时调用 push 或原地修改元素，触发 E0502 或迭代器失效类错误，在示例中刻意复现它能帮助理解编译器或运行时的反馈。

2. 练习「重构练习：把 String 参数改为 &str」时如果遇到：函数参数一律写成 String 导致调用方被迫移动所有权，改成 &str 或 &String 更通用，建议对照官方文档的方法签名与 Panic 条件逐项核对。

3. 评审「重构练习：把 String 参数改为 &str」代码时要留意：返回局部变量内部缓冲区的切片，编译报 cannot return reference to local variable，不要只改表面报错，应同时检查类型、作用域与所有权约束。

4. 与「重构练习：把 String 参数改为 &str」相关的易错点是：同时创建两个 &mut 引用或让 & 与 &mut 的区间重叠，即使运行顺序看似安全也会被拒绝，修复后请补一条测试避免相近写法再次触发。

> 调试提示：遇到与「重构练习：把 String 参数改为 &str」相关的报错时，先保留完整错误编号与触发行号，执行 `cargo check`、`cargo test` 或对应工具命令验证最小复现，再修改代码并补一条回归测试。

## 四、练习与验收

### 练习 1（概念）

概念题：如果要在代码评审中检查与「重构练习：把 String 参数改为 &str」相关的改动，你会列出哪三条检查项？

参考答案：围绕「重构练习：把 String 参数改为 &str」第一要确认边界输入与错误分支被显式处理，第二要确认没有用随意克隆、静态生命周期或未说明的 unsafe 掩盖问题，第三要确认有可重复运行的测试或命令验证行为。

### 练习 2（概念）

概念题：判断下列说法是否正确并说明理由——「只要记住语法就能安全使用重构练习：把 String 参数改为 &str」。

参考答案：该说法不完整，重构练习：把 String 参数改为 &str 需要结合编译期规则、运行时行为与工具链版本判断，临时值通常在语句结束时销毁，把引用指向临时 String 的切片会触发 E0716，需要先绑定到局部变量，只背语法容易忽略边界与报错线索。

### 练习 3（概念）

概念题：用自己的话说明「重构练习：把 String 参数改为 &str」解决什么问题，并给出一个不适合使用它的场景。

参考答案：「重构练习：把 String 参数改为 &str」的核心在于明确约束的触发条件与适用范围，共享引用 &T 实现 Copy，可以同时存在多个读者，但只允许读取且不能超出所有者的存活范围，不适用场景通常出现在约束被破坏、成本不可接受或平台能力不满足时，答题时需要同时说明收益与代价。

### 练习 4（编程与调试）

实践任务：为「重构练习：把 String 参数改为 &str」设计一个小型演示工程，要求把核心逻辑拆成可测试函数，提供至少三个测试用例覆盖正常、边界与失败路径，并在 README 中写明运行命令与已知限制。参考答案与验收标准：先搭出「重构练习：把 String 参数改为 &str」的最小骨架，再逐项加入输入校验、错误处理与测试，对照本节要点检查是否仍有隐式复制、借用重叠或未处理分支，最后记录工具链版本与运行输出。可参考「重构练习：把 String 参数改为 &str」的事实：可变引用 &mut T 在同一时刻只能存在一个，原所有者在此期间不能读写，从而在编译期排除数据竞争。

**自检清单**：(1) 写清「重构练习：把 String 参数改为 &str」的输入、输出与失败路径并准备最小复现代码；(2) 在本地运行「重构练习：把 String 参数改为 &str」示例对照预期输出并记录工具链版本与命令；(3) 检查「重构练习：把 String 参数改为 &str」是否触发常见编译错误或运行时边界并补测试；(4) 确认「重构练习：把 String 参数改为 &str」没有用隐式克隆、误导性生命周期或未说明的 unsafe 绕过规则；(5) 把「重构练习：把 String 参数改为 &str」的结论与限制写入实验笔记方便后续复习与团队评审。

## 五、工程复盘与检查

- 检查「重构练习：把 String 参数改为 &str」的工程改动时，可让另一位成员只读测试和示例来判断意图，若无法复现预期输出则说明约束还没有被测试固定。
- 如果要把「重构练习：把 String 参数改为 &str」写进团队知识库，建议附上最小复现、错误编号、修复前后 diff 与所用 edition 版本，避免只留结论截图。
- 复盘「重构练习：把 String 参数改为 &str」时，把本节示例重新从空白文件敲一遍，并在每行旁边写出变量状态、借用区间或工具链输出。

## 六、小结与下一节

本节对「重构练习：把 String 参数改为 &str」的讲解到此结束，下一节会在此基础继续深入，若仍有疑问建议重新运行示例观察输出变化。下一节将围绕「重构练习：把 String 参数改为 &str」所在章节继续推进，遇到前置概念不清时随时返回本章目录复习。

- [本章目录](./index.mdx) ｜ [上一节：常见错误案例：返回值引用悬垂与迭代器失效](./r02-s33-return-ref-dangling-iterator.md) ｜ [下一节：章末项目「迷你日志切片解析器」需求与切片设计](./r02-s35-project-log-slice-design.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx)

---

**资料来源与核验**：本节「重构练习：把 String 参数改为 &str」参考 The Rust Programming Language: References and Borrowing（doc.rust-lang.org/book/ch04-02-references-and-borrowing.html，核验日期 2026-12-16）、Rust Reference: References（doc.rust-lang.org/reference/types/pointer.html，核验日期 2026-12-16）、std::borrow 模块文档（doc.rust-lang.org/std/borrow/index.html，核验日期 2026-12-16）。「重构练习：把 String 参数改为 &str」的正文版本与命令以核验日期 2026-12-16 的稳定工具链口径为准，涉及具体芯片寄存器、引脚与时钟配置时请同时核对对应数据手册与板卡原理图。

---

**上一篇**：[C04 借用与引用常见错误案例：返回值引用悬垂与迭代器失效](./r02-s33-return-ref-dangling-iterator.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C04 借用与引用章末项目「迷你日志切片解析器」需求与切片设计](./r02-s35-project-log-slice-design.md)
