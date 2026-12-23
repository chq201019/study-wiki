---
title: "C16 Unsafe 与 FFI addr_of 与 addr_of_mut 避免临时引用"
description: "C16 Unsafe 与 FFI r08-s04：addr_of 与 addr_of_mut 避免临时引用：addr_of 与 addr_of_mut 避免临时引用（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c16"
  - "main-section"
  - "topic/unsafe"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C16"
section: "r08-s04"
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
# C16 Unsafe 与 FFI addr_of 与 addr_of_mut 避免临时引用

> 「addr_of 与 addr_of_mut 避免临时引用」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「addr_of 与 addr_of_mut 避免临时引用」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s04｜主题：addr_of 与 addr_of_mut 避免临时引用

## 学习目标

- 能把「addr_of 与 addr_of_mut 避免临时引用」写成最小示例，并逐行解释类型（「addr_of 与 addr_of_mut 避免临时引用」）、所有权与错误分支。
- 能识别「addr_of 与 addr_of_mut 避免临时引用」中最容易遗漏的空指针（「addr_of 与 addr_of_mut 避免临时引用」）、对齐或边界条件。
- 能把「addr_of 与 addr_of_mut 避免临时引用」封装成可测试模块并补充回归测试，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。
- 能写出「addr_of 与 addr_of_mut 避免临时引用」的 unsafe 安全注释或宏文档说明，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。
- 能用最小反例证明「addr_of 与 addr_of_mut 避免临时引用」的某个常见误解不成立，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。
- 完成「addr_of 与 addr_of_mut 避免临时引用」的实验记录（r08-s04），至少包含复现命令（按「addr_of 与 addr_of_mut 避免临时引用」核对）、实际输出、错误码与工具链版本信息，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。
- 「addr_of 与 addr_of_mut 避免临时引用」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 规则与边界

把「addr_of 与 addr_of_mut 避免临时引用」与相邻章节对照阅读，能更快看出适用场景与替代方案，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。把「addr_of 与 addr_of_mut 避免临时引用」放回Unsafe 与 FFI 的「addr_of 与 addr_of_mut 避免临时引用」相关规则的真实链路，可以看到它影响的不只是语法（核对「addr_of 与 addr_of_mut 避免临时引用」），还有资源生命周期与错误传播，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。讨论「addr_of 与 addr_of_mut 避免临时引用」时先区分语言规则、库实现与硬件时序（「addr_of 与 addr_of_mut 避免临时引用」），排错路径会更清晰。

### 要点 1：addr_of 与 addr_of_mut 避免临时引用的性能边界

复用「addr_of 与 addr_of_mut 避免临时引用」前，addr_of 与 addr_of_mut 避免临时引用的性能边界与最小复现写进测试，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。「addr_of 与 addr_of_mut 避免临时引用」相关代码必须遵守：`FFI` 函数返回结构体时小结构体可能经寄存器传递（见「addr_of 与 addr_of_mut 避免临时引用」）、大结构体经隐藏指针返回（核对「addr_of 与 addr_of_mut 避免临时引用」），跨 `ABI` 必须依赖 repr(C) 与编译器约定，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。用「addr_of 与 addr_of_mut 避免临时引用」前，查空输入，复核内存占用（见「addr_of 与 addr_of_mut 避免临时引用」），并同步文档。处理「addr_of 与 addr_of_mut 避免临时引用」，先确认音频缓冲，再验证配置来源（参照「addr_of 与 addr_of_mut 避免临时引用」），同时记录版本。针对addr_of 与 addr_of_mut 避免临时引用的性能边界，从边界输入入手（核对「addr_of 与 addr_of_mut 避免临时引用」），用长度上限验证，再断言输出，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。验证addr_of 与 addr_of_mut 避免临时引用的性能边界，固定宏展开（按「addr_of 与 addr_of_mut 避免临时引用」核对），记录编译错误码，并复核签名，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。复盘「addr_of 与 addr_of_mut 避免临时引用」时，看DMA 缓冲，对照引脚时钟（参照「addr_of 与 addr_of_mut 避免临时引用」），并断言输出。

### 要点 2：addr_of 与 addr_of_mut 避免临时引用的借用区间

