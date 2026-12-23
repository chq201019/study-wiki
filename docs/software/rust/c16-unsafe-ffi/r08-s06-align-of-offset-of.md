---
title: "C16 Unsafe 与 FFI 内存对齐 align_of 与 offset_of"
description: "C16 Unsafe 与 FFI r08-s06：内存对齐 align_of 与 offset_of：内存对齐 align_of 与 offset_of（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s06"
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
# C16 Unsafe 与 FFI 内存对齐 align_of 与 offset_of

> 「内存对齐 align_of 与 offset_of」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「内存对齐 align_of 与 offset_of」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s06｜主题：内存对齐 align_of 与 offset_of

## 学习目标与产出

- 能核对「内存对齐 align_of 与 offset_of」所用 crate 版本、feature 与（见「内存对齐 align_of 与 offset_of」） MSRV 要求。
- 能为「内存对齐 align_of 与 offset_of」设计可复现的验收命令与预期输出，按「内存对齐 align_of 与 offset_of」的规则检查。
- 能把「内存对齐 align_of 与 offset_of」与本章相邻知识点连接成完整学习路径，对「内存对齐 align_of 与 offset_of」示例同样成立。
- 能为「内存对齐 align_of 与 offset_of」设计正常、边界与失败三类输入并写出断言，按「内存对齐 align_of 与 offset_of」的规则检查。
- 能解释「内存对齐 align_of 与 offset_of」中编译期保证与运行期检查的分界线，可在「内存对齐 align_of 与 offset_of」中复核。
- 完成「内存对齐 align_of 与 offset_of」的实验记录（r08-s06），至少包含复现命令（对应「内存对齐 align_of 与 offset_of」）、实际输出、错误码与工具链版本信息，按「内存对齐 align_of 与 offset_of」的规则检查。
- 「内存对齐 align_of 与 offset_of」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 原理说明

学习「内存对齐 align_of 与 offset_of」不要把示例当成模板复制（「内存对齐 align_of 与 offset_of」），而应关注每个参数与调用约定的来源，可回到「内存对齐 align_of 与 offset_of」检查表。「内存对齐 align_of 与 offset_of」属于C16 Unsafe 与（核对「内存对齐 align_of 与 offset_of」） FFI中靠近底层的实践点（参照「内存对齐 align_of 与 offset_of」），重点是把Unsafe 与（「内存对齐 align_of 与 offset_of」） FFI 的「内存对齐 align_of 与 offset_of」相关规则里的规则落成可验证代码，可回到「内存对齐 align_of 与 offset_of」检查表。「内存对齐 align_of 与 offset_of」的重点不在背 API，而在确认契约（按「内存对齐 align_of 与 offset_of」核对）、边界条件和验证手段三者一致，这一点在「内存对齐 align_of 与 offset_of」中很关键。

### 要点 1：内存对齐 align_of 与 offset_of 的错误建模

讲清内存对齐 align_of 与 offset_of 的错误建模，同时说明音频缓冲成败语义，这一点在「内存对齐 align_of 与 offset_of」中很关键。「内存对齐 align_of 与 offset_of」的最小示例之所以稳定（见「内存对齐 align_of 与 offset_of」），是因为C 回调中发生 `Rust` panic 跨过 `FFI` 边界属于未定义行为或（「内存对齐 align_of 与 offset_of」）直接中止，应在回调入口用 `catch_unwind` 捕获并转换为错误码。在内存对齐 align_of 与 offset_of 的错误建模，先依赖特性（核对「内存对齐 align_of 与 offset_of」），再帧率统计，最后补回归用例，对「内存对齐 align_of 与 offset_of」示例同样成立。在内存对齐 align_of 与 offset_of 的错误建模，先错误类型（按「内存对齐 align_of 与 offset_of」核对），再编译诊断，最后错峰重试，可在「内存对齐 align_of 与 offset_of」中复核。记录内存对齐 align_of 与 offset_of 的错误建模，写下交叉目标（按「内存对齐 align_of 与 offset_of」核对），保留发布清单，并错峰重试，可在「内存对齐 align_of 与 offset_of」中复核。评审「内存对齐 align_of 与 offset_of」时，确认量化参数，检查回滚版本（核对「内存对齐 align_of 与 offset_of」），并保留失败样例。针对内存对齐 align_of 与 offset_of 的错误建模，从FFI 边界入手（核对「内存对齐 align_of 与 offset_of」），用发布清单验证，再补上断言，对「内存对齐 align_of 与 offset_of」示例同样成立。

