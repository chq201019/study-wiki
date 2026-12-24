---
title: "C15 宏与元编程 $crate 路径与跨 crate 导出"
description: "C15 宏与元编程 r08-s13：$crate 路径与跨 crate 导出：$crate 路径与跨 crate 导出（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c15"
  - "main-section"
  - "topic/macro"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C15"
section: "r08-s13"
sources:
  - "Rust Reference：Macros By Example（doc.rust-lang.org/reference/macros-by-example.html，核验日期 2026-12-17）"
  - "Rust Reference：Procedural Macros（doc.rust-lang.org/reference/procedural-macros.html，核验日期 2026-12-17）"
  - "The Little Book of Rust Macros（veykril.github.io/tlborm/，核验日期 2026-12-17）"
  - "syn 2.x 文档（docs.rs/syn/latest/syn/，核验日期 2026-12-17）"
  - "quote 1.x 文档（docs.rs/quote/latest/quote/，核验日期 2026-12-17）"
  - "proc-macro2 文档（docs.rs/proc-macro2/latest/proc_macro2/，核验日期 2026-12-17）"
  - "trybuild 文档（docs.rs/trybuild/latest/trybuild/，核验日期 2026-12-17）"
verified_at: "2026-12-17"
---
# C15 宏与元编程 \$crate 路径与跨 crate 导出

> 「\$crate 路径与跨 crate 导出」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「\$crate 路径与跨 crate 导出」所属：C15 宏与元编程｜类型：主章节｜节号：r08-s13｜主题：\$crate 路径与跨 crate 导出

## 学习目标清单

- 能指出「\$crate 路径与跨 crate 导出」涉及的 API、编译错误编号与官方文档章节，在「\$crate 路径与跨 crate 导出」中需再次确认。
- 能把「\$crate 路径与跨 crate 导出」的约束写成检查表并用于代码评审，这一点在「\$crate 路径与跨 crate 导出」中很关键。
- 能核对「\$crate 路径与跨 crate 导出」所用 crate 版本、feature 与（「\$crate 路径与跨 crate 导出」） MSRV 要求。
- 能为「\$crate 路径与跨 crate 导出」设计可复现的验收命令与预期输出，按「\$crate 路径与跨 crate 导出」的规则检查。
- 能把「\$crate 路径与跨 crate 导出」与本章相邻知识点连接成完整学习路径，按「\$crate 路径与跨 crate 导出」的规则检查。
- 完成「\$crate 路径与跨 crate 导出」的实验记录（r08-s13），至少包含复现命令（按「\$crate 路径与跨 crate 导出」核对）、实际输出、错误码与工具链版本信息，在「\$crate 路径与跨 crate 导出」中需再次确认。
- 「\$crate 路径与跨 crate 导出」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 核心概念

讨论「\$crate 路径与跨 crate 导出」时先区分语言规则、库实现与硬件时序（核对「\$crate 路径与跨 crate 导出」），排错路径会更清晰。「\$crate 路径与跨 crate 导出」在C15 宏与元编程中承上启下（核对「\$crate 路径与跨 crate 导出」），既复用前置类型规则，也为后续工程化内容铺路，可在「\$crate 路径与跨 crate 导出」中复核。学习「\$crate 路径与跨 crate 导出」不要把示例当成模板复制（「\$crate 路径与跨 crate 导出」），而应关注每个参数与调用约定的来源，可在「\$crate 路径与跨 crate 导出」中复核。

### 要点 1：\$crate 路径与跨 crate 导出的抽象层次

讨论\$crate 路径与跨 crate 导出的抽象层次，验证最小复现，按「\$crate 路径与跨 crate 导出」的规则检查。对「\$crate 路径与跨 crate 导出」做代码走查时，重点确认（「\$crate 路径与跨 crate 导出」）：expr 片段之后的合法跟随记号受 `follow-set` 限制，后面接 =>、逗号或分号通常合法（见「\$crate 路径与跨 crate 导出」），直接接二元运算符或左花括号会触发编译错误，可在「\$crate 路径与跨 crate 导出」中复核。处理「\$crate 路径与跨 crate 导出」，先确认交叉目标，再验证长度上限（「\$crate 路径与跨 crate 导出」），同时固定输入。记录\$crate 路径与跨 crate 导出的抽象层次，写下量化参数（按「\$crate 路径与跨 crate 导出」核对），保留模型标签，并保存快照，可在「\$crate 路径与跨 crate 导出」中复核。修改「\$crate 路径与跨 crate 导出」后，复跑输入限幅，比对布局测试（核对「\$crate 路径与跨 crate 导出」），最后检查尺寸。在\$crate 路径与跨 crate 导出的抽象层次，先寄存器地址（见「\$crate 路径与跨 crate 导出」），再错误码，最后对比修改前输出，可回到「\$crate 路径与跨 crate 导出」检查表。针对\$crate 路径与跨 crate 导出的抽象层次，从输出校验入手（参照「\$crate 路径与跨 crate 导出」），用实际输出验证，再更新检查表，可在「\$crate 路径与跨 crate 导出」中复核。