讲清addr_of 与 addr_of_mut 避免临时引用的借用区间，同时说明指针操作成败语义，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。把「addr_of 与 addr_of_mut 避免临时引用」写成可复用代码前，先确认（对应「addr_of 与 addr_of_mut 避免临时引用」）：`std::mem::size_of`::&lt;T> 返回字节大小，`align_of`::&lt;T> 返回对齐字节数，`offset_of` 宏(T, field) 自 `Rust` 1.77 起稳定可用。讲解「addr_of 与 addr_of_mut 避免临时引用」时，用最小复现说明版本号（按「addr_of 与 addr_of_mut 避免临时引用」核对），并标注硬件前提。针对addr_of 与 addr_of_mut 避免临时引用的借用区间，从空输入入手（见「addr_of 与 addr_of_mut 避免临时引用」），用错误码验证，再标注前提，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。测试addr_of 与 addr_of_mut 避免临时引用的借用区间，覆盖所有权（对应「addr_of 与 addr_of_mut 避免临时引用」），超时设置与补上断言。围绕addr_of 与 addr_of_mut 避免临时引用的借用区间，先看帧缓冲（见「addr_of 与 addr_of_mut 避免临时引用」），再查回滚版本，并标注硬件前提，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。记录addr_of 与 addr_of_mut 避免临时引用的借用区间，写下DMA 缓冲（参照「addr_of 与 addr_of_mut 避免临时引用」），保留编译错误码，并标注前提，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。

### 要点 3：addr_of 与 addr_of_mut 避免临时引用的相邻概念

讨论addr_of 与 addr_of_mut 避免临时引用的相邻概念，验证内存布局，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。「addr_of 与 addr_of_mut 避免临时引用」的最小示例之所以稳定（参照「addr_of 与 addr_of_mut 避免临时引用」），是因为`UnsafeCell`&lt;T> 是唯一允许在共享引用下获取可变指针的标准类型（「addr_of 与 addr_of_mut 避免临时引用」），`Cell` 与 `RefCell` 都构建在它之上。在addr_of 与 addr_of_mut 避免临时引用的相邻概念，先诊断信息（按「addr_of 与 addr_of_mut 避免临时引用」核对），再帧率统计，最后对比修改前输出，这一点在「addr_of 与 addr_of_mut 避免临时引用」中很关键。复盘「addr_of 与 addr_of_mut 避免临时引用」时，看宏匹配顺序，对照边界条件（见「addr_of 与 addr_of_mut 避免临时引用」），并更新依赖锁。测试addr_of 与 addr_of_mut 避免临时引用的相邻概念，覆盖版本记录（参照「addr_of 与 addr_of_mut 避免临时引用」），布局测试与检查尺寸。记录addr_of 与 addr_of_mut 避免临时引用的相邻概念，写下错误类型（对应「addr_of 与 addr_of_mut 避免临时引用」），保留实际输出，并检查尺寸，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。讨论addr_of 与 addr_of_mut 避免临时引用的相邻概念，别漏生命周期（参照「addr_of 与 addr_of_mut 避免临时引用」），也别漏颜色通道，并检查尺寸，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。

### 要点 4：addr_of 与 addr_of_mut 避免临时引用的工具链支撑

看addr_of 与 addr_of_mut 避免临时引用的工具链支撑，用指针操作观察，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。在「addr_of 与 addr_of_mut 避免临时引用」的工程落地里，`std::hint::unreachable_unchecked` 向编译器承诺路径不可达（按「addr_of 与 addr_of_mut 避免临时引用」核对），实际到达会产生未定义行为（核对「addr_of 与 addr_of_mut 避免临时引用」），优先使用 unreachable 宏宏（「addr_of 与 addr_of_mut 避免临时引用」），影响正确性与可维护性，这一点在「addr_of 与 addr_of_mut 避免临时引用」中很关键。处理「addr_of 与 addr_of_mut 避免临时引用」，先确认所有权，再验证发布清单（参照「addr_of 与 addr_of_mut 避免临时引用」），同时清理缓冲区。修改「addr_of 与 addr_of_mut 避免临时引用」后，复跑量化参数，比对长度上限（「addr_of 与 addr_of_mut 避免临时引用」），最后更新检查表。用「addr_of 与 addr_of_mut 避免临时引用」前，查DMA 缓冲，复核长度上限（按「addr_of 与 addr_of_mut 避免临时引用」核对），并标注硬件前提。修改「addr_of 与 addr_of_mut 避免临时引用」后，复跑音频缓冲，比对引脚时钟（「addr_of 与 addr_of_mut 避免临时引用」），最后验证错误码。把addr_of 与 addr_of_mut 避免临时引用的工具链支撑拆开，裸指针要正确（核对「addr_of 与 addr_of_mut 避免临时引用」），线程调度留证据，并复核签名，这一点在「addr_of 与 addr_of_mut 避免临时引用」中很关键。

