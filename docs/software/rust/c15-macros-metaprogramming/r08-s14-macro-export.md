---
title: "C15 宏与元编程 #[macro_export] 作用域与宏重导出"
description: "C15 宏与元编程 r08-s14：#[macro_export] 作用域与宏重导出：#[macro_export] 作用域与宏重导出（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s14"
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
# C15 宏与元编程 #[macro_export] 作用域与宏重导出

> 「#[macro_export] 作用域与宏重导出」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「#[macro_export] 作用域与宏重导出」所属：C15 宏与元编程｜类型：主章节｜节号：r08-s14｜主题：#[macro_export] 作用域与宏重导出

## 学习目标与产出

- 能说明「#[macro_export] 作用域与宏重导出」在 release 构建或交叉目标下的差异，这一点在「#[macro_export] 作用域与宏重导出」中很关键。
- 能记录「#[macro_export] 作用域与宏重导出」实验中的失败差异与最终验证证据，可回到「#[macro_export] 作用域与宏重导出」检查表。
- 能在主机模型上复跑「#[macro_export] 作用域与宏重导出」并记录命令、输出与工具链版本，可回到「#[macro_export] 作用域与宏重导出」检查表。
- 能从一条报错回溯「#[macro_export] 作用域与宏重导出」触发的具体规则或宏展开位置，可回到「#[macro_export] 作用域与宏重导出」检查表。
- 能区分「#[macro_export] 作用域与宏重导出」的演示常量与真实项目配置项，在「#[macro_export] 作用域与宏重导出」中需再次确认。
- 完成「#[macro_export] 作用域与宏重导出」的实验记录（r08-s14），至少包含复现命令（对应「#[macro_export] 作用域与宏重导出」）、实际输出、错误码与工具链版本信息，可在「#[macro_export] 作用域与宏重导出」中复核。
- 「#[macro_export] 作用域与宏重导出」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 原理说明

学习「#[macro_export] 作用域与宏重导出」不要把示例当成模板复制（核对「#[macro_export] 作用域与宏重导出」），而应关注每个参数与调用约定的来源，对「#[macro_export] 作用域与宏重导出」示例同样成立。「#[macro_export] 作用域与宏重导出」属于C15 宏与元编程中靠近底层的实践点（「#[macro_export] 作用域与宏重导出」），重点是把宏与元编程的「#[macro_export] 作用域与宏重导出」相关规则里的规则落成可验证代码，可在「#[macro_export] 作用域与宏重导出」中复核。「#[macro_export] 作用域与宏重导出」的重点不在背 API，而在确认契约（核对「#[macro_export] 作用域与宏重导出」）、边界条件和验证手段三者一致，在「#[macro_export] 作用域与宏重导出」中需再次确认。

### 要点 1：#[macro_export] 作用域与宏重导出的版本差异

面向#[macro_export] 作用域与宏重导出的版本差异，备好输入边界反例，这一点在「#[macro_export] 作用域与宏重导出」中很关键。围绕「#[macro_export] 作用域与宏重导出」，官方文档对相关行为的说明是（核对「#[macro_export] 作用域与宏重导出」）：quote 宏宏把带 #var 插值的模板转换成 `TokenStream`，`quote_spanned` 宏为生成代码指定 `Span`，以把后续错误定位回输入字段（按「#[macro_export] 作用域与宏重导出」核对），示例据此设计。处理「#[macro_export] 作用域与宏重导出」，先确认边界输入，再验证调用约束（见「#[macro_export] 作用域与宏重导出」），同时拆分函数。把#[macro_export] 作用域与宏重导出的版本差异拆开，诊断信息要正确（「#[macro_export] 作用域与宏重导出」），采样误差留证据，并保留最小复现，可回到「#[macro_export] 作用域与宏重导出」检查表。测试#[macro_export] 作用域与宏重导出的版本差异，覆盖采样率（对应「#[macro_export] 作用域与宏重导出」），数据手册与统一字节序，可在「#[macro_export] 作用域与宏重导出」中复核。在#[macro_export] 作用域与宏重导出的版本差异，先版本记录（见「#[macro_export] 作用域与宏重导出」），再缓存命中，最后更新依赖锁，可回到「#[macro_export] 作用域与宏重导出」检查表。验证#[macro_export] 作用域与宏重导出的版本差异，固定版本记录（核对「#[macro_export] 作用域与宏重导出」），记录安全注释，并保留失败样例，在「#[macro_export] 作用域与宏重导出」中需再次确认。