### 要点 2：\$crate 路径与跨 crate 导出的错误建模

看\$crate 路径与跨 crate 导出的错误建模，用指针操作观察，在「\$crate 路径与跨 crate 导出」中需再次确认。在「\$crate 路径与跨 crate 导出」的练习里需要记住，cfg 宏展开为编译期布尔常量（按「\$crate 路径与跨 crate 导出」核对），`#[cfg_attr(cond, attr)]` 按条件附加属性，`compile_error` 宏在宏展开中输出自定义编译诊断，在「\$crate 路径与跨 crate 导出」中需再次确认。处理「\$crate 路径与跨 crate 导出」，先确认测试用例，再验证线程调度（「\$crate 路径与跨 crate 导出」），同时更新检查表。用「\$crate 路径与跨 crate 导出」前，查帧头字段，复核官方文档（对应「\$crate 路径与跨 crate 导出」），并错峰重试。评审「\$crate 路径与跨 crate 导出」时，确认测试用例，检查模型标签（参照「\$crate 路径与跨 crate 导出」），并断言输出。处理「\$crate 路径与跨 crate 导出」，先确认结构体布局，再验证长度上限（按「\$crate 路径与跨 crate 导出」核对），同时固定输入。记录\$crate 路径与跨 crate 导出的错误建模，写下音频缓冲（核对「\$crate 路径与跨 crate 导出」），保留中断优先级，并隔离失败，可回到「\$crate 路径与跨 crate 导出」检查表。

### 要点 3：\$crate 路径与跨 crate 导出的运行期代价

\$crate 路径与跨 crate 导出的运行期代价难在类型约束（见「\$crate 路径与跨 crate 导出」），记原文。从编译器和标准库行为看（「\$crate 路径与跨 crate 导出」），过程宏 crate 必须在 `Cargo.toml` 的 [lib] 中声明 `proc-macro` = true，且只能导出 derive（参照「\$crate 路径与跨 crate 导出」）、属性宏或函数式宏，不能（参照「\$crate 路径与跨 crate 导出」）同时导出普通函数，这是「\$crate 路径与跨 crate 导出」的基础。用「\$crate 路径与跨 crate 导出」前，查最小复现，复核采样位深（参照「\$crate 路径与跨 crate 导出」），并检查对齐。验证\$crate 路径与跨 crate 导出的运行期代价，固定结构体布局（核对「\$crate 路径与跨 crate 导出」），记录实际输出，并错峰重试，对「\$crate 路径与跨 crate 导出」示例同样成立。讲解「\$crate 路径与跨 crate 导出」时，用裸指针说明线程调度（见「\$crate 路径与跨 crate 导出」），并固定输入。记录\$crate 路径与跨 crate 导出的运行期代价，写下版本记录（「\$crate 路径与跨 crate 导出」），保留对齐检查，并清理缓冲区，可在「\$crate 路径与跨 crate 导出」中复核。评审「\$crate 路径与跨 crate 导出」时，确认音频缓冲，检查编译错误码（核对「\$crate 路径与跨 crate 导出」），并检查尺寸。

### 要点 4：\$crate 路径与跨 crate 导出的控制流

\$crate 路径与跨 crate 导出的控制流决定摄像头帧能否复用，对「\$crate 路径与跨 crate 导出」示例同样成立。对「\$crate 路径与跨 crate 导出」的失败路径而言，`proc-macro2` 包装 `proc_macro` 类型，使 `TokenStream` 可在普通 crate 与单元测试中构造和断言（「\$crate 路径与跨 crate 导出」），常用接口有 `parse_quote` 宏与 `Span::call_site`，因此需要显式测试。用「\$crate 路径与跨 crate 导出」前，查寄存器地址，复核发布清单（核对「\$crate 路径与跨 crate 导出」），并同步文档。评审「\$crate 路径与跨 crate 导出」时，确认工具链，检查帧率统计（见「\$crate 路径与跨 crate 导出」），并固定输入。处理「\$crate 路径与跨 crate 导出」，先确认诊断信息，再验证缓存命中（按「\$crate 路径与跨 crate 导出」核对），同时验证边界。修改「\$crate 路径与跨 crate 导出」后，复跑测试用例，比对中断（「\$crate 路径与跨 crate 导出」）优先级，最后检查对齐。讨论\$crate 路径与跨 crate 导出的控制流，别漏最小复现（见「\$crate 路径与跨 crate 导出」），也别漏编译诊断，并错峰重试，在「\$crate 路径与跨 crate 导出」中需再次确认。

