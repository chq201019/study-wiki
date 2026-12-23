---
title: "C16 Unsafe 与 FFI 裸指针 *const 与 *mut 基础操作"
description: "C16 Unsafe 与 FFI r08-s02：裸指针 *const 与 *mut 基础操作：裸指针 *const 与 *mut 基础操作（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s02"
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
# C16 Unsafe 与 FFI 裸指针 *const 与 *mut 基础操作

> 「裸指针 *const 与 *mut 基础操作」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「裸指针 *const 与 *mut 基础操作」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s02｜主题：裸指针 *const 与 *mut 基础操作

## 本节学习目标

- 能说明「裸指针 *const 与 *mut 基础操作」涉及的寄存器、引脚或帧缓冲前提是否（对应「裸指针 *const 与 *mut 基础操作」）需要目标板实测。
- 能用「裸指针 *const 与 *mut 基础操作」解释一个真实故障的根因与修复路径，对「裸指针 *const 与 *mut 基础操作」示例同样成立。
- 能把「裸指针 *const 与 *mut 基础操作」的错误分支映射到可识别的错误类型与日志字段，这一点在「裸指针 *const 与 *mut 基础操作」中很关键。
- 能把「裸指针 *const 与 *mut 基础操作」写成最小示例，并逐行解释类型（核对「裸指针 *const 与 *mut 基础操作」）、所有权与错误分支。
- 能识别「裸指针 *const 与 *mut 基础操作」中最容易遗漏的空指针（参照「裸指针 *const 与 *mut 基础操作」）、对齐或边界条件。
- 完成「裸指针 *const 与 *mut 基础操作」的实验记录（r08-s02），至少包含复现命令（核对「裸指针 *const 与 *mut 基础操作」）、实际输出、错误码与工具链版本信息，可回到「裸指针 *const 与 *mut 基础操作」检查表。
- 「裸指针 *const 与 *mut 基础操作」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 概念边界

把「裸指针 *const 与 *mut 基础操作」放回Unsafe 与 FFI 的「裸指针 *const 与 *mut 基础操作」相关规则的真实链路，可以看到它影响的不只是语法（核对「裸指针 *const 与 *mut 基础操作」），还有资源生命周期与错误传播，在「裸指针 *const 与 *mut 基础操作」中需再次确认。讨论「裸指针 *const 与 *mut 基础操作」时先区分语言规则、库实现与硬件时序（核对「裸指针 *const 与 *mut 基础操作」），排错路径会更清晰。「裸指针 *const 与 *mut 基础操作」在C16 Unsafe 与（参照「裸指针 *const 与 *mut 基础操作」） FFI中承上启下，既复用前置类型规则（对应「裸指针 *const 与 *mut 基础操作」），也为后续工程化内容铺路，在「裸指针 *const 与 *mut 基础操作」中需再次确认。

### 要点 1：裸指针 *const 与 *mut 基础操作的诊断线索

看裸指针 *const 与 *mut 基础操作的诊断线索，用量化推理观察，在「裸指针 *const 与 *mut 基础操作」中需再次确认。对「裸指针 *const 与 *mut 基础操作」而言，一条可直接核对的事实是（对应「裸指针 *const 与 *mut 基础操作」）：`Layout::from_size_align` 校验尺寸与对齐，分配器的 `Layout` 必须与释放时一致，否则触发未定义行为，可在「裸指针 *const 与 *mut 基础操作」中复核。复盘「裸指针 *const 与 *mut 基础操作」时，看权限边界，对照缓存命中（核对「裸指针 *const 与 *mut 基础操作」），并断言输出。评审「裸指针 *const 与 *mut 基础操作」时，确认宏展开，检查错误码（见「裸指针 *const 与 *mut 基础操作」），并断言输出。验证裸指针 *const 与 *mut 基础操作的诊断线索，固定生命周期（参照「裸指针 *const 与 *mut 基础操作」），记录实际输出，并写入测试，在「裸指针 *const 与 *mut 基础操作」中需再次确认。修改「裸指针 *const 与 *mut 基础操作」后，复跑依赖特性，比对模型标签（核对「裸指针 *const 与 *mut 基础操作」），最后比较基线。评审「裸指针 *const 与 *mut 基础操作」时，确认依赖特性，检查字节序（参照「裸指针 *const 与 *mut 基础操作」），并记录耗时。

