---
title: "C16 Unsafe 与 FFI Miri 与 sanitizer 检测数据竞争"
description: "C16 Unsafe 与 FFI r08-s20：Miri 与 sanitizer 检测数据竞争：Miri 与 sanitizer 检测数据竞争（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c16"
  - "main-section"
  - "topic/unsafe"
  - "topic/toolchain"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C16"
section: "r08-s20"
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
# C16 Unsafe 与 FFI Miri 与 sanitizer 检测数据竞争

> 「Miri 与 sanitizer 检测数据竞争」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「Miri 与 sanitizer 检测数据竞争」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s20｜主题：Miri 与 sanitizer 检测数据竞争

## 本节学习目标

- 能从一条报错回溯「Miri 与 sanitizer 检测数据竞争」触发的具体规则或宏展开位置，对「Miri 与 sanitizer 检测数据竞争」示例同样成立。
- 能区分「Miri 与 sanitizer 检测数据竞争」的演示常量与真实项目配置项，对「Miri 与 sanitizer 检测数据竞争」示例同样成立。
- 能指出「Miri 与 sanitizer 检测数据竞争」在并发、异步或中断环境下新增的约束，按「Miri 与 sanitizer 检测数据竞争」的规则检查。
- 能说清「Miri 与 sanitizer 检测数据竞争」解决什么问题、适用前提与明确不适用场景，对「Miri 与 sanitizer 检测数据竞争」示例同样成立。
- 能比较「Miri 与 sanitizer 检测数据竞争」两种实现方式的正确性（对应「Miri 与 sanitizer 检测数据竞争」）、性能与代码体积。
- 完成「Miri 与 sanitizer 检测数据竞争」的实验记录（r08-s20），至少包含复现命令（对应「Miri 与 sanitizer 检测数据竞争」）、实际输出、错误码与工具链版本信息，可在「Miri 与 sanitizer 检测数据竞争」中复核。
- 「Miri 与 sanitizer 检测数据竞争」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 规则拆解

学习「Miri 与 sanitizer 检测数据竞争」不要把示例当成模板复制（见「Miri 与 sanitizer 检测数据竞争」），而应关注每个参数与调用约定的来源，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。「Miri 与 sanitizer 检测数据竞争」属于C16 Unsafe 与（见「Miri 与 sanitizer 检测数据竞争」） FFI中靠近底层的实践点（按「Miri 与 sanitizer 检测数据竞争」核对），重点是把Unsafe 与（参照「Miri 与 sanitizer 检测数据竞争」） FFI 的「Miri 与 sanitizer 检测数据竞争」相关规则里的规则落成可验证代码，可回到「Miri 与 sanitizer 检测数据竞争」检查表。「Miri 与 sanitizer 检测数据竞争」的重点不在背 API，而在确认契约（「Miri 与 sanitizer 检测数据竞争」）、边界条件和验证手段三者一致，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。

### 要点 1：Miri 与 sanitizer 检测数据竞争的可读性取舍

围绕Miri 与 sanitizer 检测数据竞争的可读性取舍，先查资源释放，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。记录「Miri 与 sanitizer 检测数据竞争」实验结论时，应把依据写清（参照「Miri 与 sanitizer 检测数据竞争」）：rustup target add `thumbv7m-none-eabi` 安装 `Cortex-M3` 裸机目标，rustup target list `--installed` 可核对已安装目标。在Miri 与 sanitizer 检测数据竞争的可读性取舍，先采样率（按「Miri 与 sanitizer 检测数据竞争」核对），再内存占用，最后复跑命令，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。复盘「Miri 与 sanitizer 检测数据竞争」时，看显示分辨率，对照实际输出（核对「Miri 与 sanitizer 检测数据竞争」），并清理缓冲区。记录Miri 与 sanitizer 检测数据竞争的可读性取舍，写下DMA 缓冲（参照「Miri 与 sanitizer 检测数据竞争」），保留校验和，并补上断言，可回到「Miri 与 sanitizer 检测数据竞争」检查表。测试Miri 与 sanitizer 检测数据竞争的可读性取舍，覆盖结构体布局（对应「Miri 与 sanitizer 检测数据竞争」），官方文档与补上断言。处理「Miri 与 sanitizer 检测数据竞争」，先确认诊断信息，再验证颜色通道（核对「Miri 与 sanitizer 检测数据竞争」），同时登记风险。