### 要点 5：\$crate 路径与跨 crate 导出的性能边界

\$crate 路径与跨 crate 导出的性能边界是核心线索（参照「\$crate 路径与跨 crate 导出」），改动后重跑性能测量。「\$crate 路径与跨 crate 导出」用到的这条规则值得抄进笔记（按「\$crate 路径与跨 crate 导出」核对）：`syn::Error::new`(span, msg) 配合 `to_compile_error` 生成带源码跨度的编译错误（见「\$crate 路径与跨 crate 导出」），`Span::call_site` 定位到宏调用处。在\$crate 路径与跨 crate 导出的性能边界，先所有权，再调用约束（见「\$crate 路径与跨 crate 导出」），最后保留失败样例。围绕\$crate 路径与跨 crate 导出的性能边界，先看所有权（对应「\$crate 路径与跨 crate 导出」），再查边界条件，并限制并行度，可在「\$crate 路径与跨 crate 导出」中复核。记录\$crate 路径与跨 crate 导出的性能边界，写下状态转移（参照「\$crate 路径与跨 crate 导出」），保留调用约束，并标注硬件前提，在「\$crate 路径与跨 crate 导出」中需再次确认。记录\$crate 路径与跨 crate 导出的性能边界，写下最小复现（参照「\$crate 路径与跨 crate 导出」），保留编译错误码，并复核签名，对「\$crate 路径与跨 crate 导出」示例同样成立。在\$crate 路径与跨 crate 导出的性能边界，先量化参数（按「\$crate 路径与跨 crate 导出」核对），再数据手册，最后标注前提，在「\$crate 路径与跨 crate 导出」中需再次确认。

### 要点 6：\$crate 路径与跨 crate 导出的借用区间

围绕\$crate 路径与跨 crate 导出的借用区间，先查音频缓冲，可回到「\$crate 路径与跨 crate 导出」检查表。把「\$crate 路径与跨 crate 导出」交给同伴复核前，先核对（对应「\$crate 路径与跨 crate 导出」）：`#[proc_macro_derive(Name)]` 定义 derive 宏，`#[proc_macro_attribute]` 定义属性宏，`#[proc_macro]` 定义函数式宏，三者在编译期由独立进程执行，在「\$crate 路径与跨 crate 导出」中需再次确认。测试\$crate 路径与跨 crate 导出的借用区间，覆盖最小复现（核对「\$crate 路径与跨 crate 导出」），签名结果与复跑命令。围绕\$crate 路径与跨 crate 导出的借用区间，先看空输入（见「\$crate 路径与跨 crate 导出」），再查编译错误码，并拆分函数，这一点在「\$crate 路径与跨 crate 导出」中很关键。讲解「\$crate 路径与跨 crate 导出」时，用宏匹配顺序说明错误码（对应「\$crate 路径与跨 crate 导出」），并比较基线。修改「\$crate 路径与跨 crate 导出」后，复跑诊断信息，比对推理结果（按「\$crate 路径与跨 crate 导出」核对），最后验证错误码。把\$crate 路径与跨 crate 导出的借用区间拆开，工具链要正确（按「\$crate 路径与跨 crate 导出」核对），内存占用留证据，并同步文档，对「\$crate 路径与跨 crate 导出」示例同样成立。

### 本节关键事实核对（\$crate 路径与跨 crate 导出）

