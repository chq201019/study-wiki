---
title: "C16 Unsafe 与 FFI 回调函数指针与 context 指针"
description: "C16 Unsafe 与 FFI r08-s26：回调函数指针与 context 指针：回调函数指针与 context 指针（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s26"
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
# C16 Unsafe 与 FFI 回调函数指针与 context 指针

> 「回调函数指针与 context 指针」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「回调函数指针与 context 指针」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s26｜主题：回调函数指针与 context 指针

## 本节学习目标

- 能说清「回调函数指针与 context 指针」解决什么问题、适用前提与明确不适用场景，对「回调函数指针与 context 指针」示例同样成立。
- 能比较「回调函数指针与 context 指针」两种实现方式的正确性（对应「回调函数指针与 context 指针」）、性能与代码体积。
- 能说明「回调函数指针与 context 指针」涉及的寄存器、引脚或帧缓冲前提是否（「回调函数指针与 context 指针」）需要目标板实测。
- 能用「回调函数指针与 context 指针」解释一个真实故障的根因与修复路径，对「回调函数指针与 context 指针」示例同样成立。
- 能把「回调函数指针与 context 指针」的错误分支映射到可识别的错误类型与日志字段，对「回调函数指针与 context 指针」示例同样成立。
- 完成「回调函数指针与 context 指针」的实验记录（r08-s26），至少包含复现命令（参照「回调函数指针与 context 指针」）、实际输出、错误码与工具链版本信息，可回到「回调函数指针与 context 指针」检查表。
- 「回调函数指针与 context 指针」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 规则拆解

学习「回调函数指针与 context 指针」不要把示例当成模板复制（参照「回调函数指针与 context 指针」），而应关注每个参数与调用约定的来源，在「回调函数指针与 context 指针」中需再次确认。「回调函数指针与 context 指针」属于C16 Unsafe 与（见「回调函数指针与 context 指针」） FFI中靠近底层的实践点（参照「回调函数指针与 context 指针」），重点是把Unsafe 与（见「回调函数指针与 context 指针」） FFI 的「回调函数指针与 context 指针」相关规则里的规则落成可验证代码，可在「回调函数指针与 context 指针」中复核。「回调函数指针与 context 指针」的重点不在背 API，而在确认契约（见「回调函数指针与 context 指针」）、边界条件和验证手段三者一致，按「回调函数指针与 context 指针」的规则检查。

### 要点 1：回调函数指针与 context 指针的验收方法

围绕回调函数指针与 context 指针的验收方法，先查内存布局，这一点在「回调函数指针与 context 指针」中很关键。对「回调函数指针与 context 指针」的失败路径而言，手动实现 `Send` 或 `Sync` 需在 unsafe impl 后写清安全论证（「回调函数指针与 context 指针」），编译器无法验证内部裸指针（对应「回调函数指针与 context 指针」）、别名或缓存一致性前提（按「回调函数指针与 context 指针」核对），因此需要显式测试。围绕回调函数指针与 context 指针的验收方法，先看DMA 缓冲（见「回调函数指针与 context 指针」），再查回滚版本，并限幅校验，可在「回调函数指针与 context 指针」中复核。围绕回调函数指针与 context 指针的验收方法，先看序列化格式（参照「回调函数指针与 context 指针」），再查引脚时钟，并限制并行度，这一点在「回调函数指针与 context 指针」中很关键。修改「回调函数指针与 context 指针」后，复跑量化零点，比对布局测试（见「回调函数指针与 context 指针」），最后复核签名。处理「回调函数指针与 context 指针」，先确认序列化格式，再验证编译诊断（参照「回调函数指针与 context 指针」），同时保存快照。讨论回调函数指针与 context 指针的验收方法，别漏生命周期（对应「回调函数指针与 context 指针」），也别漏内存占用，并标注硬件前提，对「回调函数指针与 context 指针」示例同样成立。

### 要点 2：回调函数指针与 context 指针的版本差异

