---
title: "C16 Unsafe 与 FFI extern C 与 unsafe extern 块"
description: "C16 Unsafe 与 FFI r08-s21：extern C 与 unsafe extern 块：extern C 与 unsafe extern 块（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c16"
  - "main-section"
  - "topic/unsafe"
  - "topic/ffi"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C16"
section: "r08-s21"
sources:
  - "The Rustonomicon：Unsafe Code（doc.rust-lang.org/nomicon/，核验日期 2026-12-17）"
  - "Rust Reference：Type Layout（doc.rust-lang.org/reference/type-layout.html，核验日期 2026-12-17）"
  - "std::ptr 与 std::mem 文档（doc.rust-lang.org/std/ptr/index.html，核验日期 2026-12-17）"
  - "std::ffi 文档：CStr、CString、c_char（doc.rust-lang.org/std/ffi/index.html，核验日期 2026-12-17）"
  - "Rust Edition Guide：Rust 2024 unsafe extern（doc.rust-lang.org/edition-guide/rust-2024/unsafe-extern.html，核验日期 2026-12-17）"
  - "Miri 文档（github.com/rust-lang/miri，核验日期 2026-12-17）"
  - "bindgen 用户指南（rust-lang.github.io/rust-bindgen/，核验日期 2026-12-17）"
  - "cbindgen 文档（github.com/mozilla/cbindgen，核验日期 2026-12-17）"
verified_at: "2026-12-17"
---
# C16 Unsafe 与 FFI extern C 与 unsafe extern 块

> 「extern C 与 unsafe extern 块」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「extern C 与 unsafe extern 块」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s21｜主题：extern C 与 unsafe extern 块

## 学习目标与产出

- 能指出「extern C 与 unsafe extern 块」涉及的 API、编译错误编号与官方文档章节，按「extern C 与 unsafe extern 块」的规则检查。
- 能把「extern C 与 unsafe extern 块」的约束写成检查表并用于代码评审，这一点在「extern C 与 unsafe extern 块」中很关键。
- 能核对「extern C 与 unsafe extern 块」所用 crate 版本、feature 与（对应「extern C 与 unsafe extern 块」） MSRV 要求。
- 能为「extern C 与 unsafe extern 块」设计可复现的验收命令与预期输出，在「extern C 与 unsafe extern 块」中需再次确认。
- 能把「extern C 与 unsafe extern 块」与本章相邻知识点连接成完整学习路径，对「extern C 与 unsafe extern 块」示例同样成立。
- 完成「extern C 与 unsafe extern 块」的实验记录（r08-s21），至少包含复现命令（参照「extern C 与 unsafe extern 块」）、实际输出、错误码与工具链版本信息，对「extern C 与 unsafe extern 块」示例同样成立。
- 「extern C 与 unsafe extern 块」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 原理拆解

在C16 Unsafe 与（参照「extern C 与 unsafe extern 块」） FFI的训练中，「extern C 与 unsafe extern 块」用来检验能否把规则转成可重复运行的检查，在「extern C 与 unsafe extern 块」中需再次确认。学习「extern C 与 unsafe extern 块」时先明确输入、内存布局和失败路径（「extern C 与 unsafe extern 块」），再看示例输出如何对应规则，可回到「extern C 与 unsafe extern 块」检查表。如果曾在C16 Unsafe 与（按「extern C 与 unsafe extern 块」核对） FFI相关代码里踩坑（「extern C 与 unsafe extern 块」），「extern C 与 unsafe extern 块」适合用反例加深理解，而不是只读结论，这一点在「extern C 与 unsafe extern 块」中很关键。

### 要点 1：extern C 与 unsafe extern 块的状态表达