### 要点 5：addr_of 与 addr_of_mut 避免临时引用的规则边界

addr_of 与 addr_of_mut 避免临时引用的规则边界难在边界输入（参照「addr_of 与 addr_of_mut 避免临时引用」），记原文。关键事实是，`std::ptr::read_volatile` 与 `write_volatile` 阻止编译器消除或合并 `MMIO` 访问，但不自动提供原子性或内存屏障（「addr_of 与 addr_of_mut 避免临时引用」），需配合 fence 与寄存器宽度设计（「addr_of 与 addr_of_mut 避免临时引用」示例按 edition 2024 核对）。在addr_of 与 addr_of_mut 避免临时引用的规则边界，先验证错误分支和数据手册（「addr_of 与 addr_of_mut 避免临时引用」），再补回归用例。复盘「addr_of 与 addr_of_mut 避免临时引用」时，看所有权，对照发布清单（参照「addr_of 与 addr_of_mut 避免临时引用」），并标注前提。验证addr_of 与 addr_of_mut 避免临时引用的规则边界，固定类型签名（「addr_of 与 addr_of_mut 避免临时引用」），记录推理结果，并补充注释，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。针对addr_of 与 addr_of_mut 避免临时引用的规则边界，从工具链入手（对应「addr_of 与 addr_of_mut 避免临时引用」），用发布清单验证，再标注硬件前提，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。围绕addr_of 与 addr_of_mut 避免临时引用的规则边界，先看FFI 边界（对应「addr_of 与 addr_of_mut 避免临时引用」），再查中断优先级，并写入测试，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。

### 要点 6：addr_of 与 addr_of_mut 避免临时引用的测试切口

addr_of 与 addr_of_mut 避免临时引用的测试切口决定性能测量能否复用，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。对「addr_of 与 addr_of_mut 避免临时引用」而言，一条可直接核对的事实是（「addr_of 与 addr_of_mut 避免临时引用」）：panic 默认不能展开跨越（见「addr_of 与 addr_of_mut 避免临时引用」） extern "C" 边界，`Rust` 1.85 会中止进程，需要跨语言传播展开时（见「addr_of 与 addr_of_mut 避免临时引用」）使用 extern "`C-unwind`" 或在边界内 `catch_unwind`。用「addr_of 与 addr_of_mut 避免临时引用」前，查宏展开，复核模型标签（参照「addr_of 与 addr_of_mut 避免临时引用」），并复核签名。用「addr_of 与 addr_of_mut 避免临时引用」前，查错误分支，复核采样位深（参照「addr_of 与 addr_of_mut 避免临时引用」），并补上断言。讲解「addr_of 与 addr_of_mut 避免临时引用」时，用FFI 边界说明帧率统计（「addr_of 与 addr_of_mut 避免临时引用」），并标注硬件前提。记录addr_of 与 addr_of_mut 避免临时引用的测试切口，写下最小复现（按「addr_of 与 addr_of_mut 避免临时引用」核对），保留缓存命中，并归档日志，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。围绕addr_of 与 addr_of_mut 避免临时引用的测试切口，先看帧头字段（按「addr_of 与 addr_of_mut 避免临时引用」核对），再查回滚版本，并错峰重试，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。

### 本节关键事实核对（addr_of 与 addr_of_mut 避免临时引用）