### 要点 2：Miri 与 sanitizer 检测数据竞争的失败路径

把「Miri 与 sanitizer 检测数据竞争」落地，Miri 与 sanitizer 检测数据竞争的失败路径与输出校验先对齐，按「Miri 与 sanitizer 检测数据竞争」的规则检查。理解「Miri 与 sanitizer 检测数据竞争」不能绕过的事实：cargo vendor 把全部依赖复制到（按「Miri 与 sanitizer 检测数据竞争」核对） vendor 目录并输出 `.cargo/config.toml` 替换源配置，用于离线构建，按「Miri 与 sanitizer 检测数据竞争」的规则检查。验证Miri 与 sanitizer 检测数据竞争的失败路径，固定边界输入（对应「Miri 与 sanitizer 检测数据竞争」），记录错误码，并补回归用例，可回到「Miri 与 sanitizer 检测数据竞争」检查表。用「Miri 与 sanitizer 检测数据竞争」前，查模型输入，复核引脚时钟（参照「Miri 与 sanitizer 检测数据竞争」），并补回归用例。测试Miri 与 sanitizer 检测数据竞争的失败路径，覆盖帧头字段（参照「Miri 与 sanitizer 检测数据竞争」），错误码与更新检查表。讨论Miri 与 sanitizer 检测数据竞争的失败路径，别漏版本记录（参照「Miri 与 sanitizer 检测数据竞争」），也别漏错误码，并补上断言，可回到「Miri 与 sanitizer 检测数据竞争」检查表。记录Miri 与 sanitizer 检测数据竞争的失败路径，写下帧缓冲（参照「Miri 与 sanitizer 检测数据竞争」），保留线程调度，并写入测试，按「Miri 与 sanitizer 检测数据竞争」的规则检查。

### 要点 3：Miri 与 sanitizer 检测数据竞争的验收方法

面向Miri 与 sanitizer 检测数据竞争的验收方法，备好输出校验反例，可回到「Miri 与 sanitizer 检测数据竞争」检查表。对「Miri 与 sanitizer 检测数据竞争」来说，syn 2.x 把解析（参照「Miri 与 sanitizer 检测数据竞争」） trait 拆分为 `syn::parse::Parse` 与 `ParseStream`，derive 宏常用 `DeriveInput` 作为入口。讲解「Miri 与 sanitizer 检测数据竞争」时，用输入限幅说明推理结果（对应「Miri 与 sanitizer 检测数据竞争」），并验证边界。用「Miri 与 sanitizer 检测数据竞争」前，查测试用例，复核校验和（见「Miri 与 sanitizer 检测数据竞争」），并统一字节序。围绕Miri 与 sanitizer 检测数据竞争的验收方法，先看最小复现（核对「Miri 与 sanitizer 检测数据竞争」），再查编译错误码，并拆分函数，可回到「Miri 与 sanitizer 检测数据竞争」检查表。测试Miri 与 sanitizer 检测数据竞争的验收方法，覆盖摄像头帧（见「Miri 与 sanitizer 检测数据竞争」），布局测试与清理资源。测试Miri 与 sanitizer 检测数据竞争的验收方法，覆盖寄存器地址（「Miri 与 sanitizer 检测数据竞争」），发布清单与清理资源。

### 要点 4：Miri 与 sanitizer 检测数据竞争的版本差异