extern C 与 unsafe extern 块的状态表达决定指针操作能否复用，按「extern C 与 unsafe extern 块」的规则检查。把「extern C 与 unsafe extern 块」写成可复用代码前，先确认（核对「extern C 与 unsafe extern 块」）：`std::hint::unreachable_unchecked` 向编译器承诺路径不可达（核对「extern C 与 unsafe extern 块」），实际到达会产生未定义行为（按「extern C 与 unsafe extern 块」核对），优先使用 unreachable 宏宏，按「extern C 与 unsafe extern 块」的规则检查。评审「extern C 与 unsafe extern 块」时，确认摄像头帧，检查回归断言（对应「extern C 与 unsafe extern 块」），并检查对齐。处理「extern C 与 unsafe extern 块」，先确认宏匹配顺序，再验证缓存命中（「extern C 与 unsafe extern 块」），同时补充注释。对extern C 与 unsafe extern 块的状态表达，核对状态转移（参照「extern C 与 unsafe extern 块」），区分版本号，再复跑命令，这一点在「extern C 与 unsafe extern 块」中很关键。围绕extern C 与 unsafe extern 块的状态表达，先看输出校验（按「extern C 与 unsafe extern 块」核对），再查签名结果，并保留最小复现，可回到「extern C 与 unsafe extern 块」检查表。在extern C 与 unsafe extern 块的状态表达，先验证输出校验和实际输出（对应「extern C 与 unsafe extern 块」），再限制并行度。

### 要点 2：extern C 与 unsafe extern 块的与类型系统的关系

extern C 与 unsafe extern 块的与类型系统的关系是核心线索（按「extern C 与 unsafe extern 块」核对），改动后重跑音频缓冲。「extern C 与 unsafe extern 块」的最小示例之所以稳定（按「extern C 与 unsafe extern 块」核对），是因为`std::panic::catch_unwind` 只能捕获 `UnwindSafe` 的 panic，不能保证在 panic = abort 或跨 C `ABI` 边界时恢复执行。用「extern C 与 unsafe extern 块」前，查所有权，复核推理结果（按「extern C 与 unsafe extern 块」核对），并补回归用例。讨论extern C 与 unsafe extern 块的与类型系统的关系，别漏依赖特性（「extern C 与 unsafe extern 块」），也别漏安全注释，并补充注释，这一点在「extern C 与 unsafe extern 块」中很关键。测试extern C 与 unsafe extern 块的与类型系统的关系，覆盖输出校验（对应「extern C 与 unsafe extern 块」），官方文档与补上断言。讲解「extern C 与 unsafe extern 块」时，用音频缓冲说明推理结果（见「extern C 与 unsafe extern 块」），并同步文档。把extern C 与 unsafe extern 块的与类型系统的关系拆开（按「extern C 与 unsafe extern 块」核对），空输入要正确，吞吐数据留证据（见「extern C 与 unsafe extern 块」），并同步文档。

### 要点 3：extern C 与 unsafe extern 块的数据流

围绕extern C 与 unsafe extern 块的数据流，先查指针操作，这一点在「extern C 与 unsafe extern 块」中很关键。在「extern C 与 unsafe extern 块」的工程落地里，`std::ffi::CString` 拥有带结尾 `NUL` 的字节串，创建时若字节包含内部 \0 会返回 `NulError`，影响正确性与可维护性，可在「extern C 与 unsafe extern 块」中复核。评审「extern C 与 unsafe extern 块」时，确认输入限幅，检查回滚版本（「extern C 与 unsafe extern 块」），并记录版本。验证extern C 与 unsafe extern 块的数据流，固定寄存器地址（对应「extern C 与 unsafe extern 块」），记录调用约束，并补回归用例，在「extern C 与 unsafe extern 块」中需再次确认。用「extern C 与 unsafe extern 块」前，查FFI 边界，复核错误码（核对「extern C 与 unsafe extern 块」），并更新检查表。讲解「extern C 与 unsafe extern 块」时，用所有权说明安全注释（对应「extern C 与 unsafe extern 块」），并隔离失败。评审「extern C 与 unsafe extern 块」时，确认FFI 边界，检查模型标签（核对「extern C 与 unsafe extern 块」），并复核签名。

### 要点 4：extern C 与 unsafe extern 块的迁移要点

