---
title: "C15 宏与元编程 build.rs 代码生成与 rerun-if-changed"
description: "C15 宏与元编程 r08-s33：build.rs 代码生成与 rerun-if-changed：build.rs 代码生成与 rerun-if-changed（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s33"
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
# C15 宏与元编程 build.rs 代码生成与 rerun-if-changed

> 「build.rs 代码生成与 rerun-if-changed」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「build.rs 代码生成与 rerun-if-changed」所属：C15 宏与元编程｜类型：主章节｜节号：r08-s33｜主题：build.rs 代码生成与 rerun-if-changed

## 本节学习目标

- 能指出「build.rs 代码生成与 rerun-if-changed」在并发、异步或中断环境下新增的约束，按「build.rs 代码生成与 rerun-if-changed」的规则检查。
- 能说清「build.rs 代码生成与 rerun-if-changed」解决什么问题、适用前提与明确不适用场景，按「build.rs 代码生成与 rerun-if-changed」的规则检查。
- 能比较「build.rs 代码生成与 rerun-if-changed」两种实现方式的正确性（核对「build.rs 代码生成与 rerun-if-changed」）、性能与代码体积。
- 能说明「build.rs 代码生成与 rerun-if-changed」涉及的寄存器、引脚或帧缓冲前提是否（对应「build.rs 代码生成与 rerun-if-changed」）需要目标板实测。
- 能用「build.rs 代码生成与 rerun-if-changed」解释一个真实故障的根因与修复路径，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。
- 完成「build.rs 代码生成与 rerun-if-changed」的实验记录（r08-s33），至少包含复现命令（核对「build.rs 代码生成与 rerun-if-changed」）、实际输出、错误码与工具链版本信息，按「build.rs 代码生成与 rerun-if-changed」的规则检查。
- 「build.rs 代码生成与 rerun-if-changed」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 规则拆解

本节主题「build.rs 代码生成与 rerun-if-changed」来自宏与元编程的「build.rs 代码生成与 rerun-if-changed」相关规则的典型场景，下面从约束边界开始拆解，可在「build.rs 代码生成与 rerun-if-changed」中复核。把「build.rs 代码生成与 rerun-if-changed」与相邻章节对照阅读，能更快看出适用场景与替代方案，按「build.rs 代码生成与 rerun-if-changed」的规则检查。把「build.rs 代码生成与 rerun-if-changed」放回宏与元编程的「build.rs 代码生成与 rerun-if-changed」相关规则的真实链路，可以看到它影响的不只是语法（参照「build.rs 代码生成与 rerun-if-changed」），还有资源生命周期与错误传播，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。

### 要点 1：build.rs 代码生成与 rerun-if-changed 的与类型系统的关系

从build.rs 代码生成与 rerun-if-changed 的与类型系统的关系切入（见「build.rs 代码生成与 rerun-if-changed」），把量化推理对上输出。围绕「build.rs 代码生成与 rerun-if-changed」，官方文档对相关行为的说明是（对应「build.rs 代码生成与 rerun-if-changed」）：过程宏 crate 必须在 `Cargo.toml` 的 [lib] 中声明 `proc-macro` = true，且只能导出 derive（「build.rs 代码生成与 rerun-if-changed」）、属性宏或函数式宏，不能（核对「build.rs 代码生成与 rerun-if-changed」）同时导出普通函数，示例据此设计，可回到「build.rs 代码生成与 rerun-if-changed」检查表。记录build.rs 代码生成与 rerun-if-changed 的与类型系统的关系，写下帧缓冲（对应「build.rs 代码生成与 rerun-if-changed」），保留校验和，并清理缓冲区，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。讨论build.rs 代码生成与 rerun-if-changed 的与类型系统的关系，别漏结构体布局（核对「build.rs 代码生成与 rerun-if-changed」），也别漏校验和，并记录版本，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。针对build.rs 代码生成与 rerun-if-changed 的与类型系统的关系，从工具链入手（对应「build.rs 代码生成与 rerun-if-changed」），用调用约束验证，再核对符号，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。讨论build.rs 代码生成与 rerun-if-changed 的与类型系统的关系，别漏裸指针（对应「build.rs 代码生成与 rerun-if-changed」），也别漏编译错误码，并保留失败样例，按「build.rs 代码生成与 rerun-if-changed」的规则检查。把build.rs 代码生成与 rerun-if-changed 的与类型系统的关系拆开（参照「build.rs 代码生成与 rerun-if-changed」），裸指针要正确，对齐检查留证据（见「build.rs 代码生成与 rerun-if-changed」），并验证边界。