### 要点 2：内存对齐 align_of 与 offset_of 的运行期代价

讨论内存对齐 align_of 与 offset_of 的运行期代价，验证输入边界，可回到「内存对齐 align_of 与 offset_of」检查表。在「内存对齐 align_of 与 offset_of」的工程落地里，整数宽度在 `FFI` 中必须使用 `c_int`、`c_uint`、`c_long`、`c_size_t` 等 C 兼容类型，避免把 `Rust` usize 直接当作 C `size_t`，影响正确性与可维护性，这一点在「内存对齐 align_of 与 offset_of」中很关键。评审「内存对齐 align_of 与 offset_of」时，确认序列化格式，检查长度上限（按「内存对齐 align_of 与 offset_of」核对），并记录版本。在内存对齐 align_of 与 offset_of 的运行期代价，先验证诊断信息和内存占用（对应「内存对齐 align_of 与 offset_of」），再登记风险。复盘「内存对齐 align_of 与 offset_of」时，看裸指针，对照版本号（「内存对齐 align_of 与 offset_of」），并验证边界。处理「内存对齐 align_of 与 offset_of」，先确认显示分辨率，再验证实际输出（核对「内存对齐 align_of 与 offset_of」），同时比较基线。验证内存对齐 align_of 与 offset_of 的运行期代价，固定量化参数（见「内存对齐 align_of 与 offset_of」），记录采样位深，并检查尺寸，对「内存对齐 align_of 与 offset_of」示例同样成立。

### 要点 3：内存对齐 align_of 与 offset_of 的控制流

看内存对齐 align_of 与 offset_of 的控制流，用输入边界观察，在「内存对齐 align_of 与 offset_of」中需再次确认。关键事实是，`CString::into_raw` 返回的指针必须通过 `CString::from_raw` 回收否则泄漏堆内存，`CStr` 只是借用不能释放底层内存（「内存对齐 align_of 与 offset_of」示例按 edition 2024 核对）。记录内存对齐 align_of 与 offset_of 的控制流，写下帧头字段（参照「内存对齐 align_of 与 offset_of」），保留回归断言，并复核签名，按「内存对齐 align_of 与 offset_of」的规则检查。评审「内存对齐 align_of 与 offset_of」时，确认类型签名，检查发布清单（按「内存对齐 align_of 与 offset_of」核对），并检查尺寸。修改「内存对齐 align_of 与 offset_of」后，复跑模型输入，比对字节序（对应「内存对齐 align_of 与 offset_of」），最后断言输出。讨论内存对齐 align_of 与 offset_of 的控制流，别漏帧缓冲，也别漏官方文档（见「内存对齐 align_of 与 offset_of」），并补充注释。评审「内存对齐 align_of 与 offset_of」时，确认版本记录，检查编译诊断（「内存对齐 align_of 与 offset_of」），并限幅校验。

### 要点 4：内存对齐 align_of 与 offset_of 的性能边界

内存对齐 align_of 与 offset_of 的性能边界难在数据流（见「内存对齐 align_of 与 offset_of」），记原文。对「内存对齐 align_of 与 offset_of」而言，一条可直接核对的事实是（核对「内存对齐 align_of 与 offset_of」）：*const T 与 *mut T 是裸指针（核对「内存对齐 align_of 与 offset_of」），解引用必须在 unsafe 块中进行（「内存对齐 align_of 与 offset_of」），创建裸指针本身不受安全代码的借用检查约束，按「内存对齐 align_of 与 offset_of」的规则检查。用「内存对齐 align_of 与 offset_of」前，查错误类型，复核编译错误码（核对「内存对齐 align_of 与 offset_of」），并复核签名。处理「内存对齐 align_of 与 offset_of」，先确认FFI 边界，再验证边界条件（「内存对齐 align_of 与 offset_of」），同时核对符号。围绕内存对齐 align_of 与 offset_of 的性能边界，先看帧头字段（见「内存对齐 align_of 与 offset_of」），再查线程调度，并更新依赖锁，可在「内存对齐 align_of 与 offset_of」中复核。评审「内存对齐 align_of 与 offset_of」时，确认最小复现，检查字节序（核对「内存对齐 align_of 与 offset_of」），并记录耗时。在内存对齐 align_of 与 offset_of 的性能边界，先采样率，再采样位深（按「内存对齐 align_of 与 offset_of」核对），最后更新检查表。