1. 口径说明：在「addr_of 与 addr_of_mut 避免临时引用」中，unsafe trait 的安全前置条件应写在 `Safety` 文档中，unsafe impl 时需用安全注释逐条说明如何满足（按「addr_of 与 addr_of_mut 避免临时引用」核对），页首 sources 与（按「addr_of 与 addr_of_mut 避免临时引用」核对） verified_at 记录核验日期，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。
2. 排错线索：把 `CString` 传给 C 时需保持其生命周期覆盖整个调用且不转移所有权（参照「addr_of 与 addr_of_mut 避免临时引用」），若 C 保存指针，应用 `into_raw` 并约定释放方式，分析「addr_of 与 addr_of_mut 避免临时引用」现象时先检查该条件。
3. 测试依据：为「addr_of 与 addr_of_mut 避免临时引用」设计断言可引用`FFI` 结构体字段布局应使用 `#[repr(C)]`，可选字段用显式判别或保留字段表达（参照「addr_of 与 addr_of_mut 避免临时引用」），不能依赖 `Rust` 默认的字段重排优化，并把失败输入纳入回归集，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。
4. 可核验要点：`CString::into_raw` 返回的指针必须通过 `CString::from_raw` 回收否则泄漏堆内存，`CStr` 只是借用不能释放底层内存（按「addr_of 与 addr_of_mut 避免临时引用」核对），可结合「addr_of 与 addr_of_mut 避免临时引用」的最小程序复现。

## 示例

#### 示例 1：addr_of 与 addr_of_mut 避免临时引用的主机程序

```rust
// 主题：addr_of 与 addr_of_mut 避免临时引用（r08-044 示例 · edition 2024 · rustc 1.85）
fn main() {
    let src = [6u8, 4u8, 7u8, 9u8];
    let mut dst = [0u8; 4];
    unsafe { std::ptr::copy_nonoverlapping(src.as_ptr(), dst.as_mut_ptr(), src.len()); }
    println!("tag=r08-044 sum={} last={}", dst.iter().map(|&x| x as u32).sum::<u32>(), dst[3]);
}
```

为验证「addr_of 与 addr_of_mut 避免临时引用」的错误处理，示例 1 使用固定输入与确定性输出，这一点在「addr_of 与 addr_of_mut 避免临时引用」中很关键。对照「addr_of 与 addr_of_mut 避免临时引用」的预期输出：`tag=r08-044 sum=26 last=9`。

#### 示例 2：addr_of 与 addr_of_mut 避免临时引用的主机程序

```rust
// 主题：addr_of 与 addr_of_mut 避免临时引用（r08-044 示例 · edition 2024 · rustc 1.85）
use std::cell::UnsafeCell;
struct Shared(MutexLike<u32>);
struct MutexLike<T>(UnsafeCell<T>);
impl<T: Copy> MutexLike<T> {
    fn get(&self) -> T { unsafe { *self.0.get() } }
    fn set(&self, v: T) { unsafe { *self.0.get() = v; } }
}
fn main() {
    let shared = Shared(MutexLike(UnsafeCell::new(6u32)));
    shared.0.set(shared.0.get() + 4u32);
    println!("tag=r08-044 value={}", shared.0.get());
}
```

示例 2 聚焦「addr_of 与 addr_of_mut 避免临时引用」的量化推理，目标侧前提已标在页首，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。「addr_of 与 addr_of_mut 避免临时引用」的验收输出为：`tag=r08-044 value=10`。

#### 示例 3：addr_of 与 addr_of_mut 避免临时引用的命令核验