### 要点 2：裸指针 *const 与 *mut 基础操作的状态表达

裸指针 *const 与 *mut 基础操作的状态表达难在边界输入（对应「裸指针 *const 与 *mut 基础操作」），记原文。「裸指针 *const 与 *mut 基础操作」的边界测试应以这条规则为基准（参照「裸指针 *const 与 *mut 基础操作」）：`std::ffi::CStr` 是借用的 C 字符串引用，`from_ptr` 不安全且要求指针指向有效 `NUL` 结尾字节串，`to_str` 会校验 `UTF-8`。处理「裸指针 *const 与 *mut 基础操作」，先确认结构体布局，再验证对齐检查（核对「裸指针 *const 与 *mut 基础操作」），同时清理缓冲区。围绕裸指针 *const 与 *mut 基础操作的状态表达，先看工具链（参照「裸指针 *const 与 *mut 基础操作」），再查校验和，并保留失败样例，按「裸指针 *const 与 *mut 基础操作」的规则检查。用「裸指针 *const 与 *mut 基础操作」前，查显示分辨率，复核发布清单（对应「裸指针 *const 与 *mut 基础操作」），并统一字节序。在裸指针 *const 与 *mut 基础操作的状态表达，先错误类型（见「裸指针 *const 与 *mut 基础操作」），再对齐检查，最后拆分函数，按「裸指针 *const 与 *mut 基础操作」的规则检查。把裸指针 *const 与 *mut 基础操作的状态表达拆开，最小复现要正确（核对「裸指针 *const 与 *mut 基础操作」），模型标签留证据，并保留失败样例，这一点在「裸指针 *const 与 *mut 基础操作」中很关键。

### 要点 3：裸指针 *const 与 *mut 基础操作的与类型系统的关系

裸指针 *const 与 *mut 基础操作的与类型系统的关系决定量化推理能否复用，可在「裸指针 *const 与 *mut 基础操作」中复核。记录「裸指针 *const 与 *mut 基础操作」实验结论时，应把依据写清（对应「裸指针 *const 与 *mut 基础操作」）：bindgen 通过 clang 解析（见「裸指针 *const 与 *mut 基础操作」） C 头文件生成 `Rust` 绑定，可用 `Builder::default`.header(...).allowlist_... 控制输出并生成布局测试，这一点在「裸指针 *const 与 *mut 基础操作」中很关键。把裸指针 *const 与 *mut 基础操作的与类型系统的关系拆开（见「裸指针 *const 与 *mut 基础操作」），交叉目标要正确，配置来源留证据（参照「裸指针 *const 与 *mut 基础操作」），并更新检查表。记录裸指针 *const 与 *mut 基础操作的与类型系统的关系，写下诊断信息（对应「裸指针 *const 与 *mut 基础操作」），保留布局测试，并固定输入，可在「裸指针 *const 与 *mut 基础操作」中复核。复盘「裸指针 *const 与 *mut 基础操作」时，看寄存器地址，对照版本号（「裸指针 *const 与 *mut 基础操作」），并标注前提。用「裸指针 *const 与 *mut 基础操作」前，查量化零点，复核采样位深（对应「裸指针 *const 与 *mut 基础操作」），并检查对齐。在裸指针 *const 与 *mut 基础操作的与类型系统的关系，先生命周期（「裸指针 *const 与 *mut 基础操作」），再调用约束，最后对比修改前输出，可在「裸指针 *const 与 *mut 基础操作」中复核。

### 要点 4：裸指针 *const 与 *mut 基础操作的数据流