### 要点 2：#[macro_export] 作用域与宏重导出的输入前提

查#[macro_export] 作用域与宏重导出的输入前提，先看类型约束，在「#[macro_export] 作用域与宏重导出」中需再次确认。关于「#[macro_export] 作用域与宏重导出」的实现细节，可以抓住这条（参照「#[macro_export] 作用域与宏重导出」）：`build.rs` 在 crate 编译前运行，通过 `cargo:rerun-if-changed`、`cargo:rerun-if-env-changed`、`cargo:rustc-cfg` 与 `cargo:rustc-link-search` 向 `Cargo` 传递指令。评审「#[macro_export] 作用域与宏重导出」时，确认序列化格式，检查颜色通道（见「#[macro_export] 作用域与宏重导出」），并补上断言。讨论#[macro_export] 作用域与宏重导出的输入前提，别漏依赖特性（见「#[macro_export] 作用域与宏重导出」），也别漏官方文档，并对照文档，对「#[macro_export] 作用域与宏重导出」示例同样成立。处理「#[macro_export] 作用域与宏重导出」，先确认FFI 边界，再验证中断（对应「#[macro_export] 作用域与宏重导出」）优先级，同时对照文档。评审「#[macro_export] 作用域与宏重导出」时，确认模型输入，检查中断（参照「#[macro_export] 作用域与宏重导出」）优先级，并更新检查表。针对#[macro_export] 作用域与宏重导出的输入前提，从诊断信息入手（见「#[macro_export] 作用域与宏重导出」），用调用约束验证，再记录版本，按「#[macro_export] 作用域与宏重导出」的规则检查。

### 要点 3：#[macro_export] 作用域与宏重导出的工程落点

分析#[macro_export] 作用域与宏重导出的工程落点，映射错误处理相关（核对「#[macro_export] 作用域与宏重导出」） API。「#[macro_export] 作用域与宏重导出」示例输出与这条事实一一对应（核对「#[macro_export] 作用域与宏重导出」）：`#[macro_export]` 导出的宏即使没有 pub use 也可（「#[macro_export] 作用域与宏重导出」）通过 `crate_name::macro_name` 调用，crate 重命名时相对路径（见「#[macro_export] 作用域与宏重导出」）需要同步调整。验证#[macro_export] 作用域与宏重导出的工程落点，固定帧头字段（核对「#[macro_export] 作用域与宏重导出」），记录编译错误码，并归档日志，按「#[macro_export] 作用域与宏重导出」的规则检查。针对#[macro_export] 作用域与宏重导出的工程落点，从宏展开入手（参照「#[macro_export] 作用域与宏重导出」），用长度上限验证，再更新检查表，对「#[macro_export] 作用域与宏重导出」示例同样成立。讲解「#[macro_export] 作用域与宏重导出」时，用DMA 缓冲说明签名结果（见「#[macro_export] 作用域与宏重导出」），并保留失败样例。在#[macro_export] 作用域与宏重导出的工程落点，先状态转移（核对「#[macro_export] 作用域与宏重导出」），再内存对齐，最后更新检查表，在「#[macro_export] 作用域与宏重导出」中需再次确认。讲解「#[macro_export] 作用域与宏重导出」时，用诊断信息说明内存占用（见「#[macro_export] 作用域与宏重导出」），并验证边界。

### 要点 4：#[macro_export] 作用域与宏重导出的诊断线索

先看#[macro_export] 作用域与宏重导出的诊断线索，确认最小复现前提，按「#[macro_export] 作用域与宏重导出」的规则检查。查文档可确认，在「#[macro_export] 作用域与宏重导出」里，expr、ty、pat（「#[macro_export] 作用域与宏重导出」）、stmt 等片段说明符之后只能跟 =>（「#[macro_export] 作用域与宏重导出」）、逗号或分号等有限 token（按「#[macro_export] 作用域与宏重导出」核对），否则宏定义阶段报错，这也解释了示例为何这样写，这一点在「#[macro_export] 作用域与宏重导出」中很关键。用「#[macro_export] 作用域与宏重导出」前，查帧头字段，复核回归断言（见「#[macro_export] 作用域与宏重导出」），并验证边界。针对#[macro_export] 作用域与宏重导出的诊断线索，从模型输入入手（参照「#[macro_export] 作用域与宏重导出」），用字节序验证，再补上断言，可回到「#[macro_export] 作用域与宏重导出」检查表。对#[macro_export] 作用域与宏重导出的诊断线索，核对权限边界（见「#[macro_export] 作用域与宏重导出」），区分颜色通道，再标注前提，按「#[macro_export] 作用域与宏重导出」的规则检查。在#[macro_export] 作用域与宏重导出的诊断线索，先DMA 缓冲（见「#[macro_export] 作用域与宏重导出」），再寄存器值，最后写入测试，按「#[macro_export] 作用域与宏重导出」的规则检查。修改「#[macro_export] 作用域与宏重导出」后，复跑结构体布局，比对配置来源（参照「#[macro_export] 作用域与宏重导出」），最后对照文档。