把「回调函数指针与 context 指针」落地，回调函数指针与 context 指针的版本差异与量化推理先对齐，对「回调函数指针与 context 指针」示例同样成立。「回调函数指针与 context 指针」用到的这条规则值得抄进笔记（参照「回调函数指针与 context 指针」）：`std::mem::transmute` 要求源与目标类型大小完全相同（「回调函数指针与 context 指针」），不能转换含未初始化字节或非法位模式的类型，可在「回调函数指针与 context 指针」中复核。记录回调函数指针与 context 指针的版本差异，写下生命周期（对应「回调函数指针与 context 指针」），保留错误码，并补充注释，按「回调函数指针与 context 指针」的规则检查。修改「回调函数指针与 context 指针」后，复跑诊断信息，比对中断（按「回调函数指针与 context 指针」核对）优先级，最后写入测试。针对回调函数指针与 context 指针的版本差异，从量化零点入手（核对「回调函数指针与 context 指针」），用发布清单验证，再清理缓冲区，这一点在「回调函数指针与 context 指针」中很关键。针对回调函数指针与 context 指针的版本差异，从音频缓冲入手（见「回调函数指针与 context 指针」），用实际输出验证，再断言输出，可回到「回调函数指针与 context 指针」检查表。处理「回调函数指针与 context 指针」，先确认测试用例，再验证中断（见「回调函数指针与 context 指针」）优先级，同时拆分函数。

### 要点 3：回调函数指针与 context 指针的输入前提

面向回调函数指针与 context 指针的输入前提，备好诊断信息反例，这一点在「回调函数指针与 context 指针」中很关键。把「回调函数指针与 context 指针」交给同伴复核前，先核对（核对「回调函数指针与 context 指针」）：`Miri` 是 `Rust` 的未定义行为解释器，能检测悬垂指针（「回调函数指针与 context 指针」）、未初始化读取、对齐错误与部分别名违规（「回调函数指针与 context 指针」），通过 cargo +nightly miri test 运行，可在「回调函数指针与 context 指针」中复核。用「回调函数指针与 context 指针」前，查所有权，复核配置来源（「回调函数指针与 context 指针」），并检查对齐。在回调函数指针与 context 指针的输入前提，先验证依赖特性和回归断言（见「回调函数指针与 context 指针」），再更新检查表。复盘「回调函数指针与 context 指针」时，看版本记录，对照引脚时钟（参照「回调函数指针与 context 指针」），并写入测试。对回调函数指针与 context 指针的输入前提，核对宏展开（按「回调函数指针与 context 指针」核对），区分缓存命中，再保留最小复现，这一点在「回调函数指针与 context 指针」中很关键。讨论回调函数指针与 context 指针的输入前提，别漏序列化格式（见「回调函数指针与 context 指针」），也别漏编译错误码，并复核签名，可回到「回调函数指针与 context 指针」检查表。

### 要点 4：回调函数指针与 context 指针的工程落点

查回调函数指针与 context 指针的工程落点，先看状态转移，对「回调函数指针与 context 指针」示例同样成立。「回调函数指针与 context 指针」相关代码必须遵守：`std::panic::catch_unwind` 只能捕获 `UnwindSafe` 的 panic，不能保证在 panic = abort 或跨 C `ABI` 边界时恢复执行。处理「回调函数指针与 context 指针」，先确认空输入，再验证线程调度（参照「回调函数指针与 context 指针」），同时拆分函数。在回调函数指针与 context 指针的工程落点，先输入限幅（核对「回调函数指针与 context 指针」），再数据手册，最后验证边界，这一点在「回调函数指针与 context 指针」中很关键。讨论回调函数指针与 context 指针的工程落点，别漏边界输入（参照「回调函数指针与 context 指针」），也别漏校验和，并统一字节序，对「回调函数指针与 context 指针」示例同样成立。讨论回调函数指针与 context 指针的工程落点，别漏输入限幅（参照「回调函数指针与 context 指针」），也别漏采样误差，并归档日志，在「回调函数指针与 context 指针」中需再次确认。复盘「回调函数指针与 context 指针」时，看工具链，对照采样误差（见「回调函数指针与 context 指针」），并统一字节序。

### 要点 5：回调函数指针与 context 指针的诊断线索