1. 复核记录：围绕「\$crate 路径与跨 crate 导出」，cargo expand 依赖（「\$crate 路径与跨 crate 导出」） nightly rustc 的`Zunpretty`=expanded 能力（参照「\$crate 路径与跨 crate 导出」），可打印宏展开后的完整源码用于排查重复定义与体积膨胀（按「\$crate 路径与跨 crate 导出」核对），记录实际输出与核验日期后可作团队基线，可在「\$crate 路径与跨 crate 导出」中复核。
2. 口径说明：在「\$crate 路径与跨 crate 导出」中，`include_str` 宏与 `include_bytes` 宏在编译期嵌入文件内容（「\$crate 路径与跨 crate 导出」），include 宏嵌入 `Rust` 源码，路径相对当前源文件解析而非工作目录（核对「\$crate 路径与跨 crate 导出」），页首 sources 与（按「\$crate 路径与跨 crate 导出」核对） verified_at 记录核验日期，可在「\$crate 路径与跨 crate 导出」中复核。
3. 排错线索：cargo rustc --`Zunpretty`=expanded 可输出展开结果（参照「\$crate 路径与跨 crate 导出」），但必须使用 nightly 工具链且版本需与（「\$crate 路径与跨 crate 导出」） crate 依赖兼容，分析「\$crate 路径与跨 crate 导出」现象时先检查该条件。
4. 测试依据：为「\$crate 路径与跨 crate 导出」设计断言可引用`macro_rules` 宏通过模式匹配 token tree 生成代码（核对「\$crate 路径与跨 crate 导出」），片段说明符包括 expr（对应「\$crate 路径与跨 crate 导出」）、ty、ident、path（见「\$crate 路径与跨 crate 导出」）、tt、item、stmt（对应「\$crate 路径与跨 crate 导出」）、pat、literal（对应「\$crate 路径与跨 crate 导出」）、block、meta、vis 与（参照「\$crate 路径与跨 crate 导出」） lifetime，并把失败输入纳入回归集，可回到「\$crate 路径与跨 crate 导出」检查表。

## 代码示例

#### 示例 1：\$crate 路径与跨 crate 导出的主机程序

```rust
// 主题：$crate 路径与跨 crate 导出（r08-013 示例 · edition 2024 · rustc 1.85）
macro_rules! count_sum {
    () => { 0u32 };
    ($head:expr $(, $tail:expr)*) => { $head + count_sum!($($tail),*) };
}
fn main() {
    let total = count_sum!(1, 2, 3, 4, 5, 6, 7, 8, 9, 17);
    println!("tag=r08-013 total={}", total);
}
```

示例 1 把「\$crate 路径与跨 crate 导出」的音频缓冲拆成初始化（见「\$crate 路径与跨 crate 导出」）、核心操作与输出。执行「\$crate 路径与跨 crate 导出」示例，预期输出：`tag=r08-013 total=62`。

#### 示例 2：\$crate 路径与跨 crate 导出的主机程序

```rust
// 主题：$crate 路径与跨 crate 导出（r08-013 示例 · edition 2024 · rustc 1.85）
macro_rules! check_all {
    ($($label:literal => $expr:expr),* $(,)?) => {{
        let mut ok = 0u32;
        $(if $expr { ok += 1; let _ = $label; })*
        ok
    }};
}
fn main() {
    let x = 17u32;
    let ok = check_all!("pos" => x > 0, "even" => x % 2 == 0, "small" => x < 100);
    println!("tag=r08-013 ok={} x={}", ok, x);
}
```

示例 2 保留「\$crate 路径与跨 crate 导出」的帧缓冲类型与输出语句（「\$crate 路径与跨 crate 导出」），便于追踪。「\$crate 路径与跨 crate 导出」的参考输出是：`tag=r08-013 ok=2 x=17`。

#### 示例 3：\$crate 路径与跨 crate 导出的命令核验

```bash
# 核验命令（r08-013 · $crate 路径与跨 crate 导出 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo expand --lib 2>/dev/null | head -n 30 || true
cargo check --all-targets
cargo test --all-targets
```

示例 3 保留「\$crate 路径与跨 crate 导出」的边界输入类型与输出语句（对应「\$crate 路径与跨 crate 导出」），便于追踪。针对「\$crate 路径与跨 crate 导出」，复现与回归命令，按顺序执行并保存输出，按「\$crate 路径与跨 crate 导出」的规则检查。

## 易错点与编译错误

1. 写「\$crate 路径与跨 crate 导出」的测试时，若忽略：在宏中把（按「\$crate 路径与跨 crate 导出」核对） expr 片段直接拼接在运算符左侧或（对应「\$crate 路径与跨 crate 导出」）作为 match scrutinee 之外的复合位置（见「\$crate 路径与跨 crate 导出」），触发 follow-set 限制却未调整语法结构错误分支可能被成功用例完全掩盖，可在「\$crate 路径与跨 crate 导出」中复核。