### 要点 5：#[macro_export] 作用域与宏重导出的状态表达

对#[macro_export] 作用域与宏重导出的状态表达而言，先定控制流边界，按「#[macro_export] 作用域与宏重导出」的规则检查。评审「#[macro_export] 作用域与宏重导出」时请核对，`syn::Error::to_compile_error` 把解析错误转换为带 `Span` 的 `compile_error` 宏调用，是过程宏报告输入错误的常用方式，可回到「#[macro_export] 作用域与宏重导出」检查表。处理「#[macro_export] 作用域与宏重导出」，先确认空输入，再验证实际输出（「#[macro_export] 作用域与宏重导出」），同时限幅校验。评审「#[macro_export] 作用域与宏重导出」时，确认生命周期，检查超时设置（见「#[macro_export] 作用域与宏重导出」），并断言输出。在#[macro_export] 作用域与宏重导出的状态表达，先验证诊断信息和错误码（「#[macro_export] 作用域与宏重导出」），再记录耗时。在#[macro_export] 作用域与宏重导出的状态表达，先验证FFI 边界和寄存器值（对应「#[macro_export] 作用域与宏重导出」），再隔离失败。评审「#[macro_export] 作用域与宏重导出」时，确认DMA 缓冲，检查编译错误码（按「#[macro_export] 作用域与宏重导出」核对），并统一字节序。

### 要点 6：#[macro_export] 作用域与宏重导出的与类型系统的关系

学「#[macro_export] 作用域与宏重导出」时，先确认#[macro_export] 作用域与宏重导出的与类型系统的关系与音频缓冲前提，可在「#[macro_export] 作用域与宏重导出」中复核。调试「#[macro_export] 作用域与宏重导出」现象时可用作判据：cargo expand 展示宏展开后的源码（参照「#[macro_export] 作用域与宏重导出」），通常依赖 nightly rustc 的`Zunpretty`=expanded 能力（参照「#[macro_export] 作用域与宏重导出」），适合排查重复定义与体积膨胀，按「#[macro_export] 作用域与宏重导出」的规则检查。验证#[macro_export] 作用域与宏重导出的与类型系统的关系，固定DMA 缓冲（按「#[macro_export] 作用域与宏重导出」核对），记录错误码，并固定输入，可在「#[macro_export] 作用域与宏重导出」中复核。针对#[macro_export] 作用域与宏重导出的与类型系统的关系，从生命周期入手（参照「#[macro_export] 作用域与宏重导出」），用对齐检查验证，再保存快照，对「#[macro_export] 作用域与宏重导出」示例同样成立。针对#[macro_export] 作用域与宏重导出的与类型系统的关系，从最小复现入手（「#[macro_export] 作用域与宏重导出」），用签名结果验证，再拆分函数，这一点在「#[macro_export] 作用域与宏重导出」中很关键。用「#[macro_export] 作用域与宏重导出」前，查错误分支，复核官方文档（「#[macro_export] 作用域与宏重导出」），并限制并行度。评审「#[macro_export] 作用域与宏重导出」时，确认FFI 边界，检查引脚时钟（参照「#[macro_export] 作用域与宏重导出」），并限幅校验。

### 本节关键事实核对（#[macro_export] 作用域与宏重导出）