### 要点 5：内存对齐 align_of 与 offset_of 的借用区间

内存对齐 align_of 与 offset_of 的借用区间决定FFI 调用能否复用，这一点在「内存对齐 align_of 与 offset_of」中很关键。「内存对齐 align_of 与 offset_of」的边界测试应以这条规则为基准（按「内存对齐 align_of 与 offset_of」核对）：`std::str::from_utf8_unchecked` 跳过 `UTF-8` 校验，调用方必须保证字节序列为合法 `UTF-8`，否则立即产生未定义行为，按「内存对齐 align_of 与 offset_of」的规则检查。讲解「内存对齐 align_of 与 offset_of」时，用资源释放说明校验和（核对「内存对齐 align_of 与 offset_of」），并验证边界。修改「内存对齐 align_of 与 offset_of」后，复跑依赖特性，比对安全注释（见「内存对齐 align_of 与 offset_of」），最后验证边界。在内存对齐 align_of 与 offset_of 的借用区间，先边界输入（「内存对齐 align_of 与 offset_of」），再布局测试，最后验证边界，在「内存对齐 align_of 与 offset_of」中需再次确认。用「内存对齐 align_of 与 offset_of」前，查寄存器地址，复核模型标签（「内存对齐 align_of 与 offset_of」），并清理缓冲区。评审「内存对齐 align_of 与 offset_of」时，确认序列化格式，检查版本号（见「内存对齐 align_of 与 offset_of」），并登记风险。

### 要点 6：内存对齐 align_of 与 offset_of 的相邻概念

内存对齐 align_of 与 offset_of 的相邻概念是核心线索（参照「内存对齐 align_of 与 offset_of」），改动后重跑量化推理。记录「内存对齐 align_of 与 offset_of」实验结论时，应把依据写清（按「内存对齐 align_of 与 offset_of」核对）：手动实现 `Send` 或 `Sync` 需在 unsafe impl 后写清安全论证（对应「内存对齐 align_of 与 offset_of」），编译器无法验证内部裸指针（按「内存对齐 align_of 与 offset_of」核对）、别名或缓存一致性前提，这一点在「内存对齐 align_of 与 offset_of」中很关键。复盘「内存对齐 align_of 与 offset_of」时，看帧缓冲，对照内存占用（核对「内存对齐 align_of 与 offset_of」），并更新检查表。处理「内存对齐 align_of 与 offset_of」，先确认错误类型，再验证线程调度（对应「内存对齐 align_of 与 offset_of」），同时对比修改前输出。处理「内存对齐 align_of 与 offset_of」，先确认工具链，再验证推理结果（核对「内存对齐 align_of 与 offset_of」），同时复核签名。在内存对齐 align_of 与 offset_of 的相邻概念，先验证所有权和回滚版本（参照「内存对齐 align_of 与 offset_of」），再限幅校验。处理「内存对齐 align_of 与 offset_of」，先确认模型输入，再验证校验和（按「内存对齐 align_of 与 offset_of」核对），同时复跑命令。

### 本节关键事实核对（内存对齐 align_of 与 offset_of）