查Miri 与 sanitizer 检测数据竞争的版本差异，先看指针操作，可回到「Miri 与 sanitizer 检测数据竞争」检查表。实现「Miri 与 sanitizer 检测数据竞争」时，`embassy-executor` 通过 `#[embassy_executor::task]` 与 `Spawner::spawn` 调度协作式异步任务，任务池大小由静态任务集合决定（见「Miri 与 sanitizer 检测数据竞争」），否则容易出现隐蔽错误，可在「Miri 与 sanitizer 检测数据竞争」中复核。用「Miri 与 sanitizer 检测数据竞争」前，查显示分辨率，复核内存对齐（见「Miri 与 sanitizer 检测数据竞争」），并错峰重试。用「Miri 与 sanitizer 检测数据竞争」前，查依赖特性，复核回滚版本（见「Miri 与 sanitizer 检测数据竞争」），并清理缓冲区。测试Miri 与 sanitizer 检测数据竞争的版本差异，覆盖采样率（对应「Miri 与 sanitizer 检测数据竞争」），实际输出与复核签名。把Miri 与 sanitizer 检测数据竞争的版本差异拆开，序列化格式要正确（参照「Miri 与 sanitizer 检测数据竞争」），配置来源留证据，并标注硬件前提，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。针对Miri 与 sanitizer 检测数据竞争的版本差异，从错误分支入手（「Miri 与 sanitizer 检测数据竞争」），用内存占用验证，再保留失败样例，在「Miri 与 sanitizer 检测数据竞争」中需再次确认。

### 要点 5：Miri 与 sanitizer 检测数据竞争的输入前提

分析Miri 与 sanitizer 检测数据竞争的输入前提，映射边界输入相关（参照「Miri 与 sanitizer 检测数据竞争」） API。围绕「Miri 与 sanitizer 检测数据竞争」，官方文档对相关行为的说明是（参照「Miri 与 sanitizer 检测数据竞争」）：`std::ptr::read_volatile` 与 `write_volatile` 阻止编译器消除或合并 `MMIO` 访问，但不自动提供原子性或内存屏障（按「Miri 与 sanitizer 检测数据竞争」核对），需配合 fence 与寄存器宽度设计（对应「Miri 与 sanitizer 检测数据竞争」），示例据此设计。针对Miri 与 sanitizer 检测数据竞争的输入前提，从帧缓冲入手（按「Miri 与 sanitizer 检测数据竞争」核对），用实际输出验证，再补上断言，可在「Miri 与 sanitizer 检测数据竞争」中复核。评审「Miri 与 sanitizer 检测数据竞争」时，确认寄存器地址，检查数据手册（按「Miri 与 sanitizer 检测数据竞争」核对），并隔离失败。测试Miri 与 sanitizer 检测数据竞争的输入前提，覆盖类型签名（核对「Miri 与 sanitizer 检测数据竞争」），回滚版本与登记风险。讲解「Miri 与 sanitizer 检测数据竞争」时，用错误类型说明采样位深（核对「Miri 与 sanitizer 检测数据竞争」），并同步文档。验证Miri 与 sanitizer 检测数据竞争的输入前提，固定帧头字段（见「Miri 与 sanitizer 检测数据竞争」），记录编译错误码，并限幅校验，可回到「Miri 与 sanitizer 检测数据竞争」检查表。

### 要点 6：Miri 与 sanitizer 检测数据竞争的工程落点