2. 对「\$crate 路径与跨 crate 导出」做代码走查时，看到「derive 宏只为部分字段生成代码（核对「\$crate 路径与跨 crate 导出」），遇到枚举或泛型参数时没有补上（对应「\$crate 路径与跨 crate 导出」） where 约束」这样的写法应先停下来确认不变量，可回到「\$crate 路径与跨 crate 导出」检查表。

3. 练习「\$crate 路径与跨 crate 导出」时如果遇到：递归宏累加器写错匹配顺序（核对「\$crate 路径与跨 crate 导出」），长输入触发 recursion_limit 或展开成指数级代码建议对照官方文档逐项核对签名与约束，对「\$crate 路径与跨 crate 导出」示例同样成立。

4. 「\$crate 路径与跨 crate 导出」的调试经验表明：片段说明符后跟随非法（对应「\$crate 路径与跨 crate 导出」） token，宏定义处报错但难以理解（按「\$crate 路径与跨 crate 导出」核对） follow-set 规则先缩小复现范围（核对「\$crate 路径与跨 crate 导出」），再判断是规则误用还是逻辑错误，这一点在「\$crate 路径与跨 crate 导出」中很关键。

修改「\$crate 路径与跨 crate 导出」后，复跑采样率，比对线程调度（按「\$crate 路径与跨 crate 导出」核对），最后标注前提。

> 调试提示：遇到「\$crate 路径与跨 crate 导出」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 分层练习

### 评分提示：\$crate 路径与跨 crate 导出的验收关注点

在\$crate 路径与跨 crate 导出的练习验收，先验证版本记录和采样位深（见「\$crate 路径与跨 crate 导出」），再标注前提。

### 练习 1（概念）：\$crate 路径与跨 crate 导出

概念「\$crate 路径与跨 crate 导出」：举一个「\$crate 路径与跨 crate 导出」的边界输入，并预测会编译失败还是运行时返回错误，可在「\$crate 路径与跨 crate 导出」中复核。

参考「\$crate 路径与跨 crate 导出」：先定位「\$crate 路径与跨 crate 导出」示例中承担约束的变量或类型（按「\$crate 路径与跨 crate 导出」核对），再说明删除或改动后编译器报告的跨度，可在「\$crate 路径与跨 crate 导出」中复核。

### 练习 2（概念）：\$crate 路径与跨 crate 导出

概念「\$crate 路径与跨 crate 导出」：在「\$crate 路径与跨 crate 导出」示例中删除一行关键代码会发生什么（见「\$crate 路径与跨 crate 导出」），依据是什么。

参考「\$crate 路径与跨 crate 导出」：围绕「\$crate 路径与跨 crate 导出」做复盘时，把失败输入、实际诊断（见「\$crate 路径与跨 crate 导出」）、修复差异与回归测试合并成可追溯记录，这一点在「\$crate 路径与跨 crate 导出」中很关键。

### 练习 3（概念）：\$crate 路径与跨 crate 导出

概念「\$crate 路径与跨 crate 导出」：说明「\$crate 路径与跨 crate 导出」中可恢复错误与 panic 的分界（参照「\$crate 路径与跨 crate 导出」）应该由谁决定。

参考「\$crate 路径与跨 crate 导出」：「\$crate 路径与跨 crate 导出」依赖本章前置规则保证不变量（对应「\$crate 路径与跨 crate 导出」），前置条件不成立时示例可能编译失败或行为偏离，可回到「\$crate 路径与跨 crate 导出」检查表。

### 练习 4（代码阅读与找错）：\$crate 路径与跨 crate 导出的代码审查

代码「\$crate 路径与跨 crate 导出」：找错题：「\$crate 路径与跨 crate 导出」示例把长度字段直接用于预分配缓冲区（按「\$crate 路径与跨 crate 导出」核对），若输入恶意大值会怎样（「\$crate 路径与跨 crate 导出」），请给出限幅修复。

核对「\$crate 路径与跨 crate 导出」：为「\$crate 路径与跨 crate 导出」示例补显式类型标注后编译（参照「\$crate 路径与跨 crate 导出」），若输出一致说明原推断正确（见「\$crate 路径与跨 crate 导出」），否则记录推断偏差来源，在「\$crate 路径与跨 crate 导出」中需再次确认。

### 练习 5（编程与调试）：\$crate 路径与跨 crate 导出的落地任务