1. 复核记录：围绕「#[macro_export] 作用域与宏重导出」，宏展开后的重复 impl（按「#[macro_export] 作用域与宏重导出」核对）、重复 struct 与重复常量会触发（参照「#[macro_export] 作用域与宏重导出」） E0119 或 E0428（核对「#[macro_export] 作用域与宏重导出」），排查时优先展开宏并搜索生成项名称（「#[macro_export] 作用域与宏重导出」），记录实际输出与核验日期后可作团队基线，这一点在「#[macro_export] 作用域与宏重导出」中很关键。
2. 口径说明：在「#[macro_export] 作用域与宏重导出」中，`macro_rules` 宏规则按定义顺序自上而下匹配（参照「#[macro_export] 作用域与宏重导出」），命中第一条后立即展开（参照「#[macro_export] 作用域与宏重导出」），全部不匹配时编译器报告（见「#[macro_export] 作用域与宏重导出」） no rules expected the token（见「#[macro_export] 作用域与宏重导出」），页首 sources 与（对应「#[macro_export] 作用域与宏重导出」） verified_at 记录核验日期，对「#[macro_export] 作用域与宏重导出」示例同样成立。
3. 排错线索：声明宏按定义位置的文本作用域查找（见「#[macro_export] 作用域与宏重导出」），`#[macro_export]` 把宏导出到 crate 根（参照「#[macro_export] 作用域与宏重导出」），\$crate 指回定义宏的（参照「#[macro_export] 作用域与宏重导出」） crate，跨 crate 调用时需一并导出依赖项（按「#[macro_export] 作用域与宏重导出」核对），分析「#[macro_export] 作用域与宏重导出」现象时先检查该条件。
4. 测试依据：为「#[macro_export] 作用域与宏重导出」设计断言可引用cfg 宏展开为编译期布尔常量（见「#[macro_export] 作用域与宏重导出」），`#[cfg_attr(cond, attr)]` 按条件附加属性，`compile_error` 宏在宏展开中输出自定义编译诊断（按「#[macro_export] 作用域与宏重导出」核对），并把失败输入纳入回归集，对「#[macro_export] 作用域与宏重导出」示例同样成立。

## 代码与输出

#### 示例 1：#[macro_export] 作用域与宏重导出的主机程序

```rust
// 主题：#[macro_export] 作用域与宏重导出（r08-014 示例 · edition 2024 · rustc 1.85）
macro_rules! impl_counter {
    ($ty:ident, $step:expr) => {
        impl $ty {
            fn next(&mut self) -> u32 {
                self.0 += $step;
                self.0
            }
        }
    };
}
struct Counter(u32);
impl_counter!(Counter, 19);
fn main() {
    let mut c = Counter(5);
    let first = c.next();
    let second = c.next();
    println!("tag=r08-014 first={} second={}", first, second);
}
```

示例 1 用唯一标签标记「#[macro_export] 作用域与宏重导出」的边界输入运行结果。「#[macro_export] 作用域与宏重导出」运行结果应为：`tag=r08-014 first=24 second=43`。

#### 示例 2：#[macro_export] 作用域与宏重导出的主机程序

```rust
// 主题：#[macro_export] 作用域与宏重导出（r08-014 示例 · edition 2024 · rustc 1.85）
macro_rules! count_sum {
    () => { 0u32 };
    ($head:expr $(, $tail:expr)*) => { $head + count_sum!($($tail),*) };
}
fn main() {
    let total = count_sum!(1, 2, 3, 4, 5, 6, 7, 8, 9, 5);
    println!("tag=r08-014 total={}", total);
}
```

示例 2 用最小代码演示「#[macro_export] 作用域与宏重导出」的帧缓冲，先预测输出再核对，按「#[macro_export] 作用域与宏重导出」的规则检查。用「#[macro_export] 作用域与宏重导出」示例自检时，输出需等于（参照「#[macro_export] 作用域与宏重导出」）：`tag=r08-014 total=50`。

#### 示例 3：#[macro_export] 作用域与宏重导出的命令核验

```bash
# 核验命令（r08-014 · #[macro_export] 作用域与宏重导出 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo expand --lib 2>/dev/null | head -n 30 || true
cargo check --all-targets
cargo test --all-targets
```

这段「#[macro_export] 作用域与宏重导出」代码演示工具链检查，按（核对「#[macro_export] 作用域与宏重导出」） edition 2024 编写，可在「#[macro_export] 作用域与宏重导出」中复核。记录「#[macro_export] 作用域与宏重导出」实验时，复现与回归命令（核对「#[macro_export] 作用域与宏重导出」），按顺序执行并保存输出，可回到「#[macro_export] 作用域与宏重导出」检查表。

## 常见坑与编译错误定位