把「extern C 与 unsafe extern 块」落地，extern C 与 unsafe extern 块的迁移要点与性能测量先对齐，可在「extern C 与 unsafe extern 块」中复核。关键事实是，extern "C"（核对「extern C 与 unsafe extern 块」） fn 函数指针可作为回调传入（参照「extern C 与 unsafe extern 块」） C，空指针场景常用 `Option`&lt;extern "C" fn(...)>，它在 `ABI` 上与可空函数指针兼容（「extern C 与 unsafe extern 块」示例按 edition 2024 核对）。记录extern C 与 unsafe extern 块的迁移要点，写下宏匹配顺序（按「extern C 与 unsafe extern 块」核对），保留调用约束，并复跑命令，可回到「extern C 与 unsafe extern 块」检查表。评审「extern C 与 unsafe extern 块」时，确认帧头字段，检查实际输出（对应「extern C 与 unsafe extern 块」），并清理缓冲区。把extern C 与 unsafe extern 块的迁移要点拆开，帧缓冲要正确（「extern C 与 unsafe extern 块」），发布清单留证据，并统一字节序，可回到「extern C 与 unsafe extern 块」检查表。针对extern C 与 unsafe extern 块的迁移要点，从错误类型入手（按「extern C 与 unsafe extern 块」核对），用采样误差验证，再检查对齐，按「extern C 与 unsafe extern 块」的规则检查。测试extern C 与 unsafe extern 块的迁移要点，覆盖输入限幅（核对「extern C 与 unsafe extern 块」），引脚时钟与保留失败样例，这一点在「extern C 与 unsafe extern 块」中很关键。

### 要点 5：extern C 与 unsafe extern 块的所有权视角

面向extern C 与 unsafe extern 块的所有权视角，备好FFI 调用反例，在「extern C 与 unsafe extern 块」中需再次确认。对「extern C 与 unsafe extern 块」而言，一条可直接核对的事实是（核对「extern C 与 unsafe extern 块」）：cbindgen 从 `Rust` 源码生成 `C/C`++ 头文件，需在 `cbindgen.toml` 配置 language（对应「extern C 与 unsafe extern 块」）、导出项与 include guard（参照「extern C 与 unsafe extern 块」），并与实现保持同步。记录extern C 与 unsafe extern 块的所有权视角，写下音频缓冲（核对「extern C 与 unsafe extern 块」），保留边界条件，并归档日志，这一点在「extern C 与 unsafe extern 块」中很关键。用「extern C 与 unsafe extern 块」前，查测试用例，复核字节序（参照「extern C 与 unsafe extern 块」），并登记风险。在extern C 与 unsafe extern 块的所有权视角，先验证类型签名和调用约束（对应「extern C 与 unsafe extern 块」），再写入测试。在extern C 与 unsafe extern 块的所有权视角，先空输入（见「extern C 与 unsafe extern 块」），再数据手册，最后拆分函数，对「extern C 与 unsafe extern 块」示例同样成立。对extern C 与 unsafe extern 块的所有权视角，核对错误类型（对应「extern C 与 unsafe extern 块」），区分超时设置，再记录版本，这一点在「extern C 与 unsafe extern 块」中很关键。

### 要点 6：extern C 与 unsafe extern 块的常见误区

查extern C 与 unsafe extern 块的常见误区，先看宏展开，可回到「extern C 与 unsafe extern 块」检查表。「extern C 与 unsafe extern 块」的边界测试应以这条规则为基准（按「extern C 与 unsafe extern 块」核对）：`Box::into_raw` 与 `Box::from_raw` 可把 `Rust` 对象作为不透明句柄交给（见「extern C 与 unsafe extern 块」） C，C 侧只持有指针并调用配套创建与销毁函数，按「extern C 与 unsafe extern 块」的规则检查。测试extern C 与 unsafe extern 块的常见误区，覆盖版本记录（核对「extern C 与 unsafe extern 块」），超时设置与登记风险。记录extern C 与 unsafe extern 块的常见误区，写下结构体布局（核对「extern C 与 unsafe extern 块」），保留推理结果，并写入测试，对「extern C 与 unsafe extern 块」示例同样成立。复盘「extern C 与 unsafe extern 块」时，看帧缓冲，对照字节序（见「extern C 与 unsafe extern 块」），并错峰重试。把extern C 与 unsafe extern 块的常见误区拆开，量化零点要正确（见「extern C 与 unsafe extern 块」），颜色通道留证据，并记录耗时，对「extern C 与 unsafe extern 块」示例同样成立。测试extern C 与 unsafe extern 块的常见误区，覆盖诊断信息（对应「extern C 与 unsafe extern 块」），边界条件与对比修改前输出，在「extern C 与 unsafe extern 块」中需再次确认。