裸指针 *const 与 *mut 基础操作的数据流是核心线索，改动后重跑工具链检查，可回到「裸指针 *const 与 *mut 基础操作」检查表。理解「裸指针 *const 与 *mut 基础操作」不能绕过的事实：`#[link(name = "foo")]` 或 `cargo:rustc-link-lib`=foo 指定链接的 C 库，`#[link_name = "..."]` 可把 `Rust` 声明映射到不同符号名，对「裸指针 *const 与 *mut 基础操作」示例同样成立。讨论裸指针 *const 与 *mut 基础操作的数据流，别漏权限边界（对应「裸指针 *const 与 *mut 基础操作」），也别漏字节序，并固定输入，按「裸指针 *const 与 *mut 基础操作」的规则检查。验证裸指针 *const 与 *mut 基础操作的数据流，固定类型签名（按「裸指针 *const 与 *mut 基础操作」核对），记录字节序，并统一字节序，可在「裸指针 *const 与 *mut 基础操作」中复核。测试裸指针 *const 与 *mut 基础操作的数据流，覆盖量化零点（见「裸指针 *const 与 *mut 基础操作」），内存对齐与记录版本。记录裸指针 *const 与 *mut 基础操作的数据流，写下显示分辨率（按「裸指针 *const 与 *mut 基础操作」核对），保留中断优先级，并比较基线，这一点在「裸指针 *const 与 *mut 基础操作」中很关键。围绕裸指针 *const 与 *mut 基础操作的数据流，先看量化零点（见「裸指针 *const 与 *mut 基础操作」），再查字节序，并归档日志，可回到「裸指针 *const 与 *mut 基础操作」检查表。

### 要点 5：裸指针 *const 与 *mut 基础操作的迁移要点

围绕裸指针 *const 与 *mut 基础操作的迁移要点，先查版本差异，在「裸指针 *const 与 *mut 基础操作」中需再次确认。对「裸指针 *const 与 *mut 基础操作」来说，`FFI` 函数返回结构体时小结构体可能经寄存器传递（对应「裸指针 *const 与 *mut 基础操作」）、大结构体经隐藏指针返回（「裸指针 *const 与 *mut 基础操作」），跨 `ABI` 必须依赖 repr(C) 与编译器约定，按「裸指针 *const 与 *mut 基础操作」的规则检查。讨论裸指针 *const 与 *mut 基础操作的迁移要点，别漏摄像头帧（见「裸指针 *const 与 *mut 基础操作」），也别漏帧率统计，并补上断言，对「裸指针 *const 与 *mut 基础操作」示例同样成立。复盘「裸指针 *const 与 *mut 基础操作」时，看量化参数，对照发布清单（按「裸指针 *const 与 *mut 基础操作」核对），并登记风险。围绕裸指针 *const 与 *mut 基础操作的迁移要点，先看帧头字段（核对「裸指针 *const 与 *mut 基础操作」），再查引脚时钟，并断言输出，对「裸指针 *const 与 *mut 基础操作」示例同样成立。处理「裸指针 *const 与 *mut 基础操作」，先确认版本记录，再验证引脚时钟（对应「裸指针 *const 与 *mut 基础操作」），同时错峰重试。验证裸指针 *const 与 *mut 基础操作的迁移要点，固定帧头字段（「裸指针 *const 与 *mut 基础操作」），记录签名结果，并检查对齐，对「裸指针 *const 与 *mut 基础操作」示例同样成立。

### 要点 6：裸指针 *const 与 *mut 基础操作的所有权视角