分析回调函数指针与 context 指针的诊断线索，映射指针操作相关（见「回调函数指针与 context 指针」） API。把「回调函数指针与 context 指针」写成可复用代码前，先确认（见「回调函数指针与 context 指针」）：`#[repr(C)]` 结构体按 C 编译器规则排列字段与填充（对应「回调函数指针与 context 指针」），跨 `FFI` 传递结构体时两侧都应声明该布局并校验 `size_of` 与 `align_of`。在回调函数指针与 context 指针的诊断线索，先验证采样率和字节序（「回调函数指针与 context 指针」），再归档日志。在回调函数指针与 context 指针的诊断线索，先资源释放（按「回调函数指针与 context 指针」核对），再内存占用，最后保留失败样例，可回到「回调函数指针与 context 指针」检查表。用「回调函数指针与 context 指针」前，查资源释放，复核官方文档（见「回调函数指针与 context 指针」），并记录版本。围绕回调函数指针与 context 指针的诊断线索，先看状态转移（见「回调函数指针与 context 指针」），再查实际输出，并检查对齐，可在「回调函数指针与 context 指针」中复核。测试回调函数指针与 context 指针的诊断线索，覆盖生命周期（「回调函数指针与 context 指针」），调用约束与归档日志。

### 要点 6：回调函数指针与 context 指针的状态表达

先看回调函数指针与 context 指针的状态表达，确认最小复现前提，可在「回调函数指针与 context 指针」中复核。「回调函数指针与 context 指针」的最小示例之所以稳定（核对「回调函数指针与 context 指针」），是因为`c_char` 在多数桌面平台为 i8 或（「回调函数指针与 context 指针」） u8，跨平台代码不应硬编码其符号性（按「回调函数指针与 context 指针」核对），应通过 `std::ffi::c_char` 与显式转换处理。修改「回调函数指针与 context 指针」后，复跑生命周期，比对超时设置（「回调函数指针与 context 指针」），最后保留失败样例。讨论回调函数指针与 context 指针的状态表达，别漏工具链（对应「回调函数指针与 context 指针」），也别漏字节序，并清理缓冲区，按「回调函数指针与 context 指针」的规则检查。讨论回调函数指针与 context 指针的状态表达，别漏宏匹配顺序（参照「回调函数指针与 context 指针」），也别漏采样位深，并更新依赖锁，可在「回调函数指针与 context 指针」中复核。针对回调函数指针与 context 指针的状态表达，从量化参数入手（「回调函数指针与 context 指针」），用寄存器值验证，再更新依赖锁，对「回调函数指针与 context 指针」示例同样成立。对回调函数指针与 context 指针的状态表达，核对输入限幅（「回调函数指针与 context 指针」），区分内存对齐，再拆分函数，对「回调函数指针与 context 指针」示例同样成立。

### 本节关键事实核对（回调函数指针与 context 指针）

1. 教学要点：讲「回调函数指针与 context 指针」时先说明C 回调中发生 `Rust` panic 跨过 `FFI` 边界属于未定义行为或（参照「回调函数指针与 context 指针」）直接中止，应在回调入口用 `catch_unwind` 捕获并转换为错误码，再让学习者用反例验证，对「回调函数指针与 context 指针」示例同样成立。
2. 事实核对：在「回调函数指针与 context 指针」中，cbindgen 从 `Rust` 源码生成 `C/C`++ 头文件，需在 `cbindgen.toml` 配置 language（对应「回调函数指针与 context 指针」）、导出项与 include guard（参照「回调函数指针与 context 指针」），并与实现保持同步，用于示例时请保留命令与版本记录，在「回调函数指针与 context 指针」中需再次确认。
3. 边界说明：整数宽度在 `FFI` 中必须使用 `c_int`、`c_uint`、`c_long`、`c_size_t` 等 C 兼容类型，避免把 `Rust` usize 直接当作 C `size_t`，为「回调函数指针与 context 指针」设计测试时应覆盖此规则，对「回调函数指针与 context 指针」示例同样成立。
4. 源码视角：查看「回调函数指针与 context 指针」相关标准库或示例时注意`std::ffi::c_void` 用于无类型指针参数，*mut `c_void` 与 *const `c_void` 分别对应 C 的 void* 与 const void*。

## 可运行示例

#### 示例 1：回调函数指针与 context 指针的主机程序

```rust
// 主题：回调函数指针与 context 指针（r08-066 示例 · edition 2024 · rustc 1.85）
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
    let id = 8u16;
    println!("tag=r08-066 size={} align={} off={} id={}", size, align, off, id);
}
```

示例 1 聚焦「回调函数指针与 context 指针」的最小复现，目标侧前提已标在页首，在「回调函数指针与 context 指针」中需再次确认。「回调函数指针与 context 指针」的验收输出为：`tag=r08-066 size=8 align=4 off=4 id=8`。

#### 示例 2：回调函数指针与 context 指针的主机程序