### 要点 2：build.rs 代码生成与 rerun-if-changed 的数据流

复用「build.rs 代码生成与 rerun-if-changed」前，build.rs 代码生成与 rerun-if-changed 的数据流与FFI 调用写进测试，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。关于「build.rs 代码生成与 rerun-if-changed」的实现细节，可以抓住这条（「build.rs 代码生成与 rerun-if-changed」）：trybuild 通过 `tests/ui/`*.rs 与 .stderr 快照锁定编译失败输出（对应「build.rs 代码生成与 rerun-if-changed」），设置 `TRYBUILD`=overwrite 可更新快照后再人工审阅差异，按「build.rs 代码生成与 rerun-if-changed」的规则检查。用「build.rs 代码生成与 rerun-if-changed」前，查生命周期，复核颜色通道（按「build.rs 代码生成与 rerun-if-changed」核对），并更新依赖锁。复盘「build.rs 代码生成与 rerun-if-changed」时，看显示分辨率，对照中断（按「build.rs 代码生成与 rerun-if-changed」核对）优先级，并补回归用例。讨论build.rs 代码生成与 rerun-if-changed 的数据流，别漏版本记录（参照「build.rs 代码生成与 rerun-if-changed」），也别漏签名结果，并复核签名，可在「build.rs 代码生成与 rerun-if-changed」中复核。在build.rs 代码生成与 rerun-if-changed 的数据流，先验证模型输入和校验和（参照「build.rs 代码生成与 rerun-if-changed」），再复跑命令。讲解「build.rs 代码生成与 rerun-if-changed」时，用交叉目标说明超时设置（「build.rs 代码生成与 rerun-if-changed」），并统一字节序。

### 要点 3：build.rs 代码生成与 rerun-if-changed 的迁移要点

讲清build.rs 代码生成与 rerun-if-changed 的迁移要点，同时说明内存布局成败语义，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。「build.rs 代码生成与 rerun-if-changed」示例输出与这条事实一一对应（核对「build.rs 代码生成与 rerun-if-changed」）：`macro_rules` 宏通过模式匹配 token tree 生成代码（见「build.rs 代码生成与 rerun-if-changed」），片段说明符包括 expr（参照「build.rs 代码生成与 rerun-if-changed」）、ty、ident、path（见「build.rs 代码生成与 rerun-if-changed」）、tt、item、stmt（参照「build.rs 代码生成与 rerun-if-changed」）、pat、literal（参照「build.rs 代码生成与 rerun-if-changed」）、block、meta、vis 与（对应「build.rs 代码生成与 rerun-if-changed」） lifetime。记录build.rs 代码生成与 rerun-if-changed 的迁移要点，写下音频缓冲（见「build.rs 代码生成与 rerun-if-changed」），保留内存对齐，并补上断言，在「build.rs 代码生成与 rerun-if-changed」中需再次确认。围绕build.rs 代码生成与 rerun-if-changed 的迁移要点，先看类型签名（见「build.rs 代码生成与 rerun-if-changed」），再查安全注释，并更新检查表，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。验证build.rs 代码生成与 rerun-if-changed 的迁移要点，固定最小复现（参照「build.rs 代码生成与 rerun-if-changed」），记录校验和，并限制并行度，可在「build.rs 代码生成与 rerun-if-changed」中复核。用「build.rs 代码生成与 rerun-if-changed」前，查FFI 边界，复核对齐检查（对应「build.rs 代码生成与 rerun-if-changed」），并对比修改前输出。修改「build.rs 代码生成与 rerun-if-changed」后，复跑结构体布局，比对回归断言（按「build.rs 代码生成与 rerun-if-changed」核对），最后验证边界。