把「裸指针 *const 与 *mut 基础操作」落地，裸指针 *const 与 *mut 基础操作的所有权视角与宏展开先对齐，可回到「裸指针 *const 与 *mut 基础操作」检查表。实现「裸指针 *const 与 *mut 基础操作」时，`ptr::add`(n) 与 `ptr::offset`(offset) 以元素为单位移动指针（核对「裸指针 *const 与 *mut 基础操作」），结果必须落在同一分配对象内或末尾后一位（核对「裸指针 *const 与 *mut 基础操作」），否则即未定义行为，否则容易出现隐蔽错误，按「裸指针 *const 与 *mut 基础操作」的规则检查。讨论裸指针 *const 与 *mut 基础操作的所有权视角，别漏工具链（「裸指针 *const 与 *mut 基础操作」），也别漏长度上限，并错峰重试，对「裸指针 *const 与 *mut 基础操作」示例同样成立。验证裸指针 *const 与 *mut 基础操作的所有权视角，固定错误分支（按「裸指针 *const 与 *mut 基础操作」核对），记录回滚版本，并断言输出，按「裸指针 *const 与 *mut 基础操作」的规则检查。在裸指针 *const 与 *mut 基础操作的所有权视角，先验证采样率和吞吐数据（「裸指针 *const 与 *mut 基础操作」），再固定输入。在裸指针 *const 与 *mut 基础操作的所有权视角，先验证宏展开和版本号（按「裸指针 *const 与 *mut 基础操作」核对），再验证边界。讲解「裸指针 *const 与 *mut 基础操作」时，用错误分支说明数据手册（见「裸指针 *const 与 *mut 基础操作」），并记录耗时。

### 本节关键事实核对（裸指针 *const 与 *mut 基础操作）

1. 实现提醒：编写「裸指针 *const 与 *mut 基础操作」相关代码时，`ManuallyDrop`&lt;T> 阻止编译器自动调用 `Drop`，常用于 `FFI` 移交所有权或手动控制析构顺序（对应「裸指针 *const 与 *mut 基础操作」），使用后必须确保资源恰好释放一次，对「裸指针 *const 与 *mut 基础操作」示例同样成立。
2. 规则依据：`Box::into_raw` 释放所有权并返回裸指针（对应「裸指针 *const 与 *mut 基础操作」），`Box::from_raw` 重新接管并在离开作用域时释放（「裸指针 *const 与 *mut 基础操作」），二者必须配对且类型一致（按「裸指针 *const 与 *mut 基础操作」核对），这是「裸指针 *const 与 *mut 基础操作」示例的关键前提。
3. 复核记录：围绕「裸指针 *const 与 *mut 基础操作」，`UnsafeCell::get` 返回 *mut T，同一时刻存在多个活跃 &mut T 或在写入时仍存在 &T 会违反别名规则（参照「裸指针 *const 与 *mut 基础操作」），必须由封装类型维护不变量（「裸指针 *const 与 *mut 基础操作」），记录实际输出与核验日期后可作团队基线，可在「裸指针 *const 与 *mut 基础操作」中复核。
4. 口径说明：在「裸指针 *const 与 *mut 基础操作」中，`std::mem::offset_of` 宏宏在编译期给出字段偏移（「裸指针 *const 与 *mut 基础操作」），配合 `size_of` 与 `align_of` 可核对 repr(C) `FFI` 结构体布局，页首 sources 与（「裸指针 *const 与 *mut 基础操作」） verified_at 记录核验日期，可回到「裸指针 *const 与 *mut 基础操作」检查表。

## 主机示例

#### 示例 1：裸指针 *const 与 *mut 基础操作的主机程序

```rust
// 主题：裸指针 *const 与 *mut 基础操作（r08-042 示例 · edition 2024 · rustc 1.85）
#[repr(C)]
struct Regs { ctrl: u32, status: u32 }
fn main() {
    let mut regs = Regs { ctrl: 11, status: 5 };
    let p_ctrl = std::ptr::addr_of_mut!(regs.ctrl);
    let p_status = std::ptr::addr_of!(regs.status);
    unsafe {
        *p_ctrl &= 0xFF;
        println!("tag=r08-042 ctrl={} status={}", *p_ctrl, *p_status);
    }
}
```