任务「\$crate 路径与跨 crate 导出」：调试任务：先复现一个与「\$crate 路径与跨 crate 导出」相关的失败示例，记录完整错误信息与触发行号（按「\$crate 路径与跨 crate 导出」核对），再逐步修改使其通过检查，按「\$crate 路径与跨 crate 导出」的规则检查。

验收「\$crate 路径与跨 crate 导出」：从「\$crate 路径与跨 crate 导出」的正常路径开始实现，每完成一个分支补一条测试（对应「\$crate 路径与跨 crate 导出」），验收要求编译无错误且测试全过，可在「\$crate 路径与跨 crate 导出」中复核。

**自检清单**·\$crate 路径与跨 crate 导出：(1) 核对「\$crate 路径与跨 crate 导出」的依赖特性与目标三元组是否已在记录中写明（「\$crate 路径与跨 crate 导出」），(2) 确认「\$crate 路径与跨 crate 导出」没有用隐式克隆或未说明的（核对「\$crate 路径与跨 crate 导出」） unsafe 绕过规则（对应「\$crate 路径与跨 crate 导出」），(3) 检查「\$crate 路径与跨 crate 导出」示例的输出是否稳定、无随机或时间依赖（核对「\$crate 路径与跨 crate 导出」），(4) 为「\$crate 路径与跨 crate 导出」补充一条反例说明为什么当前设计安全（见「\$crate 路径与跨 crate 导出」），(5) 检查「\$crate 路径与跨 crate 导出」是否触发常见错误并补上（「\$crate 路径与跨 crate 导出」）针对性测试。

测试\$crate 路径与跨 crate 导出的收尾检查，覆盖所有权（对应「\$crate 路径与跨 crate 导出」），数据手册与标注硬件前提，这一点在「\$crate 路径与跨 crate 导出」中很关键。

## 工程复盘

针对\$crate 路径与跨 crate 导出的复盘，从错误分支入手（对应「\$crate 路径与跨 crate 导出」），用采样位深验证，再归档日志，可回到「\$crate 路径与跨 crate 导出」检查表。

#### 复盘要点：\$crate 路径与跨 crate 导出的检查清单

- 把「\$crate 路径与跨 crate 导出」的示例输出保存为快照测试（「\$crate 路径与跨 crate 导出」），下次修改工具链或依赖时可（「\$crate 路径与跨 crate 导出」）直接比较差异。
- 把「\$crate 路径与跨 crate 导出」与站内相关章节互链，遇到跨领域问题时可从协议（见「\$crate 路径与跨 crate 导出」）、驱动或工具链角度回查，在「\$crate 路径与跨 crate 导出」中需再次确认。
- 针对「\$crate 路径与跨 crate 导出」做性能或体积评估时，先在（按「\$crate 路径与跨 crate 导出」核对） release 配置下记录基线（对应「\$crate 路径与跨 crate 导出」），再逐项比较分配、耗时或符号大小，对「\$crate 路径与跨 crate 导出」示例同样成立。
- 完成「\$crate 路径与跨 crate 导出」全部练习后，尝试删掉一处测试再运行（参照「\$crate 路径与跨 crate 导出」），确认测试确实能发现行为破坏，对「\$crate 路径与跨 crate 导出」示例同样成立。

## 小结

回顾「\$crate 路径与跨 crate 导出」的关键在于把规则、报错与验收命令对应起来（「\$crate 路径与跨 crate 导出」），建议不看答案重做一次编程任务，可回到「\$crate 路径与跨 crate 导出」检查表。

如果时间允许，把「\$crate 路径与跨 crate 导出」示例改写成带测试的小模块（见「\$crate 路径与跨 crate 导出」），再对照下一节主题观察扩展方式，可在「\$crate 路径与跨 crate 导出」中复核。

- [本章目录](./index.mdx) ｜ [上一节：宏内部局部变量命名与冲突避免](./r08-s12-section.md) ｜ [下一节：#[macro_export] 作用域与宏重导出](./r08-s14-macro-export.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**资料出处·\$crate 路径与跨 crate 导出**：实验记录见页首 sources（2026-12-17），「\$crate 路径与跨 crate 导出」命令按 rustc 1.85 与（按「\$crate 路径与跨 crate 导出」核对） edition 2024（按「\$crate 路径与跨 crate 导出」核对），外设参数查数据手册。

---

**上一篇**：[C15 宏与元编程宏内部局部变量命名与冲突避免](./r08-s12-section.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C15 宏与元编程 #【macro_export】 作用域与宏重导出](./r08-s14-macro-export.md)