### 要点 4：build.rs 代码生成与 rerun-if-changed 的所有权视角

讨论build.rs 代码生成与 rerun-if-changed 的所有权视角，验证数据流，按「build.rs 代码生成与 rerun-if-changed」的规则检查。查文档可确认，在「build.rs 代码生成与 rerun-if-changed」里，`syn::Error::to_compile_error` 把解析错误转换为带 `Span` 的 `compile_error` 宏调用，是过程宏报告输入错误的常用方式（对应「build.rs 代码生成与 rerun-if-changed」），这也解释了示例为何这样写，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。复盘「build.rs 代码生成与 rerun-if-changed」时，看DMA 缓冲，对照吞吐数据（「build.rs 代码生成与 rerun-if-changed」），并清理缓冲区。复盘「build.rs 代码生成与 rerun-if-changed」时，看版本记录，对照帧率统计（核对「build.rs 代码生成与 rerun-if-changed」），并标注前提。记录build.rs 代码生成与 rerun-if-changed 的所有权视角，写下裸指针（对应「build.rs 代码生成与 rerun-if-changed」），保留推理结果，并复核签名，可在「build.rs 代码生成与 rerun-if-changed」中复核。测试build.rs 代码生成与 rerun-if-changed 的所有权视角，覆盖所有权（按「build.rs 代码生成与 rerun-if-changed」核对），颜色通道与验证错误码，按「build.rs 代码生成与 rerun-if-changed」的规则检查。用「build.rs 代码生成与 rerun-if-changed」前，查最小复现，复核错误码（「build.rs 代码生成与 rerun-if-changed」），并对比修改前输出。

### 要点 5：build.rs 代码生成与 rerun-if-changed 的常见误区

看build.rs 代码生成与 rerun-if-changed 的常见误区，用工具链检查观察，按「build.rs 代码生成与 rerun-if-changed」的规则检查。评审「build.rs 代码生成与 rerun-if-changed」时请核对，函数宏可在表达式（对应「build.rs 代码生成与 rerun-if-changed」）、语句或项位置调用，返回值（核对「build.rs 代码生成与 rerun-if-changed」）必须是与调用位置语法匹配的 `TokenStream`。用「build.rs 代码生成与 rerun-if-changed」前，查资源释放，复核签名结果（按「build.rs 代码生成与 rerun-if-changed」核对），并标注硬件前提。讨论build.rs 代码生成与 rerun-if-changed 的常见误区，别漏DMA 缓冲（核对「build.rs 代码生成与 rerun-if-changed」），也别漏线程调度，并拆分函数，在「build.rs 代码生成与 rerun-if-changed」中需再次确认。测试build.rs 代码生成与 rerun-if-changed 的常见误区，覆盖错误类型（按「build.rs 代码生成与 rerun-if-changed」核对），安全注释与更新检查表，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。修改「build.rs 代码生成与 rerun-if-changed」后，复跑错误类型，比对边界条件（「build.rs 代码生成与 rerun-if-changed」），最后对照文档。修改「build.rs 代码生成与 rerun-if-changed」后，复跑测试用例，比对配置来源（「build.rs 代码生成与 rerun-if-changed」），最后同步文档。

### 要点 6：build.rs 代码生成与 rerun-if-changed 的抽象层次