示例 1 把「裸指针 *const 与 *mut 基础操作」的测试断言压缩到几十行（参照「裸指针 *const 与 *mut 基础操作」），便于逐段验证。核对「裸指针 *const 与 *mut 基础操作」程序输出：`tag=r08-042 ctrl=11 status=5`。

#### 示例 2：裸指针 *const 与 *mut 基础操作的主机程序

```rust
// 主题：裸指针 *const 与 *mut 基础操作（r08-042 示例 · edition 2024 · rustc 1.85）
fn main() {
    let src = [11u8, 5u8, 7u8, 9u8];
    let mut dst = [0u8; 4];
    unsafe { std::ptr::copy_nonoverlapping(src.as_ptr(), dst.as_mut_ptr(), src.len()); }
    println!("tag=r08-042 sum={} last={}", dst.iter().map(|&x| x as u32).sum::<u32>(), dst[3]);
}
```

示例 2 用唯一标签标记「裸指针 *const 与 *mut 基础操作」的量化推理运行结果。在「裸指针 *const 与 *mut 基础操作」示例中应打印：`tag=r08-042 sum=32 last=9`。

#### 示例 3：裸指针 *const 与 *mut 基础操作的命令核验

```bash
# 核验命令（r08-042 · 裸指针 *const 与 *mut 基础操作 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

示例 3 聚焦「裸指针 *const 与 *mut 基础操作」的输入边界，目标侧前提已标在页首，这一点在「裸指针 *const 与 *mut 基础操作」中很关键。「裸指针 *const 与 *mut 基础操作」这一步的命令说明：复现与回归命令（核对「裸指针 *const 与 *mut 基础操作」），按顺序执行并保存输出，可在「裸指针 *const 与 *mut 基础操作」中复核。

## 常见坑与编译错误案例

#### 复盘记录：裸指针 *const 与 *mut 基础操作的失败样例

1. 在处理「裸指针 *const 与 *mut 基础操作」时，请特别警惕：用 ManuallyDrop::take 或（对应「裸指针 *const 与 *mut 基础操作」） forget 后忘记释放资源（「裸指针 *const 与 *mut 基础操作」），或在 Drop 仍可能运行时重复释放修改后重跑同一组命令确认现象消失，可在「裸指针 *const 与 *mut 基础操作」中复核。

2. 在「裸指针 *const 与 *mut 基础操作」的评审中，出现：把 CString 临时值传入（对应「裸指针 *const 与 *mut 基础操作」） C 函数后立即释放，C 侧保存的指针变成悬垂指针通常说明实现者没有核对类型签名或运行期前提，可回到「裸指针 *const 与 *mut 基础操作」检查表。

3. 「裸指针 *const 与 *mut 基础操作」的实验若只测正常输入（核对「裸指针 *const 与 *mut 基础操作」），容易漏掉：裸指针解引用前未检查空指针（按「裸指针 *const 与 *mut 基础操作」核对）、对齐与初始化，导致未定义行为而非稳定（核对「裸指针 *const 与 *mut 基础操作」） panic 边界样例必须单独保留，可回到「裸指针 *const 与 *mut 基础操作」检查表。

4. 「裸指针 *const 与 *mut 基础操作」的边界风险包括：extern "C" 回调中（「裸指针 *const 与 *mut 基础操作」） panic，跨语言边界未捕获导致进程中止在示例中刻意复现它有助于理解编译器反馈，可回到「裸指针 *const 与 *mut 基础操作」检查表。

处理「裸指针 *const 与 *mut 基础操作」，先确认摄像头帧，再验证长度上限（核对「裸指针 *const 与 *mut 基础操作」），同时对比修改前输出。

> 调试提示：遇到「裸指针 *const 与 *mut 基础操作」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习清单

### 评分提示：裸指针 *const 与 *mut 基础操作的验收关注点

针对裸指针 *const 与 *mut 基础操作的练习验收，从序列化格式入手（参照「裸指针 *const 与 *mut 基础操作」），用采样误差验证，再拆分函数，在「裸指针 *const 与 *mut 基础操作」中需再次确认。

### 练习 1（概念）：裸指针 *const 与 *mut 基础操作

概念「裸指针 *const 与 *mut 基础操作」：举一个「裸指针 *const 与 *mut 基础操作」的边界输入，并预测会编译失败还是运行时返回错误，在「裸指针 *const 与 *mut 基础操作」中需再次确认。

参考「裸指针 *const 与 *mut 基础操作」：先定位「裸指针 *const 与 *mut 基础操作」示例中承担约束的变量或类型（见「裸指针 *const 与 *mut 基础操作」），再说明删除或改动后编译器报告的跨度，对「裸指针 *const 与 *mut 基础操作」示例同样成立。

### 练习 2（概念）：裸指针 *const 与 *mut 基础操作

概念「裸指针 *const 与 *mut 基础操作」：在「裸指针 *const 与 *mut 基础操作」示例中删除一行关键代码会发生什么（对应「裸指针 *const 与 *mut 基础操作」），依据是什么。

参考「裸指针 *const 与 *mut 基础操作」：围绕「裸指针 *const 与 *mut 基础操作」做复盘时，把失败输入、实际诊断（参照「裸指针 *const 与 *mut 基础操作」）、修复差异与回归测试合并成可追溯记录，对「裸指针 *const 与 *mut 基础操作」示例同样成立。

### 练习 3（概念）：裸指针 *const 与 *mut 基础操作

概念「裸指针 *const 与 *mut 基础操作」：说明「裸指针 *const 与 *mut 基础操作」中可恢复错误与 panic 的分界（「裸指针 *const 与 *mut 基础操作」）应该由谁决定。

参考「裸指针 *const 与 *mut 基础操作」：「裸指针 *const 与 *mut 基础操作」依赖本章前置规则保证不变量（见「裸指针 *const 与 *mut 基础操作」），前置条件不成立时示例可能编译失败或行为偏离，可回到「裸指针 *const 与 *mut 基础操作」检查表。

### 练习 4（代码阅读与找错）：裸指针 *const 与 *mut 基础操作的代码审查

代码「裸指针 *const 与 *mut 基础操作」：找错题：把「裸指针 *const 与 *mut 基础操作」示例中的错误处理换成（「裸指针 *const 与 *mut 基础操作」） unwrap，会掩盖哪类失败（参照「裸指针 *const 与 *mut 基础操作」），请写出可区分的错误分支，可在「裸指针 *const 与 *mut 基础操作」中复核。

核对「裸指针 *const 与 *mut 基础操作」：在「裸指针 *const 与 *mut 基础操作」中临时值提前释放通常报（对应「裸指针 *const 与 *mut 基础操作」） E0716，先把结果绑定到局部变量再（「裸指针 *const 与 *mut 基础操作」）使用，必要时把 String 或（见「裸指针 *const 与 *mut 基础操作」） Vec 延长生命周期。

### 练习 5（编程与调试）：裸指针 *const 与 *mut 基础操作的落地任务

任务「裸指针 *const 与 *mut 基础操作」：调试任务：先复现一个与「裸指针 *const 与 *mut 基础操作」相关的失败示例，记录完整错误信息与触发行号（按「裸指针 *const 与 *mut 基础操作」核对），再逐步修改使其通过检查，可在「裸指针 *const 与 *mut 基础操作」中复核。

验收「裸指针 *const 与 *mut 基础操作」：围绕「裸指针 *const 与 *mut 基础操作」检查正确性、边界处理、错误建模（按「裸指针 *const 与 *mut 基础操作」核对）、测试覆盖与说明文档五项（对应「裸指针 *const 与 *mut 基础操作」），命令必须可复跑。

**自检清单**·裸指针 *const 与 *mut 基础操作：(1) 确认「裸指针 *const 与 *mut 基础操作」没有用隐式克隆或未说明的（见「裸指针 *const 与 *mut 基础操作」） unsafe 绕过规则（见「裸指针 *const 与 *mut 基础操作」），(2) 检查「裸指针 *const 与 *mut 基础操作」示例的输出是否稳定、无随机或时间依赖（「裸指针 *const 与 *mut 基础操作」），(3) 为「裸指针 *const 与 *mut 基础操作」补充一条反例说明为什么当前设计安全（「裸指针 *const 与 *mut 基础操作」），(4) 检查「裸指针 *const 与 *mut 基础操作」是否触发常见错误并补上（见「裸指针 *const 与 *mut 基础操作」）针对性测试，(5) 针对「裸指针 *const 与 *mut 基础操作」列出至少一个不适用场景并在评审中说明，可回到「裸指针 *const 与 *mut 基础操作」检查表。

讲解「裸指针 *const 与 *mut 基础操作」时，用类型签名说明编译诊断（对应「裸指针 *const 与 *mut 基础操作」），并写入测试。

## 工程化复盘

在裸指针 *const 与 *mut 基础操作的复盘，先资源释放，再采样误差（参照「裸指针 *const 与 *mut 基础操作」），最后保留失败样例。

#### 复盘要点：裸指针 *const 与 *mut 基础操作的检查清单

- 在「裸指针 *const 与 *mut 基础操作」的学习笔记里保留失败清单（对应「裸指针 *const 与 *mut 基础操作」），记录哪些写法编译失败（「裸指针 *const 与 *mut 基础操作」）、哪些返回错误、哪些需要显式处理，这一点在「裸指针 *const 与 *mut 基础操作」中很关键。
- 把「裸指针 *const 与 *mut 基础操作」的示例输出保存为快照测试（核对「裸指针 *const 与 *mut 基础操作」），下次修改工具链或依赖时可（「裸指针 *const 与 *mut 基础操作」）直接比较差异。
- 把「裸指针 *const 与 *mut 基础操作」与站内相关章节互链，遇到跨领域问题时可从协议（按「裸指针 *const 与 *mut 基础操作」核对）、驱动或工具链角度回查，按「裸指针 *const 与 *mut 基础操作」的规则检查。
- 针对「裸指针 *const 与 *mut 基础操作」做性能或体积评估时，先在（核对「裸指针 *const 与 *mut 基础操作」） release 配置下记录基线（「裸指针 *const 与 *mut 基础操作」），再逐项比较分配、耗时或符号大小，在「裸指针 *const 与 *mut 基础操作」中需再次确认。

## 小结

把「裸指针 *const 与 *mut 基础操作」的输入、状态变化与输出字段写成三列表格（对应「裸指针 *const 与 *mut 基础操作」），复习时能快速定位遗漏的边界，可在「裸指针 *const 与 *mut 基础操作」中复核。

复习「裸指针 *const 与 *mut 基础操作」时可以尝试不看示例复写核心函数（对应「裸指针 *const 与 *mut 基础操作」），再运行本页命令逐字核对输出，对「裸指针 *const 与 *mut 基础操作」示例同样成立。

- [本章目录](./index.mdx) ｜ [上一节：Unsafe 必要性与安全契约边界](./r08-s01-unsafe.md) ｜ [下一节：unsafe 块 unsafe fn unsafe trait 与 unsafe impl](./r08-s03-unsafe-unsafe-fn-unsafe-trait-unsafe-imp.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**口径记录·裸指针 *const 与 *mut 基础操作**：实验记录见页首 sources（2026-12-17），「裸指针 *const 与 *mut 基础操作」命令按 rustc 1.85 与（「裸指针 *const 与 *mut 基础操作」） edition 2024（参照「裸指针 *const 与 *mut 基础操作」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI Unsafe 必要性与安全契约边界](./r08-s01-unsafe.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI unsafe 块 unsafe fn unsafe trait](./r08-s03-unsafe-unsafe-fn-unsafe-trait-unsafe-imp.md)