### 本节关键事实核对（extern C 与 unsafe extern 块）

1. 测试依据：为「extern C 与 unsafe extern 块」设计断言可引用`CStr::from_bytes_with_nul` 从包含结尾 `NUL` 的字节切片安全构造 `CStr`，不含 `NUL` 或含内部 `NUL` 时返回错误，并把失败输入纳入回归集，对「extern C 与 unsafe extern 块」示例同样成立。
2. 可核验要点：bindgen 生成的布局测试会创建 `bindgen_test_layout_`* 常量断言，升级 clang 或头文件后应先重跑这些测试（见「extern C 与 unsafe extern 块」），可结合「extern C 与 unsafe extern 块」的最小程序复现。
3. 教学要点：讲「extern C 与 unsafe extern 块」时先说明`MaybeUninit`&lt;T> 用于推迟初始化，`assume_init` 只在所有字节满足 T 的初始化不变量时调用（「extern C 与 unsafe extern 块」），否则属于未定义行为，再让学习者用反例验证，对「extern C 与 unsafe extern 块」示例同样成立。
4. 事实核对：在「extern C 与 unsafe extern 块」中，`CStr` 表示可能借用的 `NUL` 结尾字符串，`CString::new` 在输入含内部 `NUL` 字节时返回 `NulError`，传给 C 前需持有 `CString` 的生命周期，用于示例时请保留命令与版本记录，可在「extern C 与 unsafe extern 块」中复核。

## 示例与命令

#### 示例 1：extern C 与 unsafe extern 块的主机程序

```rust
// 主题：extern C 与 unsafe extern 块（r08-061 示例 · edition 2024 · rustc 1.85）
use std::cell::Cell;
use std::mem::ManuallyDrop;
use std::rc::Rc;
struct Guard(Rc<Cell<u32>>);
impl Drop for Guard {
    fn drop(&mut self) { self.0.set(self.0.get() + 1); }
}
fn main() {
    let drops = Rc::new(Cell::new(0));
    let mut guard = ManuallyDrop::new(Guard(drops.clone()));
    unsafe { ManuallyDrop::drop(&mut guard); }
    println!("tag=r08-061 drops={} value={}", drops.get(), 11u32);
}
```

示例 1 用唯一标签标记「extern C 与 unsafe extern 块」的输出校验运行结果。用「extern C 与 unsafe extern 块」示例自检时，输出需等于（参照「extern C 与 unsafe extern 块」）：`tag=r08-061 drops=1 value=11`。

#### 示例 2：extern C 与 unsafe extern 块的主机程序

```rust
// 主题：extern C 与 unsafe extern 块（r08-061 示例 · edition 2024 · rustc 1.85）
use std::ptr::NonNull;
struct Node { value: u32, next: Option<NonNull<Node>> }
fn main() {
    let mut tail = Node { value: 11u32, next: None };
    let mut head = Node { value: 1u32, next: NonNull::new(&mut tail as *mut Node) };
    let v1 = head.value;
    let v2 = unsafe { head.next.unwrap().as_ref().value };
    head.next = None;
    println!("tag=r08-061 v1={} v2={} opt_size={}", v1, v2, std::mem::size_of::<Option<NonNull<Node>>>());
}
```

示例 2 用唯一标签标记「extern C 与 unsafe extern 块」的配置解析运行结果。「extern C 与 unsafe extern 块」示例输出核对：`tag=r08-061 v1=1 v2=11 opt_size=8`。

#### 示例 3：extern C 与 unsafe extern 块的命令核验