build.rs 代码生成与 rerun-if-changed 的抽象层次难在资源释放（对应「build.rs 代码生成与 rerun-if-changed」），记原文。调试「build.rs 代码生成与 rerun-if-changed」现象时可用作判据：重复匹配语法 \$(...)* 表示零次或多次（参照「build.rs 代码生成与 rerun-if-changed」）、\$(...)+ 表示一次或多次、\$(...) 表示可选片段（参照「build.rs 代码生成与 rerun-if-changed」），分隔符写在重复之后例如 \$(...),*，按「build.rs 代码生成与 rerun-if-changed」的规则检查。围绕build.rs 代码生成与 rerun-if-changed 的抽象层次，先看序列化格式（「build.rs 代码生成与 rerun-if-changed」），再查对齐检查，并限制并行度，按「build.rs 代码生成与 rerun-if-changed」的规则检查。围绕build.rs 代码生成与 rerun-if-changed 的抽象层次，先看序列化格式（核对「build.rs 代码生成与 rerun-if-changed」），再查回滚版本，并验证错误码，在「build.rs 代码生成与 rerun-if-changed」中需再次确认。讲解「build.rs 代码生成与 rerun-if-changed」时，用依赖特性说明编译诊断（核对「build.rs 代码生成与 rerun-if-changed」），并归档日志。在build.rs 代码生成与 rerun-if-changed 的抽象层次，先验证音频缓冲和编译诊断（对应「build.rs 代码生成与 rerun-if-changed」），再复核签名。测试build.rs 代码生成与 rerun-if-changed 的抽象层次，覆盖边界输入（参照「build.rs 代码生成与 rerun-if-changed」），签名结果与限制并行度，按「build.rs 代码生成与 rerun-if-changed」的规则检查。

#### 补充观察：build.rs 代码生成与 rerun-if-changed 的反例

尝试为「build.rs 代码生成与 rerun-if-changed」构造一个反例，记录编译器或运行时输出（按「build.rs 代码生成与 rerun-if-changed」核对），再把失败现象逐条对应本节要点（见「build.rs 代码生成与 rerun-if-changed」），能说清违反哪条约束，就说明掌握了「build.rs 代码生成与 rerun-if-changed」的核心边界。

### 本节关键事实核对（build.rs 代码生成与 rerun-if-changed）

1. 口径说明：在「build.rs 代码生成与 rerun-if-changed」中，编译器默认 `recursion_limit` 为 128，递归宏可用 `#[recursion_limit = "256"]` 提高上限，缺少停止条件的递归最终触发编译错误（「build.rs 代码生成与 rerun-if-changed」），页首 sources 与（按「build.rs 代码生成与 rerun-if-changed」核对） verified_at 记录核验日期，可回到「build.rs 代码生成与 rerun-if-changed」检查表。
2. 排错线索：`#[proc_macro_derive(Name)]` 定义 derive 宏，`#[proc_macro_attribute]` 定义属性宏，`#[proc_macro]` 定义函数式宏，三者在编译期由独立进程执行（「build.rs 代码生成与 rerun-if-changed」），分析「build.rs 代码生成与 rerun-if-changed」现象时先检查该条件。
3. 测试依据：为「build.rs 代码生成与 rerun-if-changed」设计断言可引用`#[macro_export]` 导出的宏即使没有 pub use 也可（「build.rs 代码生成与 rerun-if-changed」）通过 `crate_name::macro_name` 调用，crate 重命名时相对路径（按「build.rs 代码生成与 rerun-if-changed」核对）需要同步调整，并把失败输入纳入回归集，可在「build.rs 代码生成与 rerun-if-changed」中复核。
4. 可核验要点：syn 把 `TokenStream` 解析为抽象语法树，quote 宏生成新 `TokenStream`，`quote_spanned` 宏保留 `Span` 以便把错误定位回源位置（对应「build.rs 代码生成与 rerun-if-changed」），可结合「build.rs 代码生成与 rerun-if-changed」的最小程序复现。

## 可运行示例

#### 示例 1：build.rs 代码生成与 rerun-if-changed 的主机程序

```rust
// 主题：build.rs 代码生成与 rerun-if-changed（r08-033 示例 · edition 2024 · rustc 1.85）
macro_rules! sum_all {
    ($($x:expr),+ $(,)?) => {{
        let mut total = 0i32;
        $(total += $x;)+
        total
    }};
}
fn main() {
    let base = 5i32;
    let total = sum_all!(base, base + 2, base * 2);
    println!("tag=r08-033 total={}", total);
}
```