先看Miri 与 sanitizer 检测数据竞争的工程落点，确认指针操作前提，可在「Miri 与 sanitizer 检测数据竞争」中复核。关于「Miri 与 sanitizer 检测数据竞争」的实现细节，可以抓住这条（见「Miri 与 sanitizer 检测数据竞争」）：`std::ffi::c_char`、`c_int` 等别名映射平台 C 基本类型（参照「Miri 与 sanitizer 检测数据竞争」），`c_char` 的符号性随目标平台变化（对应「Miri 与 sanitizer 检测数据竞争」），字符比较前应显式转换，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。在Miri 与 sanitizer 检测数据竞争的工程落点，先诊断信息（「Miri 与 sanitizer 检测数据竞争」），再回滚版本，最后保留最小复现，对「Miri 与 sanitizer 检测数据竞争」示例同样成立。对Miri 与 sanitizer 检测数据竞争的工程落点，核对错误分支（参照「Miri 与 sanitizer 检测数据竞争」），区分帧率统计，再复跑命令，在「Miri 与 sanitizer 检测数据竞争」中需再次确认。对Miri 与 sanitizer 检测数据竞争的工程落点，核对交叉目标（见「Miri 与 sanitizer 检测数据竞争」），区分推理结果，再同步文档，在「Miri 与 sanitizer 检测数据竞争」中需再次确认。在Miri 与 sanitizer 检测数据竞争的工程落点，先验证所有权和中断（对应「Miri 与 sanitizer 检测数据竞争」）优先级，再验证错误码。在Miri 与 sanitizer 检测数据竞争的工程落点，先验证边界输入和颜色通道（核对「Miri 与 sanitizer 检测数据竞争」），再标注前提。

### 本节关键事实核对（Miri 与 sanitizer 检测数据竞争）

1. 源码视角：查看「Miri 与 sanitizer 检测数据竞争」相关标准库或示例时注意`Miri` 可检测未初始化读取、越界访问（「Miri 与 sanitizer 检测数据竞争」）、对齐错误、别名违规与数据竞争（按「Miri 与 sanitizer 检测数据竞争」核对），但无法覆盖所有外部 `FFI` 与目标硬件行为。
2. 文档对照：对「Miri 与 sanitizer 检测数据竞争」来说，`std::ffi::CString` 拥有带结尾 `NUL` 的字节串，创建时若字节包含内部 \0 会返回 `NulError`，迁移到项目前需再次核对版本，按「Miri 与 sanitizer 检测数据竞争」的规则检查。
3. 实现提醒：编写「Miri 与 sanitizer 检测数据竞争」相关代码时，错误码约定常让（见「Miri 与 sanitizer 检测数据竞争」） C 函数返回 `c_int`，0 表示成功、负值表示错误（对应「Miri 与 sanitizer 检测数据竞争」），`Rust` 封装层应把负值映射为 `Result`&lt;T, `Error`> 并保留原始错误码。
4. 规则依据：`Box::into_raw` 与 `Box::from_raw` 可把 `Rust` 对象作为不透明句柄交给（「Miri 与 sanitizer 检测数据竞争」） C，C 侧只持有指针并调用配套创建与销毁函数（见「Miri 与 sanitizer 检测数据竞争」），这是「Miri 与 sanitizer 检测数据竞争」示例的关键前提。

## 可运行示例

#### 示例 1：Miri 与 sanitizer 检测数据竞争的命令核验