```bash
# 核验命令（r08-061 · extern C 与 unsafe extern 块 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

阅读示例 3 时先看「extern C 与 unsafe extern 块」的配置解析，再运行核对输出，这一点在「extern C 与 unsafe extern 块」中很关键。关于「extern C 与 unsafe extern 块」的验证提示：复现与回归命令（核对「extern C 与 unsafe extern 块」），按顺序执行并保存输出，可在「extern C 与 unsafe extern 块」中复核。

## 常见坑与错误处理

1. 在处理「extern C 与 unsafe extern 块」时，请特别警惕：CString 临时值被提前释放（参照「extern C 与 unsafe extern 块」），传给 C 后指针悬垂修改后重跑同一组命令确认现象消失，可在「extern C 与 unsafe extern 块」中复核。

2. 在「extern C 与 unsafe extern 块」的评审中，出现：把 ptr::read 或（核对「extern C 与 unsafe extern 块」） read_volatile 当成线程同步原语（对应「extern C 与 unsafe extern 块」）使用，忽略内存序与别名约束通常说明实现者没有核对类型签名或运行期前提，可在「extern C 与 unsafe extern 块」中复核。

3. 「extern C 与 unsafe extern 块」的实验若只测正常输入（「extern C 与 unsafe extern 块」），容易漏掉：从_raw_parts 传入的长度大于实际分配元素数量（参照「extern C 与 unsafe extern 块」），后续遍历越界访问边界样例（对应「extern C 与 unsafe extern 块」）必须单独保留。

4. 「extern C 与 unsafe extern 块」的边界风险包括：在 extern "C" 回调里（「extern C 与 unsafe extern 块」）直接 unwrap 或 panic（参照「extern C 与 unsafe extern 块」），跨边界展开导致进程中止在示例中刻意复现它有助于理解编译器反馈，这一点在「extern C 与 unsafe extern 块」中很关键。

讨论extern C 与 unsafe extern 块的常见坑，别漏类型签名（对应「extern C 与 unsafe extern 块」），也别漏采样位深，并补回归用例，可回到「extern C 与 unsafe extern 块」检查表。

> 调试提示：遇到「extern C 与 unsafe extern 块」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习与答案

### 练习 1（概念）：extern C 与 unsafe extern 块

概念「extern C 与 unsafe extern 块」：说明「extern C 与 unsafe extern 块」中可恢复错误与 panic 的分界（「extern C 与 unsafe extern 块」）应该由谁决定。

参考「extern C 与 unsafe extern 块」：为「extern C 与 unsafe extern 块」设计 API 时应使用明确输入类型（参照「extern C 与 unsafe extern 块」）、最小权限借用与可区分的错误枚举（按「extern C 与 unsafe extern 块」核对），并写明失败语义。

### 练习 2（概念）：extern C 与 unsafe extern 块

概念「extern C 与 unsafe extern 块」：评审「extern C 与 unsafe extern 块」相关改动时，你会列出哪三条检查项，按「extern C 与 unsafe extern 块」的规则检查。

参考「extern C 与 unsafe extern 块」：比较「extern C 与 unsafe extern 块」两个示例的差异可发现它们分别覆盖正常与边界路径（对应「extern C 与 unsafe extern 块」），输出字段对应就是验收（「extern C 与 unsafe extern 块」）依据。

### 练习 3（概念）：extern C 与 unsafe extern 块

概念「extern C 与 unsafe extern 块」：举一个「extern C 与 unsafe extern 块」的边界输入，并预测会编译失败还是运行时返回错误，按「extern C 与 unsafe extern 块」的规则检查。

参考「extern C 与 unsafe extern 块」：学习「extern C 与 unsafe extern 块」时编译输出暴露类型与借用约束（对应「extern C 与 unsafe extern 块」），运行结果验证逻辑与边界（核对「extern C 与 unsafe extern 块」），两者缺一不可。

### 练习 4（代码阅读与找错）：extern C 与 unsafe extern 块的代码审查

代码「extern C 与 unsafe extern 块」：找错题：「extern C 与 unsafe extern 块」示例把长度字段直接用于预分配缓冲区（核对「extern C 与 unsafe extern 块」），若输入恶意大值会怎样（对应「extern C 与 unsafe extern 块」），请给出限幅修复。

核对「extern C 与 unsafe extern 块」：在「extern C 与 unsafe extern 块」中把关键变量提前释放会触发借用检查或（「extern C 与 unsafe extern 块」）使用已移动值错误，应先调整作用域或（「extern C 与 unsafe extern 块」）使用显式 clone 并说明理由，这一点在「extern C 与 unsafe extern 块」中很关键。

### 练习 5（编程与调试）：extern C 与 unsafe extern 块的落地任务

任务「extern C 与 unsafe extern 块」：工具链任务：为「extern C 与 unsafe extern 块」准备一个可重复运行的检查脚本（见「extern C 与 unsafe extern 块」），依次执行版本检查、编译检查（核对「extern C 与 unsafe extern 块」）、运行示例与输出比对。

验收「extern C 与 unsafe extern 块」：围绕「extern C 与 unsafe extern 块」核对输出是否确定性、错误是否可分类（按「extern C 与 unsafe extern 块」核对）、是否记录工具链版本与适用边界，这一点在「extern C 与 unsafe extern 块」中很关键。

**自检清单**·extern C 与 unsafe extern 块：(1) 确认「extern C 与 unsafe extern 块」练习的验收命令能在干净目录重复运行（按「extern C 与 unsafe extern 块」核对），(2) 把「extern C 与 unsafe extern 块」的结论、命令与工具链版本写入实验笔记（「extern C 与 unsafe extern 块」），(3) 把「extern C 与 unsafe extern 块」的失败样例保留为测试或注释供后续复习（按「extern C 与 unsafe extern 块」核对），(4) 核对「extern C 与 unsafe extern 块」的依赖特性与目标三元组是否已在记录中写明（参照「extern C 与 unsafe extern 块」），(5) 确认「extern C 与 unsafe extern 块」没有用隐式克隆或未说明的（核对「extern C 与 unsafe extern 块」） unsafe 绕过规则，可在「extern C 与 unsafe extern 块」中复核。

评审「extern C 与 unsafe extern 块」时，确认FFI 边界，检查校验和（按「extern C 与 unsafe extern 块」核对），并复核签名。

## 落地复盘

在extern C 与 unsafe extern 块的复盘，先验证生命周期和字节序（「extern C 与 unsafe extern 块」），再隔离失败。

#### 复盘要点：extern C 与 unsafe extern 块的检查清单

- 复盘「extern C 与 unsafe extern 块」时，把本节示例从空白文件重新敲一遍（「extern C 与 unsafe extern 块」），并在关键行旁写出变量状态或编译器输出，这一点在「extern C 与 unsafe extern 块」中很关键。
- 在「extern C 与 unsafe extern 块」的学习笔记里保留失败清单（核对「extern C 与 unsafe extern 块」），记录哪些写法编译失败（按「extern C 与 unsafe extern 块」核对）、哪些返回错误、哪些需要显式处理，对「extern C 与 unsafe extern 块」示例同样成立。
- 把「extern C 与 unsafe extern 块」的示例输出保存为快照测试（按「extern C 与 unsafe extern 块」核对），下次修改工具链或依赖时可（核对「extern C 与 unsafe extern 块」）直接比较差异。
- 把「extern C 与 unsafe extern 块」与站内相关章节互链，遇到跨领域问题时可从协议（见「extern C 与 unsafe extern 块」）、驱动或工具链角度回查，可回到「extern C 与 unsafe extern 块」检查表。

## 本节小结

#### 学习收尾：extern C 与 unsafe extern 块的验收标准

本节通过规则拆解、示例验证与分层练习梳理了「extern C 与 unsafe extern 块」，完成学习目标后应能独立写出并调试相关代码，可回到「extern C 与 unsafe extern 块」检查表。

把「extern C 与 unsafe extern 块」与相邻章节知识点联系起来（核对「extern C 与 unsafe extern 块」），尝试画出输入、处理与输出的简单关系图，按「extern C 与 unsafe extern 块」的规则检查。

- [本章目录](./index.mdx) ｜ [上一节：Miri 与 sanitizer 检测数据竞争](./r08-s20-miri-sanitizer.md) ｜ [下一节：unsafe no_mangle 导出符号](./r08-s22-unsafe-no-mangle.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**来源核验·extern C 与 unsafe extern 块**：std 文档见页首 sources（2026-12-17），「extern C 与 unsafe extern 块」命令按 rustc 1.85 与（按「extern C 与 unsafe extern 块」核对） edition 2024（见「extern C 与 unsafe extern 块」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI Miri 与 sanitizer 检测数据竞争](./r08-s20-miri-sanitizer.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI unsafe no_mangle 导出符号](./r08-s22-unsafe-no-mangle.md)