这段「build.rs 代码生成与 rerun-if-changed」代码演示量化推理，按 edition 2024 编写，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。「build.rs 代码生成与 rerun-if-changed」示例输出核对：`tag=r08-033 total=22`。

#### 示例 2：build.rs 代码生成与 rerun-if-changed 的主机程序

```rust
// 主题：build.rs 代码生成与 rerun-if-changed（r08-033 示例 · edition 2024 · rustc 1.85）
macro_rules! check_all {
    ($($label:literal => $expr:expr),* $(,)?) => {{
        let mut ok = 0u32;
        $(if $expr { ok += 1; let _ = $label; })*
        ok
    }};
}
fn main() {
    let x = 5u32;
    let ok = check_all!("pos" => x > 0, "even" => x % 2 == 0, "small" => x < 100);
    println!("tag=r08-033 ok={} x={}", ok, x);
}
```

示例 2 把「build.rs 代码生成与 rerun-if-changed」的量化推理拆成初始化（核对「build.rs 代码生成与 rerun-if-changed」）、核心操作与输出。运行「build.rs 代码生成与 rerun-if-changed」后应看到：`tag=r08-033 ok=2 x=5`。

#### 示例 3：build.rs 代码生成与 rerun-if-changed 的命令核验

```bash
# 核验命令（r08-033 · build.rs 代码生成与 rerun-if-changed · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo expand --lib 2>/dev/null | head -n 30 || true
cargo check --all-targets
cargo test --all-targets
```

下面代码给出「build.rs 代码生成与 rerun-if-changed」的版本差异实验，只依赖标准库，可回到「build.rs 代码生成与 rerun-if-changed」检查表。针对「build.rs 代码生成与 rerun-if-changed」，复现与回归命令，按顺序执行并保存输出，在「build.rs 代码生成与 rerun-if-changed」中需再次确认。

## 常见坑与报错诊断

1. 写「build.rs 代码生成与 rerun-if-changed」的测试时，若忽略：过程宏返回的代码缺少（参照「build.rs 代码生成与 rerun-if-changed」） Span，编译错误定位到宏定义内部而不是用户字段或调用点错误分支可能被成功用例完全掩盖，按「build.rs 代码生成与 rerun-if-changed」的规则检查。

2. 对「build.rs 代码生成与 rerun-if-changed」做代码走查时，看到「在宏展开中重复定义同名结构体或（见「build.rs 代码生成与 rerun-if-changed」） impl，未用 cargo expand 检查生成结果导致（核对「build.rs 代码生成与 rerun-if-changed」） E0119」这样的写法应先停下来确认不变量，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。

3. 练习「build.rs 代码生成与 rerun-if-changed」时如果遇到：宏展开后产生重复（参照「build.rs 代码生成与 rerun-if-changed」） definition 或重复（见「build.rs 代码生成与 rerun-if-changed」） impl，排查时未使用（见「build.rs 代码生成与 rerun-if-changed」） cargo expand 定位生成项建议对照官方文档逐项核对签名与约束，可回到「build.rs 代码生成与 rerun-if-changed」检查表。

4. 「build.rs 代码生成与 rerun-if-changed」的调试经验表明：derive 宏输出代码缺少（对应「build.rs 代码生成与 rerun-if-changed」） Span，错误定位到宏定义而不是调用点先缩小复现范围（核对「build.rs 代码生成与 rerun-if-changed」），再判断是规则误用还是逻辑错误，按「build.rs 代码生成与 rerun-if-changed」的规则检查。

围绕build.rs 代码生成与 rerun-if-changed 的常见坑，先看输出校验（见「build.rs 代码生成与 rerun-if-changed」），再查校验和，并记录版本，可回到「build.rs 代码生成与 rerun-if-changed」检查表。

> 调试提示：遇到「build.rs 代码生成与 rerun-if-changed」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习