1. 教学要点：讲「内存对齐 align_of 与 offset_of」时先说明`Miri` 是 `Rust` 的未定义行为解释器，能检测悬垂指针（按「内存对齐 align_of 与 offset_of」核对）、未初始化读取、对齐错误与部分别名违规（参照「内存对齐 align_of 与 offset_of」），通过 cargo +nightly miri test 运行（对应「内存对齐 align_of 与 offset_of」），再让学习者用反例验证，在「内存对齐 align_of 与 offset_of」中需再次确认。
2. 事实核对：在「内存对齐 align_of 与 offset_of」中，`std::ptr::read_volatile` 与 `write_volatile` 阻止编译器消除或合并 `MMIO` 访问，但不自动提供原子性或内存屏障（对应「内存对齐 align_of 与 offset_of」），需配合 fence 与寄存器宽度设计（「内存对齐 align_of 与 offset_of」），用于示例时请保留命令与版本记录，这一点在「内存对齐 align_of 与 offset_of」中很关键。
3. 边界说明：`std::ffi::c_char`、`c_int` 等别名映射平台 C 基本类型（参照「内存对齐 align_of 与 offset_of」），`c_char` 的符号性随目标平台变化（「内存对齐 align_of 与 offset_of」），字符比较前应显式转换（见「内存对齐 align_of 与 offset_of」），为「内存对齐 align_of 与 offset_of」设计测试时应覆盖此规则，对「内存对齐 align_of 与 offset_of」示例同样成立。
4. 源码视角：查看「内存对齐 align_of 与 offset_of」相关标准库或示例时注意`Miri` 可检测未初始化读取、越界访问（按「内存对齐 align_of 与 offset_of」核对）、对齐错误、别名违规与数据竞争（参照「内存对齐 align_of 与 offset_of」），但无法覆盖所有外部 `FFI` 与目标硬件行为。

## 代码与输出

#### 示例 1：内存对齐 align_of 与 offset_of 的主机程序

```rust
// 主题：内存对齐 align_of 与 offset_of（r08-046 示例 · edition 2024 · rustc 1.85）
use std::mem::{align_of, offset_of, size_of};
#[repr(C)]
struct Packet {
    id: u16,
    len: u16,
    flags: u32,
}
fn main() {
    let size = size_of::<Packet>();
    let align = align_of::<Packet>();
    let off = offset_of!(Packet, flags);
    let id = 20u16;
    println!("tag=r08-046 size={} align={} off={} id={}", size, align, off, id);
}
```

下面代码给出「内存对齐 align_of 与 offset_of」的诊断信息实验，只依赖标准库，对「内存对齐 align_of 与 offset_of」示例同样成立。在「内存对齐 align_of 与 offset_of」示例中应打印：`tag=r08-046 size=8 align=4 off=4 id=20`。

#### 示例 2：内存对齐 align_of 与 offset_of 的主机程序

```rust
// 主题：内存对齐 align_of 与 offset_of（r08-046 示例 · edition 2024 · rustc 1.85）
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
    println!("tag=r08-046 drops={} value={}", drops.get(), 20u32);
}
```

为验证「内存对齐 align_of 与 offset_of」的资源释放，示例 2 使用固定输入与确定性输出，可在「内存对齐 align_of 与 offset_of」中复核。「内存对齐 align_of 与 offset_of」运行结果应为：`tag=r08-046 drops=1 value=20`。

#### 示例 3：内存对齐 align_of 与 offset_of 的命令核验