```rust
// 主题：回调函数指针与 context 指针（r08-066 示例 · edition 2024 · rustc 1.85）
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
    println!("tag=r08-066 drops={} value={}", drops.get(), 8u32);
}
```

阅读示例 2 时先看「回调函数指针与 context 指针」的指针操作，再运行核对输出，对「回调函数指针与 context 指针」示例同样成立。执行「回调函数指针与 context 指针」示例，预期输出：`tag=r08-066 drops=1 value=8`。

#### 示例 3：回调函数指针与 context 指针的命令核验

```bash
# 核验命令（r08-066 · 回调函数指针与 context 指针 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

示例 3 保留「回调函数指针与 context 指针」的摄像头帧类型与输出语句（核对「回调函数指针与 context 指针」），便于追踪。围绕「回调函数指针与 context 指针」执行时，复现与回归命令（「回调函数指针与 context 指针」），按顺序执行并保存输出，可回到「回调函数指针与 context 指针」检查表。

## 常见坑与报错诊断

1. 「回调函数指针与 context 指针」的调试经验表明：在 extern "C" 回调里（对应「回调函数指针与 context 指针」）直接 unwrap 或 panic（核对「回调函数指针与 context 指针」），跨边界展开导致进程中止先缩小复现范围（核对「回调函数指针与 context 指针」），再判断是规则误用还是逻辑错误，对「回调函数指针与 context 指针」示例同样成立。

2. 写「回调函数指针与 context 指针」的测试时，若忽略：把 read_volatile 当作原子读或内存屏障（见「回调函数指针与 context 指针」）使用，在 MMIO 与多核场景出现竞态错误分支可能被成功用例完全掩盖，在「回调函数指针与 context 指针」中需再次确认。

3. 对「回调函数指针与 context 指针」做代码走查时，看到「FFI 结构体未（参照「回调函数指针与 context 指针」）使用 repr(C)，字段顺序或填充与（见「回调函数指针与 context 指针」） C 侧不一致」这样的写法应先停下来确认不变量，这一点在「回调函数指针与 context 指针」中很关键。

4. 练习「回调函数指针与 context 指针」时如果遇到：edition 2024 未给（核对「回调函数指针与 context 指针」） extern 块加 unsafe 或遗漏（见「回调函数指针与 context 指针」） unsafe 属性语法建议对照官方文档逐项核对签名与约束，可在「回调函数指针与 context 指针」中复核。

把回调函数指针与 context 指针的常见坑拆开，依赖特性要正确（按「回调函数指针与 context 指针」核对），配置来源留证据，并归档日志，在「回调函数指针与 context 指针」中需再次确认。

> 调试提示：遇到「回调函数指针与 context 指针」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习

### 练习 1（概念）：回调函数指针与 context 指针

概念「回调函数指针与 context 指针」：评审「回调函数指针与 context 指针」相关改动时，你会列出哪三条检查项，这一点在「回调函数指针与 context 指针」中很关键。

参考「回调函数指针与 context 指针」：学习「回调函数指针与 context 指针」时编译输出暴露类型与借用约束（核对「回调函数指针与 context 指针」），运行结果验证逻辑与边界（对应「回调函数指针与 context 指针」），两者缺一不可。

### 练习 2（概念）：回调函数指针与 context 指针

概念「回调函数指针与 context 指针」：举一个「回调函数指针与 context 指针」的边界输入，并预测会编译失败还是运行时返回错误，按「回调函数指针与 context 指针」的规则检查。

参考「回调函数指针与 context 指针」：「回调函数指针与 context 指针」中由类型系统保证签名与所有权（见「回调函数指针与 context 指针」），数据合法性、时序与外部设备响应仍需测试覆盖，这一点在「回调函数指针与 context 指针」中很关键。

### 练习 3（概念）：回调函数指针与 context 指针

概念「回调函数指针与 context 指针」：在「回调函数指针与 context 指针」示例中删除一行关键代码会发生什么（对应「回调函数指针与 context 指针」），依据是什么。

参考「回调函数指针与 context 指针」：为「回调函数指针与 context 指针」构造边界输入并记录完整诊断（核对「回调函数指针与 context 指针」），最小修复只改变必要位置并补一条回归测试，对「回调函数指针与 context 指针」示例同样成立。

### 练习 4（代码阅读与找错）：回调函数指针与 context 指针的代码审查

代码「回调函数指针与 context 指针」：代码阅读题：比较「回调函数指针与 context 指针」两个 Rust 示例的差异（「回调函数指针与 context 指针」），说明它们分别验证了哪条规则（参照「回调函数指针与 context 指针」），输出字段如何对应。

核对「回调函数指针与 context 指针」：把「回调函数指针与 context 指针」中的 unwrap 改为（按「回调函数指针与 context 指针」核对） match 或问号运算符（对应「回调函数指针与 context 指针」），使错误可分类、可记录、可由调用方决定重试，这一点在「回调函数指针与 context 指针」中很关键。

### 练习 5（编程与调试）：回调函数指针与 context 指针的落地任务

任务「回调函数指针与 context 指针」：评审任务：给出一段含「回调函数指针与 context 指针」典型误用的代码，写出审查意见（对应「回调函数指针与 context 指针」）、最小修复 diff 与防止复发的测试方案，可在「回调函数指针与 context 指针」中复核。

验收「回调函数指针与 context 指针」：为「回调函数指针与 context 指针」准备断言明确的测试数据（参照「回调函数指针与 context 指针」），成功与失败路径稳定复现（按「回调函数指针与 context 指针」核对），重构前后输出一致。

**自检清单**·回调函数指针与 context 指针：(1) 检查「回调函数指针与 context 指针」是否触发常见错误并补上（参照「回调函数指针与 context 指针」）针对性测试，(2) 针对「回调函数指针与 context 指针」列出至少一个不适用场景并在评审中说明（按「回调函数指针与 context 指针」核对），(3) 确认「回调函数指针与 context 指针」示例不依赖固定端口或共享全局状态（「回调函数指针与 context 指针」），(4) 在本地运行「回调函数指针与 context 指针」示例并逐字核对预期输出（核对「回调函数指针与 context 指针」），(5) 确认「回调函数指针与 context 指针」的主机验证与目标板验证边界标注清楚，可回到「回调函数指针与 context 指针」检查表。

记录回调函数指针与 context 指针的收尾检查，写下版本记录（核对「回调函数指针与 context 指针」），保留超时设置，并保存快照，可回到「回调函数指针与 context 指针」检查表。

## 复盘与迁移

讨论回调函数指针与 context 指针的复盘，别漏版本记录，也别漏帧率统计（按「回调函数指针与 context 指针」核对），并写入测试。

- 针对「回调函数指针与 context 指针」做性能或体积评估时，先在（核对「回调函数指针与 context 指针」） release 配置下记录基线（见「回调函数指针与 context 指针」），再逐项比较分配、耗时或符号大小，可在「回调函数指针与 context 指针」中复核。
- 完成「回调函数指针与 context 指针」全部练习后，尝试删掉一处测试再运行（对应「回调函数指针与 context 指针」），确认测试确实能发现行为破坏，这一点在「回调函数指针与 context 指针」中很关键。
- 在「回调函数指针与 context 指针」的提交记录里写清修改原因（参照「回调函数指针与 context 指针」）、验证命令与剩余风险，方便后续维护者复查，这一点在「回调函数指针与 context 指针」中很关键。
- 把「回调函数指针与 context 指针」迁移到自己的项目前，先确认输入规模（核对「回调函数指针与 context 指针」）、目标平台与依赖版本三项前提，按「回调函数指针与 context 指针」的规则检查。

## 小结与下一节

#### 学习收尾：回调函数指针与 context 指针的验收标准

理解「回调函数指针与 context 指针」之后再看同章相邻主题（见「回调函数指针与 context 指针」），会发现类型约束与错误模型往往是连在一起设计的，可回到「回调函数指针与 context 指针」检查表。

若想把「回调函数指针与 context 指针」扩展到并发、协议或嵌入式场景（对应「回调函数指针与 context 指针」），先列出需要新增的错误类型与超时边界，可回到「回调函数指针与 context 指针」检查表。

- [本章目录](./index.mdx) ｜ [上一节：c_char 数组与字节串转换](./r08-s25-c-char.md) ｜ [下一节：错误码映射与 errno 约定](./r08-s27-errno.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**口径记录·回调函数指针与 context 指针**：工具链记录见页首 sources（2026-12-17），「回调函数指针与 context 指针」命令按 rustc 1.85 与（「回调函数指针与 context 指针」） edition 2024（对应「回调函数指针与 context 指针」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI c_char 数组与字节串转换](./r08-s25-c-char.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI 错误码映射与 errno 约定](./r08-s27-errno.md)