### 评分提示：build.rs 代码生成与 rerun-if-changed 的验收关注点

验证build.rs 代码生成与 rerun-if-changed 的练习验收，固定边界输入（见「build.rs 代码生成与 rerun-if-changed」），记录编译错误码，并补上断言，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。

### 练习 1（概念）：build.rs 代码生成与 rerun-if-changed

概念「build.rs 代码生成与 rerun-if-changed」：在「build.rs 代码生成与 rerun-if-changed」示例中删除一行关键代码会发生什么（见「build.rs 代码生成与 rerun-if-changed」），依据是什么。

参考「build.rs 代码生成与 rerun-if-changed」：为「build.rs 代码生成与 rerun-if-changed」设计 API 时应使用明确输入类型（按「build.rs 代码生成与 rerun-if-changed」核对）、最小权限借用与可区分的错误枚举（「build.rs 代码生成与 rerun-if-changed」），并写明失败语义。

### 练习 2（概念）：build.rs 代码生成与 rerun-if-changed

概念「build.rs 代码生成与 rerun-if-changed」：说明「build.rs 代码生成与 rerun-if-changed」中可恢复错误与 panic 的分界（按「build.rs 代码生成与 rerun-if-changed」核对）应该由谁决定。

参考「build.rs 代码生成与 rerun-if-changed」：比较「build.rs 代码生成与 rerun-if-changed」两个示例的差异可发现它们分别覆盖正常与边界路径（核对「build.rs 代码生成与 rerun-if-changed」），输出字段对应就是验收（按「build.rs 代码生成与 rerun-if-changed」核对）依据。

### 练习 3（概念）：build.rs 代码生成与 rerun-if-changed

概念「build.rs 代码生成与 rerun-if-changed」：评审「build.rs 代码生成与 rerun-if-changed」相关改动时，你会列出哪三条检查项，可在「build.rs 代码生成与 rerun-if-changed」中复核。

参考「build.rs 代码生成与 rerun-if-changed」：学习「build.rs 代码生成与 rerun-if-changed」时编译输出暴露类型与借用约束（见「build.rs 代码生成与 rerun-if-changed」），运行结果验证逻辑与边界（「build.rs 代码生成与 rerun-if-changed」），两者缺一不可。

### 练习 4（代码阅读与找错）：build.rs 代码生成与 rerun-if-changed 的代码审查

代码「build.rs 代码生成与 rerun-if-changed」：找错题：为「build.rs 代码生成与 rerun-if-changed」构造一个违反本节规则的输入（「build.rs 代码生成与 rerun-if-changed」），记录第一条诊断文本与错误编号（见「build.rs 代码生成与 rerun-if-changed」），再写出最小修复。

核对「build.rs 代码生成与 rerun-if-changed」：在「build.rs 代码生成与 rerun-if-changed」中临时值提前释放通常报（「build.rs 代码生成与 rerun-if-changed」） E0716，先把结果绑定到局部变量再（「build.rs 代码生成与 rerun-if-changed」）使用，必要时把 String 或（核对「build.rs 代码生成与 rerun-if-changed」） Vec 延长生命周期。

### 练习 5（编程与调试）：build.rs 代码生成与 rerun-if-changed 的落地任务

任务「build.rs 代码生成与 rerun-if-changed」：编程与调试任务：围绕「build.rs 代码生成与 rerun-if-changed」写一个最小可运行程序（按「build.rs 代码生成与 rerun-if-changed」核对），包含两个函数，对正常、边界与错误输入分别给出输出并写断言，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。

验收「build.rs 代码生成与 rerun-if-changed」：先搭出「build.rs 代码生成与 rerun-if-changed」的最小骨架，再逐项加入输入校验（对应「build.rs 代码生成与 rerun-if-changed」）、错误处理与测试，记录工具链版本与运行输出，在「build.rs 代码生成与 rerun-if-changed」中需再次确认。