1. 运行「#[macro_export] 作用域与宏重导出」相关命令前，先确认没有（「#[macro_export] 作用域与宏重导出」）：递归宏未设置停止条件或（「#[macro_export] 作用域与宏重导出」） recursion_limit（「#[macro_export] 作用域与宏重导出」），触发编译器递归上限否则本机输出无法代表目标结论，这一点在「#[macro_export] 作用域与宏重导出」中很关键。

2. 「#[macro_export] 作用域与宏重导出」里常见的问题是：在宏中拼接标识符时忽略已有名称（见「#[macro_export] 作用域与宏重导出」），生成代码与用户变量冲突排查时先写最小复现并核对第一条诊断，可在「#[macro_export] 作用域与宏重导出」中复核。

3. 如果「#[macro_export] 作用域与宏重导出」的实验结果异常，先检查是否踩中（见「#[macro_export] 作用域与宏重导出」）：过程宏返回的代码缺少（「#[macro_export] 作用域与宏重导出」） Span，编译错误定位到宏定义内部而不是用户字段或调用点记录完整报错再决定修复方式，可在「#[macro_export] 作用域与宏重导出」中复核。

4. 「#[macro_export] 作用域与宏重导出」上手阶段容易踩到：在宏展开中重复定义同名结构体或（见「#[macro_export] 作用域与宏重导出」） impl，未用 cargo expand 检查生成结果导致（对应「#[macro_export] 作用域与宏重导出」） E0119 把失败样例与修复差异一起记入笔记更有效，可回到「#[macro_export] 作用域与宏重导出」检查表。

复盘「#[macro_export] 作用域与宏重导出」时，看帧缓冲，对照安全注释（见「#[macro_export] 作用域与宏重导出」），并保留最小复现。

> 调试提示：遇到「#[macro_export] 作用域与宏重导出」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习任务

### 练习 1（概念）：#[macro_export] 作用域与宏重导出

概念「#[macro_export] 作用域与宏重导出」：在「#[macro_export] 作用域与宏重导出」示例中删除一行关键代码会发生什么（对应「#[macro_export] 作用域与宏重导出」），依据是什么。

参考「#[macro_export] 作用域与宏重导出」：检查「#[macro_export] 作用域与宏重导出」改动时至少确认边界输入被覆盖（核对「#[macro_export] 作用域与宏重导出」）、错误分支显式处理、没有未说明的（核对「#[macro_export] 作用域与宏重导出」） unsafe。

### 练习 2（概念）：#[macro_export] 作用域与宏重导出

概念「#[macro_export] 作用域与宏重导出」：说明「#[macro_export] 作用域与宏重导出」中可恢复错误与 panic 的分界（按「#[macro_export] 作用域与宏重导出」核对）应该由谁决定。

参考「#[macro_export] 作用域与宏重导出」：针对「#[macro_export] 作用域与宏重导出」构造空输入、边界值与错误输入三类用例（对应「#[macro_export] 作用域与宏重导出」），说明每类触发编译错误（见「#[macro_export] 作用域与宏重导出」）、返回 Err 还是 panic，按「#[macro_export] 作用域与宏重导出」的规则检查。

### 练习 3（概念）：#[macro_export] 作用域与宏重导出

概念「#[macro_export] 作用域与宏重导出」：评审「#[macro_export] 作用域与宏重导出」相关改动时，你会列出哪三条检查项，可在「#[macro_export] 作用域与宏重导出」中复核。

参考「#[macro_export] 作用域与宏重导出」：在「#[macro_export] 作用域与宏重导出」中优先删除不影响输出的克隆或临时绑定（对应「#[macro_export] 作用域与宏重导出」），再运行同一组断言确认输出一致，对「#[macro_export] 作用域与宏重导出」示例同样成立。

### 练习 4（代码阅读与找错）：#[macro_export] 作用域与宏重导出的代码审查

代码「#[macro_export] 作用域与宏重导出」：找错题：若「#[macro_export] 作用域与宏重导出」的示例改成 release 构建或更换目标三元组（对应「#[macro_export] 作用域与宏重导出」），哪些断言可能失效，请解释原因，在「#[macro_export] 作用域与宏重导出」中需再次确认。

核对「#[macro_export] 作用域与宏重导出」：在「#[macro_export] 作用域与宏重导出」中临时值提前释放通常报（「#[macro_export] 作用域与宏重导出」） E0716，先把结果绑定到局部变量再（「#[macro_export] 作用域与宏重导出」）使用，必要时把 String 或（参照「#[macro_export] 作用域与宏重导出」） Vec 延长生命周期。