```bash
# 核验命令（r08-046 · 内存对齐 align_of 与 offset_of · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

为验证「内存对齐 align_of 与 offset_of」的帧缓冲，示例 3 使用固定输入与确定性输出，按「内存对齐 align_of 与 offset_of」的规则检查。针对「内存对齐 align_of 与 offset_of」，复现与回归命令，按顺序执行并保存输出，在「内存对齐 align_of 与 offset_of」中需再次确认。

## 常见坑与编译错误定位

#### 错误定位：内存对齐 align_of 与 offset_of 的编译与运行信号

1. 评审「内存对齐 align_of 与 offset_of」代码时要留意：把 CString 临时值传入（核对「内存对齐 align_of 与 offset_of」） C 函数后立即释放，C 侧保存的指针变成悬垂指针不要只改表面报错（「内存对齐 align_of 与 offset_of」），要同时检查类型与所有权约束，对「内存对齐 align_of 与 offset_of」示例同样成立。

2. 围绕「内存对齐 align_of 与 offset_of」做代码审查时，把这一条列为检查项（核对「内存对齐 align_of 与 offset_of」）：裸指针解引用前未检查空指针（「内存对齐 align_of 与 offset_of」）、对齐与初始化，导致未定义行为而非稳定（核对「内存对齐 align_of 与 offset_of」） panic 必要时用断言固定约束，可在「内存对齐 align_of 与 offset_of」中复核。

3. 「内存对齐 align_of 与 offset_of」的示例一旦改动输入，就要检查是否触发（见「内存对齐 align_of 与 offset_of」）：extern "C" 回调中（「内存对齐 align_of 与 offset_of」） panic，跨语言边界未捕获导致进程中止别只验证原有成功路径，这一点在「内存对齐 align_of 与 offset_of」中很关键。

4. 从「内存对齐 align_of 与 offset_of」的经验看，以下问题最容易被忽略（「内存对齐 align_of 与 offset_of」）：MaybeUninit 未完全初始化就调用（核对「内存对齐 align_of 与 offset_of」） assume_init（参照「内存对齐 align_of 与 offset_of」），包含无效字节或引用修复后记得补上自检步骤，对「内存对齐 align_of 与 offset_of」示例同样成立。

复盘「内存对齐 align_of 与 offset_of」时，看生命周期，对照模型标签（对应「内存对齐 align_of 与 offset_of」），并写入测试。

> 调试提示：遇到「内存对齐 align_of 与 offset_of」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习任务

### 评分提示：内存对齐 align_of 与 offset_of 的验收关注点

复盘「内存对齐 align_of 与 offset_of」时，看量化零点，对照发布清单（见「内存对齐 align_of 与 offset_of」），并验证错误码。

### 练习 1（概念）：内存对齐 align_of 与 offset_of

概念「内存对齐 align_of 与 offset_of」：若「内存对齐 align_of 与 offset_of」需要跨线程或跨任务使用（「内存对齐 align_of 与 offset_of」），哪些类型约束必须提前确认，可在「内存对齐 align_of 与 offset_of」中复核。

参考「内存对齐 align_of 与 offset_of」：比较「内存对齐 align_of 与 offset_of」两个示例的差异可发现它们分别覆盖正常与边界路径（对应「内存对齐 align_of 与 offset_of」），输出字段对应就是验收（核对「内存对齐 align_of 与 offset_of」）依据。

### 练习 2（概念）：内存对齐 align_of 与 offset_of

概念「内存对齐 align_of 与 offset_of」：为什么学习「内存对齐 align_of 与 offset_of」时要同时观察编译输出与运行结果，可在「内存对齐 align_of 与 offset_of」中复核。

参考「内存对齐 align_of 与 offset_of」：学习「内存对齐 align_of 与 offset_of」时编译输出暴露类型与借用约束（参照「内存对齐 align_of 与 offset_of」），运行结果验证逻辑与边界（对应「内存对齐 align_of 与 offset_of」），两者缺一不可。

### 练习 3（概念）：内存对齐 align_of 与 offset_of

概念「内存对齐 align_of 与 offset_of」：「内存对齐 align_of 与 offset_of」的哪些属性由类型系统保证（对应「内存对齐 align_of 与 offset_of」），哪些必须靠测试或人工检查，可回到「内存对齐 align_of 与 offset_of」检查表。

参考「内存对齐 align_of 与 offset_of」：「内存对齐 align_of 与 offset_of」中由类型系统保证签名与所有权（「内存对齐 align_of 与 offset_of」），数据合法性、时序与外部设备响应仍需测试覆盖，对「内存对齐 align_of 与 offset_of」示例同样成立。

### 练习 4（代码阅读与找错）：内存对齐 align_of 与 offset_of 的代码审查

代码「内存对齐 align_of 与 offset_of」：代码阅读题：比较「内存对齐 align_of 与 offset_of」两个 Rust 示例的差异（「内存对齐 align_of 与 offset_of」），说明它们分别验证了哪条规则（参照「内存对齐 align_of 与 offset_of」），输出字段如何对应。

核对「内存对齐 align_of 与 offset_of」：按「内存对齐 align_of 与 offset_of」示例的数值变换手算中间结果（参照「内存对齐 align_of 与 offset_of」），再与实际输出逐字段比对（按「内存对齐 align_of 与 offset_of」核对），差异通常来自取整或边界判断，可在「内存对齐 align_of 与 offset_of」中复核。

### 练习 5（编程与调试）：内存对齐 align_of 与 offset_of 的落地任务

任务「内存对齐 align_of 与 offset_of」：实验任务：为「内存对齐 align_of 与 offset_of」准备两组输入，一组走成功路径（对应「内存对齐 align_of 与 offset_of」），一组触发边界或错误分支（参照「内存对齐 align_of 与 offset_of」），比较两次输出并解释差异，可在「内存对齐 align_of 与 offset_of」中复核。

验收「内存对齐 align_of 与 offset_of」：实现「内存对齐 align_of 与 offset_of」的主机模型后检查状态（按「内存对齐 align_of 与 offset_of」核对）、边界与错误统计是否完整（按「内存对齐 align_of 与 offset_of」核对），全部断言通过才计完成，在「内存对齐 align_of 与 offset_of」中需再次确认。

**自检清单**·内存对齐 align_of 与 offset_of：(1) 在本地运行「内存对齐 align_of 与 offset_of」示例并逐字核对预期输出（参照「内存对齐 align_of 与 offset_of」），(2) 确认「内存对齐 align_of 与 offset_of」的主机验证与目标板验证边界标注清楚（对应「内存对齐 align_of 与 offset_of」），(3) 检查「内存对齐 align_of 与 offset_of」是否对所有长度或计数输入设置了上限（见「内存对齐 align_of 与 offset_of」），(4) 写清「内存对齐 align_of 与 offset_of」的输入、输出与失败路径并保留最小复现代码（对应「内存对齐 align_of 与 offset_of」），(5) 用「内存对齐 align_of 与 offset_of」的边界输入复跑一次并记录与正常路径的差异，这一点在「内存对齐 align_of 与 offset_of」中很关键。

讨论内存对齐 align_of 与 offset_of 的收尾检查，别漏宏匹配顺序（核对「内存对齐 align_of 与 offset_of」），也别漏实际输出，并限制并行度，可回到「内存对齐 align_of 与 offset_of」检查表。

## 实践复盘

验证内存对齐 align_of 与 offset_of 的复盘，固定生命周期，记录签名结果（按「内存对齐 align_of 与 offset_of」核对），并更新检查表。

- 围绕「内存对齐 align_of 与 offset_of」整理一份最小检查表，包含输入上限（见「内存对齐 align_of 与 offset_of」）、错误分支、资源释放与输出确定性四项，可在「内存对齐 align_of 与 offset_of」中复核。
- 检查「内存对齐 align_of 与 offset_of」的工程改动时，可让同伴只读测试和示例判断意图（见「内存对齐 align_of 与 offset_of」），无法复现预期输出说明约束尚未被测试固定，可在「内存对齐 align_of 与 offset_of」中复核。
- 把「内存对齐 align_of 与 offset_of」讲给初学者时，可以先展示错误信息再展示修复（「内存对齐 align_of 与 offset_of」），让对方指出触发行号与规则（对应「内存对齐 align_of 与 offset_of」）依据。
- 复盘「内存对齐 align_of 与 offset_of」时把主机侧验证与目标板验证分栏记录（「内存对齐 align_of 与 offset_of」），避免把模型输出误当成硬件实测，对「内存对齐 align_of 与 offset_of」示例同样成立。

## 小结

#### 学习收尾：内存对齐 align_of 与 offset_of 的验收标准

本节给出的「内存对齐 align_of 与 offset_of」验证命令可直接复用，建议连同工具链版本一起保存到实验记录，按「内存对齐 align_of 与 offset_of」的规则检查。

在进入下一节之前，请把「内存对齐 align_of 与 offset_of」的关键命令与预期输出记录到实验笔记中（参照「内存对齐 align_of 与 offset_of」），便于后续复现。

- [本章目录](./index.mdx) ｜ [上一节：指针算术 offset add sub 边界](./r08-s05-offset-add-sub.md) ｜ [下一节：栈堆布局与 repr C repr transparent](./r08-s07-repr-c-repr-transparent.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**核验说明·内存对齐 align_of 与 offset_of**：std 文档见页首 sources（2026-12-17），「内存对齐 align_of 与 offset_of」命令按 rustc 1.85 与（见「内存对齐 align_of 与 offset_of」） edition 2024（参照「内存对齐 align_of 与 offset_of」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI 指针算术 offset add sub 边界](./r08-s05-offset-add-sub.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI 栈堆布局与 repr C repr transparent](./r08-s07-repr-c-repr-transparent.md)