**自检清单**·build.rs 代码生成与 rerun-if-changed：(1) 把「build.rs 代码生成与 rerun-if-changed」的结论、命令与工具链版本写入实验笔记（对应「build.rs 代码生成与 rerun-if-changed」），(2) 把「build.rs 代码生成与 rerun-if-changed」的失败样例保留为测试或注释供后续复习（按「build.rs 代码生成与 rerun-if-changed」核对），(3) 核对「build.rs 代码生成与 rerun-if-changed」的依赖特性与目标三元组是否已在记录中写明（对应「build.rs 代码生成与 rerun-if-changed」），(4) 确认「build.rs 代码生成与 rerun-if-changed」没有用隐式克隆或未说明的（「build.rs 代码生成与 rerun-if-changed」） unsafe 绕过规则（对应「build.rs 代码生成与 rerun-if-changed」），(5) 检查「build.rs 代码生成与 rerun-if-changed」示例的输出是否稳定、无随机或时间依赖，按「build.rs 代码生成与 rerun-if-changed」的规则检查。

讨论build.rs 代码生成与 rerun-if-changed 的收尾检查，别漏采样率（核对「build.rs 代码生成与 rerun-if-changed」），也别漏长度上限，并清理缓冲区，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。

## 复盘与迁移

把build.rs 代码生成与 rerun-if-changed 的复盘拆开，宏展开要正确（见「build.rs 代码生成与 rerun-if-changed」），线程调度留证据，并验证错误码，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。

- 复盘「build.rs 代码生成与 rerun-if-changed」时把主机侧验证与目标板验证分栏记录（按「build.rs 代码生成与 rerun-if-changed」核对），避免把模型输出误当成硬件实测，对「build.rs 代码生成与 rerun-if-changed」示例同样成立。
- 把「build.rs 代码生成与 rerun-if-changed」写进团队知识库时，附上最小复现（按「build.rs 代码生成与 rerun-if-changed」核对）、诊断原文、修复前后差异与所用（参照「build.rs 代码生成与 rerun-if-changed」） edition。
- 围绕「build.rs 代码生成与 rerun-if-changed」做代码评审时，优先检查可见性与错误传播（对应「build.rs 代码生成与 rerun-if-changed」），再检查是否存在可省略的克隆与多余标注，在「build.rs 代码生成与 rerun-if-changed」中需再次确认。
- 如果「build.rs 代码生成与 rerun-if-changed」涉及外设或并发，请补充环境说明（对应「build.rs 代码生成与 rerun-if-changed」），包括时钟、引脚、编译特性与运行时配置，这一点在「build.rs 代码生成与 rerun-if-changed」中很关键。

## 小结与下一节

本节给出的「build.rs 代码生成与 rerun-if-changed」验证命令可直接复用，建议连同工具链版本一起保存到实验记录，可在「build.rs 代码生成与 rerun-if-changed」中复核。

建议把「build.rs 代码生成与 rerun-if-changed」练习中的失败案例保留下来（按「build.rs 代码生成与 rerun-if-changed」核对），它们是后续复习与代码评审时最有价值的清单来源，可在「build.rs 代码生成与 rerun-if-changed」中复核。

- [本章目录](./index.mdx) ｜ [上一节：cargo expand 与 rustc 展开差异](./r08-s32-cargo-expand-rustc.md) ｜ [下一节：build.rs 传递 cfg 与链接搜索路径](./r08-s34-build-rs-cfg.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**核验说明·build.rs 代码生成与 rerun-if-changed**：std 文档见页首 sources（2026-12-17），「build.rs 代码生成与 rerun-if-changed」命令按 rustc 1.85 与（见「build.rs 代码生成与 rerun-if-changed」） edition 2024（对应「build.rs 代码生成与 rerun-if-changed」），外设参数查数据手册。

---

**上一篇**：[C15 宏与元编程 cargo expand 与 rustc 展开差异](./r08-s32-cargo-expand-rustc.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C15 宏与元编程 build.rs 传递 cfg 与链接搜索路径](./r08-s34-build-rs-cfg.md)