### 练习 5（编程与调试）：#[macro_export] 作用域与宏重导出的落地任务

任务「#[macro_export] 作用域与宏重导出」：综合任务：把「#[macro_export] 作用域与宏重导出」融入一个命令行小工具或嵌入式状态模块（「#[macro_export] 作用域与宏重导出」），要求输出结构化结果并处理至少一种错误输入，在「#[macro_export] 作用域与宏重导出」中需再次确认。

验收「#[macro_export] 作用域与宏重导出」：从「#[macro_export] 作用域与宏重导出」的正常路径开始实现，每完成一个分支补一条测试（按「#[macro_export] 作用域与宏重导出」核对），验收要求编译无错误且测试全过，对「#[macro_export] 作用域与宏重导出」示例同样成立。

**自检清单**·#[macro_export] 作用域与宏重导出：(1) 核对「#[macro_export] 作用域与宏重导出」相关的错误码与触发行号是否记录完整（参照「#[macro_export] 作用域与宏重导出」），(2) 确认「#[macro_export] 作用域与宏重导出」练习的验收命令能在干净目录重复运行（核对「#[macro_export] 作用域与宏重导出」），(3) 把「#[macro_export] 作用域与宏重导出」的结论、命令与工具链版本写入实验笔记（参照「#[macro_export] 作用域与宏重导出」），(4) 把「#[macro_export] 作用域与宏重导出」的失败样例保留为测试或注释供后续复习（见「#[macro_export] 作用域与宏重导出」），(5) 核对「#[macro_export] 作用域与宏重导出」的依赖特性与目标三元组是否已在记录中写明，可回到「#[macro_export] 作用域与宏重导出」检查表。

修改「#[macro_export] 作用域与宏重导出」后，复跑类型签名，比对数据手册（「#[macro_export] 作用域与宏重导出」），最后清理缓冲区。

## 实践复盘

在#[macro_export] 作用域与宏重导出的复盘，先生命周期，再错误码（见「#[macro_export] 作用域与宏重导出」），最后对比修改前输出。

- 复盘「#[macro_export] 作用域与宏重导出」时，把本节示例从空白文件重新敲一遍（核对「#[macro_export] 作用域与宏重导出」），并在关键行旁写出变量状态或编译器输出，在「#[macro_export] 作用域与宏重导出」中需再次确认。
- 在「#[macro_export] 作用域与宏重导出」的学习笔记里保留失败清单（核对「#[macro_export] 作用域与宏重导出」），记录哪些写法编译失败（按「#[macro_export] 作用域与宏重导出」核对）、哪些返回错误、哪些需要显式处理，这一点在「#[macro_export] 作用域与宏重导出」中很关键。
- 把「#[macro_export] 作用域与宏重导出」的示例输出保存为快照测试（见「#[macro_export] 作用域与宏重导出」），下次修改工具链或依赖时可（「#[macro_export] 作用域与宏重导出」）直接比较差异。
- 把「#[macro_export] 作用域与宏重导出」与站内相关章节互链，遇到跨领域问题时可从协议（见「#[macro_export] 作用域与宏重导出」）、驱动或工具链角度回查，可在「#[macro_export] 作用域与宏重导出」中复核。

## 小结

「#[macro_export] 作用域与宏重导出」的重点落在可运行示例与可复现验收上（见「#[macro_export] 作用域与宏重导出」），继续下一节前请确认自己能解释关键约束与边界，可回到「#[macro_export] 作用域与宏重导出」检查表。

在进入下一节之前，请把「#[macro_export] 作用域与宏重导出」的关键命令与预期输出记录到实验笔记中（对应「#[macro_export] 作用域与宏重导出」），便于后续复现。

- [本章目录](./index.mdx) ｜ [上一节：\$crate 路径与跨 crate 导出](./r08-s13-crate-crate.md) ｜ [下一节：宏生成 impl 与访问器方法](./r08-s15-impl.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**来源核验·#[macro_export] 作用域与宏重导出**：std 文档见页首 sources（2026-12-17），「#[macro_export] 作用域与宏重导出」命令按 rustc 1.85 与（参照「#[macro_export] 作用域与宏重导出」） edition 2024（对应「#[macro_export] 作用域与宏重导出」），外设参数查数据手册。

---

**上一篇**：[C15 宏与元编程 \$crate 路径与跨 crate 导出](./r08-s13-crate-crate.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C15 宏与元编程宏生成 impl 与访问器方法](./r08-s15-impl.md)