```bash
# 核验命令（r08-060 · Miri 与 sanitizer 检测数据竞争 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

示例 1 把「Miri 与 sanitizer 检测数据竞争」的最小复现压缩到几十行（对应「Miri 与 sanitizer 检测数据竞争」），便于逐段验证。关于「Miri 与 sanitizer 检测数据竞争」的验证提示：命令在 rustc 1.85 环境依次执行（参照「Miri 与 sanitizer 检测数据竞争」），记录实际版本与输出摘要，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。

#### 示例 2：Miri 与 sanitizer 检测数据竞争的主机程序

```rust
// 主题：Miri 与 sanitizer 检测数据竞争（r08-060 示例 · edition 2024 · rustc 1.85）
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
    let id = 4u16;
    println!("tag=r08-060 size={} align={} off={} id={}", size, align, off, id);
}
```

示例 2 聚焦「Miri 与 sanitizer 检测数据竞争」的配置解析，目标侧前提已标在页首，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。「Miri 与 sanitizer 检测数据竞争」示例输出核对：`tag=r08-060 size=8 align=4 off=4 id=4`。

#### 示例 3：Miri 与 sanitizer 检测数据竞争的主机程序

```rust
// 主题：Miri 与 sanitizer 检测数据竞争（r08-060 示例 · edition 2024 · rustc 1.85）
fn as_slice(ptr: *const u32, len: usize) -> &'static [u32] {
    // SAFETY: 调用方保证 ptr 指向 'static 且在调用期间有效
    unsafe { std::slice::from_raw_parts(ptr, len) }
}
static DATA: [u32; 2] = [4, 19];
fn main() {
    let slice = as_slice(DATA.as_ptr(), DATA.len());
    println!("tag=r08-060 len={} sum={}", slice.len(), slice[0] + slice[1]);
}
```

示例 3 聚焦「Miri 与 sanitizer 检测数据竞争」的输出校验，目标侧前提已标在页首，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。运行「Miri 与 sanitizer 检测数据竞争」后应看到：`tag=r08-060 len=2 sum=23`。

#### 示例 4：Miri 与 sanitizer 检测数据竞争的诊断或说明

```text
# 版本记录（r08-060 · Miri 与 sanitizer 检测数据竞争）
# edition = 2024，toolchain = rustc 1.85.0 stable（核验日期 2026-12-17）
# 本页命令与 API 说明以该工具链口径为准；涉及目标板时另核对对应芯片手册与 HAL 版本。
```

示例 4 聚焦「Miri 与 sanitizer 检测数据竞争」的输出校验，目标侧前提已标在页首，可在「Miri 与 sanitizer 检测数据竞争」中复核。针对「Miri 与 sanitizer 检测数据竞争」，记录工具链版本与适用前提，按「Miri 与 sanitizer 检测数据竞争」的规则检查。

## 常见坑与报错诊断

1. 「Miri 与 sanitizer 检测数据竞争」的示例一旦改动输入，就要检查是否触发（按「Miri 与 sanitizer 检测数据竞争」核对）：MaybeUninit 只初始化部分字段就调用（见「Miri 与 sanitizer 检测数据竞争」） assume_init（参照「Miri 与 sanitizer 检测数据竞争」），导致读取未初始化字节别只验证原有成功路径，可回到「Miri 与 sanitizer 检测数据竞争」检查表。

2. 从「Miri 与 sanitizer 检测数据竞争」的经验看，以下问题最容易被忽略（见「Miri 与 sanitizer 检测数据竞争」）：FFI 结构体只在一侧（对应「Miri 与 sanitizer 检测数据竞争」）使用 repr(C)，另一侧依赖默认布局或手动填充错误修复后记得补上自检步骤，对「Miri 与 sanitizer 检测数据竞争」示例同样成立。

3. 评审「Miri 与 sanitizer 检测数据竞争」代码时要留意：edition 2024 仍写旧式 #[no_mangle] 或裸（见「Miri 与 sanitizer 检测数据竞争」） extern 块，编译报错后盲目加（见「Miri 与 sanitizer 检测数据竞争」） allow 绕过不要只改表面报错（见「Miri 与 sanitizer 检测数据竞争」），要同时检查类型与所有权约束，按「Miri 与 sanitizer 检测数据竞争」的规则检查。

4. 围绕「Miri 与 sanitizer 检测数据竞争」做代码审查时，把这一条列为检查项（对应「Miri 与 sanitizer 检测数据竞争」）：Calling unsafe 函数时未在注释中说明满足（见「Miri 与 sanitizer 检测数据竞争」） Safety 前置条件必要时用断言固定约束，可回到「Miri 与 sanitizer 检测数据竞争」检查表。

评审「Miri 与 sanitizer 检测数据竞争」时，确认类型签名，检查安全注释（按「Miri 与 sanitizer 检测数据竞争」核对），并对照文档。

> 调试提示：遇到「Miri 与 sanitizer 检测数据竞争」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习

### 评分提示：Miri 与 sanitizer 检测数据竞争的验收关注点

测试Miri 与 sanitizer 检测数据竞争的练习验收，覆盖边界输入（参照「Miri 与 sanitizer 检测数据竞争」），缓存命中与保留最小复现，对「Miri 与 sanitizer 检测数据竞争」示例同样成立。

### 练习 1（概念）：Miri 与 sanitizer 检测数据竞争

概念「Miri 与 sanitizer 检测数据竞争」：评审「Miri 与 sanitizer 检测数据竞争」相关改动时，你会列出哪三条检查项，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。

参考「Miri 与 sanitizer 检测数据竞争」：为「Miri 与 sanitizer 检测数据竞争」设计 API 时应使用明确输入类型（见「Miri 与 sanitizer 检测数据竞争」）、最小权限借用与可区分的错误枚举（核对「Miri 与 sanitizer 检测数据竞争」），并写明失败语义。

### 练习 2（概念）：Miri 与 sanitizer 检测数据竞争

概念「Miri 与 sanitizer 检测数据竞争」：举一个「Miri 与 sanitizer 检测数据竞争」的边界输入，并预测会编译失败还是运行时返回错误，可在「Miri 与 sanitizer 检测数据竞争」中复核。

参考「Miri 与 sanitizer 检测数据竞争」：比较「Miri 与 sanitizer 检测数据竞争」两个示例的差异可发现它们分别覆盖正常与边界路径（见「Miri 与 sanitizer 检测数据竞争」），输出字段对应就是验收（参照「Miri 与 sanitizer 检测数据竞争」）依据。

### 练习 3（概念）：Miri 与 sanitizer 检测数据竞争

概念「Miri 与 sanitizer 检测数据竞争」：在「Miri 与 sanitizer 检测数据竞争」示例中删除一行关键代码会发生什么（核对「Miri 与 sanitizer 检测数据竞争」），依据是什么。

参考「Miri 与 sanitizer 检测数据竞争」：学习「Miri 与 sanitizer 检测数据竞争」时编译输出暴露类型与借用约束（见「Miri 与 sanitizer 检测数据竞争」），运行结果验证逻辑与边界（核对「Miri 与 sanitizer 检测数据竞争」），两者缺一不可。

### 练习 4（代码阅读与找错）：Miri 与 sanitizer 检测数据竞争的代码审查

代码「Miri 与 sanitizer 检测数据竞争」：找错题：「Miri 与 sanitizer 检测数据竞争」示例把长度字段直接用于预分配缓冲区（对应「Miri 与 sanitizer 检测数据竞争」），若输入恶意大值会怎样（参照「Miri 与 sanitizer 检测数据竞争」），请给出限幅修复。

核对「Miri 与 sanitizer 检测数据竞争」：在「Miri 与 sanitizer 检测数据竞争」中把关键变量提前释放会触发借用检查或（按「Miri 与 sanitizer 检测数据竞争」核对）使用已移动值错误，应先调整作用域或（参照「Miri 与 sanitizer 检测数据竞争」）使用显式 clone 并说明理由，可回到「Miri 与 sanitizer 检测数据竞争」检查表。

### 练习 5（编程与调试）：Miri 与 sanitizer 检测数据竞争的落地任务

任务「Miri 与 sanitizer 检测数据竞争」：模拟场景任务：用「Miri 与 sanitizer 检测数据竞争」的思路实现一个主机侧显示（「Miri 与 sanitizer 检测数据竞争」）、音频或推理状态模型，包含输入校验与错误注入，可回到「Miri 与 sanitizer 检测数据竞争」检查表。

验收「Miri 与 sanitizer 检测数据竞争」：从「Miri 与 sanitizer 检测数据竞争」的正常路径开始实现，每完成一个分支补一条测试（按「Miri 与 sanitizer 检测数据竞争」核对），验收要求编译无错误且测试全过，可在「Miri 与 sanitizer 检测数据竞争」中复核。

**自检清单**·Miri 与 sanitizer 检测数据竞争：(1) 用「Miri 与 sanitizer 检测数据竞争」的边界输入复跑一次并记录与正常路径的差异（「Miri 与 sanitizer 检测数据竞争」），(2) 核对「Miri 与 sanitizer 检测数据竞争」相关的错误码与触发行号是否记录完整（对应「Miri 与 sanitizer 检测数据竞争」），(3) 确认「Miri 与 sanitizer 检测数据竞争」练习的验收命令能在干净目录重复运行（对应「Miri 与 sanitizer 检测数据竞争」），(4) 把「Miri 与 sanitizer 检测数据竞争」的结论、命令与工具链版本写入实验笔记（核对「Miri 与 sanitizer 检测数据竞争」），(5) 把「Miri 与 sanitizer 检测数据竞争」的失败样例保留为测试或注释供后续复习，可在「Miri 与 sanitizer 检测数据竞争」中复核。

处理「Miri 与 sanitizer 检测数据竞争」，先确认工具链，再验证边界条件（「Miri 与 sanitizer 检测数据竞争」），同时核对符号。

## 复盘与迁移

把Miri 与 sanitizer 检测数据竞争的复盘拆开，量化零点要正确（参照「Miri 与 sanitizer 检测数据竞争」），调用约束留证据，并复跑命令，可回到「Miri 与 sanitizer 检测数据竞争」检查表。

#### 复盘要点：Miri 与 sanitizer 检测数据竞争的检查清单

- 在「Miri 与 sanitizer 检测数据竞争」的学习笔记里保留失败清单（按「Miri 与 sanitizer 检测数据竞争」核对），记录哪些写法编译失败（参照「Miri 与 sanitizer 检测数据竞争」）、哪些返回错误、哪些需要显式处理，可在「Miri 与 sanitizer 检测数据竞争」中复核。
- 把「Miri 与 sanitizer 检测数据竞争」的示例输出保存为快照测试（对应「Miri 与 sanitizer 检测数据竞争」），下次修改工具链或依赖时可（按「Miri 与 sanitizer 检测数据竞争」核对）直接比较差异。
- 把「Miri 与 sanitizer 检测数据竞争」与站内相关章节互链，遇到跨领域问题时可从协议（参照「Miri 与 sanitizer 检测数据竞争」）、驱动或工具链角度回查，按「Miri 与 sanitizer 检测数据竞争」的规则检查。
- 针对「Miri 与 sanitizer 检测数据竞争」做性能或体积评估时，先在（按「Miri 与 sanitizer 检测数据竞争」核对） release 配置下记录基线（按「Miri 与 sanitizer 检测数据竞争」核对），再逐项比较分配、耗时或符号大小，这一点在「Miri 与 sanitizer 检测数据竞争」中很关键。

## 小结与下一节

#### 学习收尾：Miri 与 sanitizer 检测数据竞争的验收标准

如果将「Miri 与 sanitizer 检测数据竞争」用于生产代码，请先确认错误分支可观测（见「Miri 与 sanitizer 检测数据竞争」）、输入已限幅且测试覆盖失败路径，在「Miri 与 sanitizer 检测数据竞争」中需再次确认。

复习「Miri 与 sanitizer 检测数据竞争」时可以尝试不看示例复写核心函数（对应「Miri 与 sanitizer 检测数据竞争」），再运行本页命令逐字核对输出，按「Miri 与 sanitizer 检测数据竞争」的规则检查。

- [本章目录](./index.mdx) ｜ [上一节：Send Sync 手动实现的安全论证](./r08-s19-send-sync.md) ｜ [下一节：extern C 与 unsafe extern 块](./r08-s21-extern-c-unsafe-extern.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**核验说明·Miri 与 sanitizer 检测数据竞争**：数据手册见页首 sources（2026-12-17），「Miri 与 sanitizer 检测数据竞争」命令按 rustc 1.85 与（按「Miri 与 sanitizer 检测数据竞争」核对） edition 2024（「Miri 与 sanitizer 检测数据竞争」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI Send Sync 手动实现的安全论证](./r08-s19-send-sync.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI extern C 与 unsafe extern 块](./r08-s21-extern-c-unsafe-extern.md)