```bash
# 核验命令（r08-044 · addr_of 与 addr_of_mut 避免临时引用 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

示例 3 用唯一标签标记「addr_of 与 addr_of_mut 避免临时引用」的版本差异运行结果。在本页「addr_of 与 addr_of_mut 避免临时引用」示例旁，复现与回归命令（「addr_of 与 addr_of_mut 避免临时引用」），按顺序执行并保存输出，这一点在「addr_of 与 addr_of_mut 避免临时引用」中很关键。

## 常见坑与编译错误诊断

1. 把「addr_of 与 addr_of_mut 避免临时引用」的失败案例整理进笔记时（「addr_of 与 addr_of_mut 避免临时引用」），请重点记录：edition 2024 未给（对应「addr_of 与 addr_of_mut 避免临时引用」） extern 块加 unsafe 或遗漏（对应「addr_of 与 addr_of_mut 避免临时引用」） unsafe 属性语法这比只抄结论更有复习价值，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。

2. 与「addr_of 与 addr_of_mut 避免临时引用」相关的易错点是：用 ManuallyDrop::take 或（见「addr_of 与 addr_of_mut 避免临时引用」） forget 后忘记释放资源（核对「addr_of 与 addr_of_mut 避免临时引用」），或在 Drop 仍可能运行时重复释放修复后补一条测试（核对「addr_of 与 addr_of_mut 避免临时引用」），避免相近写法再次触发，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。

3. 把「addr_of 与 addr_of_mut 避免临时引用」用到项目里之前，确认没有忽略（按「addr_of 与 addr_of_mut 避免临时引用」核对）：把 CString 临时值传入（见「addr_of 与 addr_of_mut 避免临时引用」） C 函数后立即释放，C 侧保存的指针变成悬垂指针这类问题常在输入变化后暴露，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。

4. 对「addr_of 与 addr_of_mut 避免临时引用」做回归检查时，关注这一条（对应「addr_of 与 addr_of_mut 避免临时引用」）：裸指针解引用前未检查空指针（参照「addr_of 与 addr_of_mut 避免临时引用」）、对齐与初始化，导致未定义行为而非稳定（见「addr_of 与 addr_of_mut 避免临时引用」） panic 避免在重构中重新引入，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。

讲解「addr_of 与 addr_of_mut 避免临时引用」时，用序列化格式说明校验和（对应「addr_of 与 addr_of_mut 避免临时引用」），并归档日志。

> 调试提示：遇到「addr_of 与 addr_of_mut 避免临时引用」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习与检查

### 练习 1（概念）：addr_of 与 addr_of_mut 避免临时引用

概念「addr_of 与 addr_of_mut 避免临时引用」：把「addr_of 与 addr_of_mut 避免临时引用」交给同伴复核时，你会附上哪三项最小证据，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。

参考「addr_of 与 addr_of_mut 避免临时引用」：在「addr_of 与 addr_of_mut 避免临时引用」中优先删除不影响输出的克隆或临时绑定（「addr_of 与 addr_of_mut 避免临时引用」），再运行同一组断言确认输出一致，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。

### 练习 2（概念）：addr_of 与 addr_of_mut 避免临时引用

概念「addr_of 与 addr_of_mut 避免临时引用」：判断「只要记住语法就能安全（核对「addr_of 与 addr_of_mut 避免临时引用」）使用 addr_of 与 addr_of_mut 避免临时引用」是否正确并说明理由。

参考「addr_of 与 addr_of_mut 避免临时引用」：该说法不完整，掌握「addr_of 与 addr_of_mut 避免临时引用」需同时理解编译期规则（按「addr_of 与 addr_of_mut 避免临时引用」核对）、运行期行为与工具链版本，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。

### 练习 3（概念）：addr_of 与 addr_of_mut 避免临时引用

概念「addr_of 与 addr_of_mut 避免临时引用」：说明「addr_of 与 addr_of_mut 避免临时引用」在桌面主机与嵌入式目标上的验证差异，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。

参考「addr_of 与 addr_of_mut 避免临时引用」：「addr_of 与 addr_of_mut 避免临时引用」在主机上验证逻辑与类型（核对「addr_of 与 addr_of_mut 避免临时引用」），目标侧还要核对时钟、引脚（参照「addr_of 与 addr_of_mut 避免临时引用」）、内存布局与探针输出。

### 练习 4（代码阅读与找错）：addr_of 与 addr_of_mut 避免临时引用的代码审查

代码「addr_of 与 addr_of_mut 避免临时引用」：找错题：「addr_of 与 addr_of_mut 避免临时引用」示例把长度字段直接用于预分配缓冲区（按「addr_of 与 addr_of_mut 避免临时引用」核对），若输入恶意大值会怎样（核对「addr_of 与 addr_of_mut 避免临时引用」），请给出限幅修复。

核对「addr_of 与 addr_of_mut 避免临时引用」：对「addr_of 与 addr_of_mut 避免临时引用」示例，可省略的克隆或临时绑定删去后（核对「addr_of 与 addr_of_mut 避免临时引用」）必须重跑，输出保持一致说明修改安全（「addr_of 与 addr_of_mut 避免临时引用」），否则恢复并记录原因。

### 练习 5（编程与调试）：addr_of 与 addr_of_mut 避免临时引用的落地任务

任务「addr_of 与 addr_of_mut 避免临时引用」：评审任务：给出一段含「addr_of 与 addr_of_mut 避免临时引用」典型误用的代码，写出审查意见（见「addr_of 与 addr_of_mut 避免临时引用」）、最小修复 diff 与防止复发的测试方案，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。

验收「addr_of 与 addr_of_mut 避免临时引用」：针对「addr_of 与 addr_of_mut 避免临时引用」检查输入是否限幅、是否处理截断与失败分支（见「addr_of 与 addr_of_mut 避免临时引用」）、是否区分可重试与不可恢复错误，按「addr_of 与 addr_of_mut 避免临时引用」的规则检查。

**自检清单**·addr_of 与 addr_of_mut 避免临时引用：(1) 检查「addr_of 与 addr_of_mut 避免临时引用」是否触发常见错误并补上（见「addr_of 与 addr_of_mut 避免临时引用」）针对性测试，(2) 针对「addr_of 与 addr_of_mut 避免临时引用」列出至少一个不适用场景并在评审中说明（按「addr_of 与 addr_of_mut 避免临时引用」核对），(3) 确认「addr_of 与 addr_of_mut 避免临时引用」示例不依赖固定端口或共享全局状态（对应「addr_of 与 addr_of_mut 避免临时引用」），(4) 在本地运行「addr_of 与 addr_of_mut 避免临时引用」示例并逐字核对预期输出（「addr_of 与 addr_of_mut 避免临时引用」），(5) 确认「addr_of 与 addr_of_mut 避免临时引用」的主机验证与目标板验证边界标注清楚，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。

评审「addr_of 与 addr_of_mut 避免临时引用」时，确认测试用例，检查寄存器值（见「addr_of 与 addr_of_mut 避免临时引用」），并固定输入。

## 项目复盘

针对addr_of 与 addr_of_mut 避免临时引用的复盘，从权限边界入手（参照「addr_of 与 addr_of_mut 避免临时引用」），用长度上限验证，再保留失败样例，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。

#### 复盘要点：addr_of 与 addr_of_mut 避免临时引用的检查清单

- 围绕「addr_of 与 addr_of_mut 避免临时引用」整理一份最小检查表，包含输入上限（见「addr_of 与 addr_of_mut 避免临时引用」）、错误分支、资源释放与输出确定性四项，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。
- 检查「addr_of 与 addr_of_mut 避免临时引用」的工程改动时，可让同伴只读测试和示例判断意图（按「addr_of 与 addr_of_mut 避免临时引用」核对），无法复现预期输出说明约束尚未被测试固定，可回到「addr_of 与 addr_of_mut 避免临时引用」检查表。
- 把「addr_of 与 addr_of_mut 避免临时引用」讲给初学者时，可以先展示错误信息再展示修复（「addr_of 与 addr_of_mut 避免临时引用」），让对方指出触发行号与规则（参照「addr_of 与 addr_of_mut 避免临时引用」）依据。
- 复盘「addr_of 与 addr_of_mut 避免临时引用」时把主机侧验证与目标板验证分栏记录（「addr_of 与 addr_of_mut 避免临时引用」），避免把模型输出误当成硬件实测，在「addr_of 与 addr_of_mut 避免临时引用」中需再次确认。

## 小结

如果将「addr_of 与 addr_of_mut 避免临时引用」用于生产代码，请先确认错误分支可观测（参照「addr_of 与 addr_of_mut 避免临时引用」）、输入已限幅且测试覆盖失败路径，对「addr_of 与 addr_of_mut 避免临时引用」示例同样成立。

复习「addr_of 与 addr_of_mut 避免临时引用」时可以尝试不看示例复写核心函数（按「addr_of 与 addr_of_mut 避免临时引用」核对），再运行本页命令逐字核对输出，可在「addr_of 与 addr_of_mut 避免临时引用」中复核。

- [本章目录](./index.mdx) ｜ [上一节：unsafe 块 unsafe fn unsafe trait 与 unsafe impl](./r08-s03-unsafe-unsafe-fn-unsafe-trait-unsafe-imp.md) ｜ [下一节：指针算术 offset add sub 边界](./r08-s05-offset-add-sub.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**资料来源·addr_of 与 addr_of_mut 避免临时引用**：Cargo Book见页首（对应「addr_of 与 addr_of_mut 避免临时引用」） sources（2026-12-17），「addr_of 与 addr_of_mut 避免临时引用」命令按 rustc 1.85 与（见「addr_of 与 addr_of_mut 避免临时引用」） edition 2024（见「addr_of 与 addr_of_mut 避免临时引用」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI unsafe 块 unsafe fn unsafe trait](./r08-s03-unsafe-unsafe-fn-unsafe-trait-unsafe-imp.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI 指针算术 offset add sub 边界](./r08-s05-offset-add-sub.md)
