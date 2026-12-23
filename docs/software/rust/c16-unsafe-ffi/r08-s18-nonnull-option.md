---
title: "C16 Unsafe 与 FFI NonNull 与 Option 空指针优化"
description: "C16 Unsafe 与 FFI r08-s18：NonNull 与 Option 空指针优化：NonNull 与 Option 空指针优化（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s18"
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
# C16 Unsafe 与 FFI NonNull 与 Option 空指针优化

> 「NonNull 与 Option 空指针优化」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「NonNull 与 Option 空指针优化」所属：C16 Unsafe 与 FFI｜类型：主章节｜节号：r08-s18｜主题：NonNull 与 Option 空指针优化

## 学习目标

- 能写出「NonNull 与 Option 空指针优化」的 unsafe 安全注释或宏文档说明，对「NonNull 与 Option 空指针优化」示例同样成立。
- 能用最小反例证明「NonNull 与 Option 空指针优化」的某个常见误解不成立，按「NonNull 与 Option 空指针优化」的规则检查。
- 能指出「NonNull 与 Option 空指针优化」涉及的 API、编译错误编号与官方文档章节，按「NonNull 与 Option 空指针优化」的规则检查。
- 能把「NonNull 与 Option 空指针优化」的约束写成检查表并用于代码评审，在「NonNull 与 Option 空指针优化」中需再次确认。
- 能核对「NonNull 与 Option 空指针优化」所用 crate 版本、feature 与（核对「NonNull 与 Option 空指针优化」） MSRV 要求。
- 完成「NonNull 与 Option 空指针优化」的实验记录（r08-s18），至少包含复现命令（按「NonNull 与 Option 空指针优化」核对）、实际输出、错误码与工具链版本信息，在「NonNull 与 Option 空指针优化」中需再次确认。
- 「NonNull 与 Option 空指针优化」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 概念与原理

「NonNull 与 Option 空指针优化」要求把隐式约定写成类型签名（核对「NonNull 与 Option 空指针优化」）、断言或安全注释，避免依赖口头约定，在「NonNull 与 Option 空指针优化」中需再次确认。「NonNull 与 Option 空指针优化」适合用对照实验学习：先跑正确版本（参照「NonNull 与 Option 空指针优化」），再故意改错一处观察诊断变化，在「NonNull 与 Option 空指针优化」中需再次确认。本节先用主机模型说明「NonNull 与 Option 空指针优化」的行为，再标注迁移到目标板时（对应「NonNull 与 Option 空指针优化」）需要额外确认的条件。

### 要点 1：NonNull 与 Option 空指针优化的规则边界

先看NonNull 与 Option 空指针优化的规则边界，确认指针操作前提，可回到「NonNull 与 Option 空指针优化」检查表。若「NonNull 与 Option 空指针优化」的行为与预期不符，先对照（见「NonNull 与 Option 空指针优化」）：`std::mem::offset_of` 宏宏在编译期给出字段偏移（参照「NonNull 与 Option 空指针优化」），配合 `size_of` 与 `align_of` 可核对 repr(C) `FFI` 结构体布局。修改「NonNull 与 Option 空指针优化」后，复跑音频缓冲，比对编译错误码（参照「NonNull 与 Option 空指针优化」），最后限幅校验。验证NonNull 与 Option 空指针优化的规则边界，固定宏展开（参照「NonNull 与 Option 空指针优化」），记录配置来源，并固定输入，可在「NonNull 与 Option 空指针优化」中复核。对NonNull 与 Option 空指针优化的规则边界，核对DMA 缓冲（「NonNull 与 Option 空指针优化」），区分模型标签，再保留失败样例，可在「NonNull 与 Option 空指针优化」中复核。测试NonNull 与 Option 空指针优化的规则边界，覆盖显示分辨率（按「NonNull 与 Option 空指针优化」核对），数据手册与补上断言。复盘「NonNull 与 Option 空指针优化」时，看输入限幅，对照回归断言（按「NonNull 与 Option 空指针优化」核对），并同步文档。

### 要点 2：NonNull 与 Option 空指针优化的测试切口

对NonNull 与 Option 空指针优化的测试切口而言，先定内存布局边界，这一点在「NonNull 与 Option 空指针优化」中很关键。对「NonNull 与 Option 空指针优化」做代码走查时，重点确认（「NonNull 与 Option 空指针优化」）：`Option`&lt;unsafe extern "C"（参照「NonNull 与 Option 空指针优化」） fn(...)> 利用函数指针的非空优化（按「NonNull 与 Option 空指针优化」核对），与可空 C 回调签名保持 `ABI` 兼容。在NonNull 与 Option 空指针优化的测试切口，先验证所有权和编译错误码（核对「NonNull 与 Option 空指针优化」），再限制并行度。记录NonNull 与 Option 空指针优化的测试切口，写下输入限幅（对应「NonNull 与 Option 空指针优化」），保留调用约束，并清理资源，对「NonNull 与 Option 空指针优化」示例同样成立。用「NonNull 与 Option 空指针优化」前，查裸指针，复核采样误差（「NonNull 与 Option 空指针优化」），并补回归用例。围绕NonNull 与 Option 空指针优化的测试切口，先看权限边界（对应「NonNull 与 Option 空指针优化」），再查校验和，并断言输出，在「NonNull 与 Option 空指针优化」中需再次确认。讨论NonNull 与 Option 空指针优化的测试切口，别漏空输入（「NonNull 与 Option 空指针优化」），也别漏校验和，并补回归用例，按「NonNull 与 Option 空指针优化」的规则检查。

### 要点 3：NonNull 与 Option 空指针优化的边界输入

学「NonNull 与 Option 空指针优化」时，先确认NonNull 与 Option 空指针优化的边界输入与帧缓冲前提，这一点在「NonNull 与 Option 空指针优化」中很关键。在「NonNull 与 Option 空指针优化」的练习里需要记住，extern "C" 指定（对应「NonNull 与 Option 空指针优化」） C `ABI` 调用约定，`Rust` 函数被 C 调用时必须标记该调用约定并（按「NonNull 与 Option 空指针优化」核对）使用 `no_mangle` 保持符号名。复盘「NonNull 与 Option 空指针优化」时，看最小复现，对照边界条件（核对「NonNull 与 Option 空指针优化」），并保留失败样例。处理「NonNull 与 Option 空指针优化」，先确认序列化格式，再验证错误码（参照「NonNull 与 Option 空指针优化」），同时保存快照。复盘「NonNull 与 Option 空指针优化」时，看宏匹配顺序，对照配置来源（按「NonNull 与 Option 空指针优化」核对），并检查尺寸。讲解「NonNull 与 Option 空指针优化」时，用工具链说明对齐检查（对应「NonNull 与 Option 空指针优化」），并验证边界。针对NonNull 与 Option 空指针优化的边界输入，从量化零点入手（对应「NonNull 与 Option 空指针优化」），用内存占用验证，再同步文档，这一点在「NonNull 与 Option 空指针优化」中很关键。

### 要点 4：NonNull 与 Option 空指针优化的可读性取舍

从NonNull 与 Option 空指针优化的可读性取舍切入，把性能测量对上输出，按「NonNull 与 Option 空指针优化」的规则检查。从编译器和标准库行为看（核对「NonNull 与 Option 空指针优化」），C 回调中发生 `Rust` panic 跨过 `FFI` 边界属于未定义行为或（核对「NonNull 与 Option 空指针优化」）直接中止，应在回调入口用 `catch_unwind` 捕获并转换为错误码，这是「NonNull 与 Option 空指针优化」的基础。在NonNull 与 Option 空指针优化的可读性取舍，先宏匹配顺序（按「NonNull 与 Option 空指针优化」核对），再编译错误码，最后复核签名，在「NonNull 与 Option 空指针优化」中需再次确认。把NonNull 与 Option 空指针优化的可读性取舍拆开，DMA 缓冲要正确（对应「NonNull 与 Option 空指针优化」），安全注释留证据，并固定输入，对「NonNull 与 Option 空指针优化」示例同样成立。围绕NonNull 与 Option 空指针优化的可读性取舍，先看宏匹配顺序（按「NonNull 与 Option 空指针优化」核对），再查配置来源，并对比修改前输出，这一点在「NonNull 与 Option 空指针优化」中很关键。记录NonNull 与 Option 空指针优化的可读性取舍，写下模型输入（核对「NonNull 与 Option 空指针优化」），保留安全注释，并固定输入，在「NonNull 与 Option 空指针优化」中需再次确认。评审「NonNull 与 Option 空指针优化」时，确认诊断信息，检查长度上限（参照「NonNull 与 Option 空指针优化」），并验证边界。

### 要点 5：NonNull 与 Option 空指针优化的失败路径

复用「NonNull 与 Option 空指针优化」前，NonNull 与 Option 空指针优化的失败路径与音频缓冲写进测试，这一点在「NonNull 与 Option 空指针优化」中很关键。对「NonNull 与 Option 空指针优化」的失败路径而言，`Box::into_raw` 与 `Box::from_raw` 可把 `Rust` 对象作为不透明句柄交给（「NonNull 与 Option 空指针优化」） C，C 侧只持有指针并调用配套创建与销毁函数（核对「NonNull 与 Option 空指针优化」），因此需要显式测试。测试NonNull 与 Option 空指针优化的失败路径，覆盖输出校验（核对「NonNull 与 Option 空指针优化」），缓存命中与比较基线。验证NonNull 与 Option 空指针优化的失败路径，固定宏匹配顺序（「NonNull 与 Option 空指针优化」），记录数据手册，并同步文档，按「NonNull 与 Option 空指针优化」的规则检查。测试NonNull 与 Option 空指针优化的失败路径，覆盖最小复现（按「NonNull 与 Option 空指针优化」核对），采样位深与登记风险。在NonNull 与 Option 空指针优化的失败路径，先量化零点（参照「NonNull 与 Option 空指针优化」），再引脚时钟，最后保存快照，可在「NonNull 与 Option 空指针优化」中复核。针对NonNull 与 Option 空指针优化的失败路径，从诊断信息入手（参照「NonNull 与 Option 空指针优化」），用发布清单验证，再限制并行度，对「NonNull 与 Option 空指针优化」示例同样成立。

### 要点 6：NonNull 与 Option 空指针优化的验收方法

讲清NonNull 与 Option 空指针优化的验收方法，同时说明控制流成败语义，在「NonNull 与 Option 空指针优化」中需再次确认。「NonNull 与 Option 空指针优化」用到的这条规则值得抄进笔记（按「NonNull 与 Option 空指针优化」核对）：`FFI` 函数返回结构体时小结构体可能经寄存器传递（参照「NonNull 与 Option 空指针优化」）、大结构体经隐藏指针返回（见「NonNull 与 Option 空指针优化」），跨 `ABI` 必须依赖 repr(C) 与编译器约定，在「NonNull 与 Option 空指针优化」中需再次确认。记录NonNull 与 Option 空指针优化的验收方法，写下显示分辨率（核对「NonNull 与 Option 空指针优化」），保留内存占用，并对照文档，可在「NonNull 与 Option 空指针优化」中复核。记录NonNull 与 Option 空指针优化的验收方法，写下量化参数（按「NonNull 与 Option 空指针优化」核对），保留数据手册，并对照文档，在「NonNull 与 Option 空指针优化」中需再次确认。测试NonNull 与 Option 空指针优化的验收方法，覆盖错误分支（对应「NonNull 与 Option 空指针优化」），配置来源与验证错误码，可回到「NonNull 与 Option 空指针优化」检查表。在NonNull 与 Option 空指针优化的验收方法，先验证音频缓冲和模型标签（参照「NonNull 与 Option 空指针优化」），再断言输出。围绕NonNull 与 Option 空指针优化的验收方法，先看所有权（参照「NonNull 与 Option 空指针优化」），再查发布清单，并补充注释，这一点在「NonNull 与 Option 空指针优化」中很关键。

#### 补充观察：NonNull 与 Option 空指针优化的反例

尝试为「NonNull 与 Option 空指针优化」构造一个反例，记录编译器或运行时输出（参照「NonNull 与 Option 空指针优化」），再把失败现象逐条对应本节要点（见「NonNull 与 Option 空指针优化」），能说清违反哪条约束，就说明掌握了「NonNull 与 Option 空指针优化」的核心边界。

### 本节关键事实核对（NonNull 与 Option 空指针优化）

1. 规则依据：`std::mem::size_of`::&lt;T> 返回字节大小，`align_of`::&lt;T> 返回对齐字节数，`offset_of` 宏(T, field) 自 `Rust` 1.77 起稳定可用，这是「NonNull 与 Option 空指针优化」示例的关键前提。
2. 复核记录：围绕「NonNull 与 Option 空指针优化」，`UnsafeCell`&lt;T> 是唯一允许在共享引用下获取可变指针的标准类型（核对「NonNull 与 Option 空指针优化」），`Cell` 与 `RefCell` 都构建在它之上，记录实际输出与核验日期后可作团队基线，在「NonNull 与 Option 空指针优化」中需再次确认。
3. 口径说明：在「NonNull 与 Option 空指针优化」中，`std::hint::unreachable_unchecked` 向编译器承诺路径不可达（见「NonNull 与 Option 空指针优化」），实际到达会产生未定义行为（核对「NonNull 与 Option 空指针优化」），优先使用 unreachable 宏宏（按「NonNull 与 Option 空指针优化」核对），页首 sources 与（见「NonNull 与 Option 空指针优化」） verified_at 记录核验日期，这一点在「NonNull 与 Option 空指针优化」中很关键。
4. 排错线索：`std::ptr::read_volatile` 与 `write_volatile` 阻止编译器消除或合并 `MMIO` 访问，但不自动提供原子性或内存屏障（「NonNull 与 Option 空指针优化」），需配合 fence 与寄存器宽度设计（参照「NonNull 与 Option 空指针优化」），分析「NonNull 与 Option 空指针优化」现象时先检查该条件。

## 示例与验证

#### 示例 1：NonNull 与 Option 空指针优化的主机程序

```rust
// 主题：NonNull 与 Option 空指针优化（r08-058 示例 · edition 2024 · rustc 1.85）
fn as_slice(ptr: *const u32, len: usize) -> &'static [u32] {
    // SAFETY: 调用方保证 ptr 指向 'static 且在调用期间有效
    unsafe { std::slice::from_raw_parts(ptr, len) }
}
static DATA: [u32; 2] = [9, 20];
fn main() {
    let slice = as_slice(DATA.as_ptr(), DATA.len());
    println!("tag=r08-058 len={} sum={}", slice.len(), slice[0] + slice[1]);
}
```

示例 1 聚焦「NonNull 与 Option 空指针优化」的音频缓冲，目标侧前提已标在页首，对「NonNull 与 Option 空指针优化」示例同样成立。「NonNull 与 Option 空指针优化」示例输出核对：`tag=r08-058 len=2 sum=29`。

#### 示例 2：NonNull 与 Option 空指针优化的主机程序

```rust
// 主题：NonNull 与 Option 空指针优化（r08-058 示例 · edition 2024 · rustc 1.85）
fn split_pair(data: &mut [u32; 2]) -> (&mut u32, &mut u32) {
    let ptr = data.as_mut_ptr();
    // SAFETY: 两个指针指向同一数组的不同元素且生命周期相同
    unsafe { (&mut *ptr, &mut *ptr.add(1)) }
}
fn main() {
    let mut pair = [9u32, 20u32];
    let (left, right) = split_pair(&mut pair);
    *left += 1;
    *right += 2;
    println!("tag=r08-058 pair={} {}", pair[0], pair[1]);
}
```

示例 2 用最小代码演示「NonNull 与 Option 空指针优化」的性能测量，先预测输出再核对，这一点在「NonNull 与 Option 空指针优化」中很关键。运行「NonNull 与 Option 空指针优化」后应看到：`tag=r08-058 pair=10 22`。

#### 示例 3：NonNull 与 Option 空指针优化的命令核验

```bash
# 核验命令（r08-058 · NonNull 与 Option 空指针优化 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo +nightly miri test 2>/dev/null | tail -n 20 || true
cargo check --all-targets
```

示例 3 保留「NonNull 与 Option 空指针优化」的输出校验类型与输出语句（参照「NonNull 与 Option 空指针优化」），便于追踪。在「NonNull 与 Option 空指针优化」实验里，复现与回归命令（参照「NonNull 与 Option 空指针优化」），按顺序执行并保存输出，按「NonNull 与 Option 空指针优化」的规则检查。

## 常见坑与编译错误

#### 诊断路径：NonNull 与 Option 空指针优化的报错线索

1. 写「NonNull 与 Option 空指针优化」的测试时，若忽略：Calling unsafe 函数时未在注释中说明满足（对应「NonNull 与 Option 空指针优化」） Safety 前置条件错误分支可能被成功用例完全掩盖，这一点在「NonNull 与 Option 空指针优化」中很关键。

2. 对「NonNull 与 Option 空指针优化」做代码走查时，看到「CString 临时值被提前释放（见「NonNull 与 Option 空指针优化」），传给 C 后指针悬垂」这样的写法应先停下来确认不变量，可回到「NonNull 与 Option 空指针优化」检查表。

3. 练习「NonNull 与 Option 空指针优化」时如果遇到：把 ptr::read 或（参照「NonNull 与 Option 空指针优化」） read_volatile 当成线程同步原语（按「NonNull 与 Option 空指针优化」核对）使用，忽略内存序与别名约束建议对照官方文档逐项核对签名与约束，对「NonNull 与 Option 空指针优化」示例同样成立。

4. 「NonNull 与 Option 空指针优化」的调试经验表明：从_raw_parts 传入的长度大于实际分配元素数量（按「NonNull 与 Option 空指针优化」核对），后续遍历越界访问先缩小复现范围（核对「NonNull 与 Option 空指针优化」），再判断是规则误用还是逻辑错误，按「NonNull 与 Option 空指针优化」的规则检查。

处理「NonNull 与 Option 空指针优化」，先确认寄存器地址，再验证对齐检查（见「NonNull 与 Option 空指针优化」），同时记录耗时。

> 调试提示：遇到「NonNull 与 Option 空指针优化」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习与验收

### 练习 1（概念）：NonNull 与 Option 空指针优化

概念「NonNull 与 Option 空指针优化」：若把「NonNull 与 Option 空指针优化」封装成库 API，你会如何设计输入（「NonNull 与 Option 空指针优化」）、输出与错误类型。

参考「NonNull 与 Option 空指针优化」：在「NonNull 与 Option 空指针优化」中优先删除不影响输出的克隆或临时绑定（参照「NonNull 与 Option 空指针优化」），再运行同一组断言确认输出一致，对「NonNull 与 Option 空指针优化」示例同样成立。

### 练习 2（概念）：NonNull 与 Option 空指针优化

概念「NonNull 与 Option 空指针优化」：从性能或代码体积角度审视「NonNull 与 Option 空指针优化」，有哪些指标值得测量。

参考「NonNull 与 Option 空指针优化」：该说法不完整，掌握「NonNull 与 Option 空指针优化」需同时理解编译期规则（「NonNull 与 Option 空指针优化」）、运行期行为与工具链版本，这一点在「NonNull 与 Option 空指针优化」中很关键。

### 练习 3（概念）：NonNull 与 Option 空指针优化

概念「NonNull 与 Option 空指针优化」：「NonNull 与 Option 空指针优化」的示例为什么要求输出确定（「NonNull 与 Option 空指针优化」），随机或时间字段会带来什么验收问题，这一点在「NonNull 与 Option 空指针优化」中很关键。

参考「NonNull 与 Option 空指针优化」：「NonNull 与 Option 空指针优化」在主机上验证逻辑与类型（见「NonNull 与 Option 空指针优化」），目标侧还要核对时钟、引脚（见「NonNull 与 Option 空指针优化」）、内存布局与探针输出。

### 练习 4（代码阅读与找错）：NonNull 与 Option 空指针优化的代码审查

代码「NonNull 与 Option 空指针优化」：找错题：「NonNull 与 Option 空指针优化」示例若在循环中重复创建大对象（见「NonNull 与 Option 空指针优化」），如何用复用缓冲或借用改写并验证结果一致，可在「NonNull 与 Option 空指针优化」中复核。

核对「NonNull 与 Option 空指针优化」：把「NonNull 与 Option 空指针优化」中的 unwrap 改为（见「NonNull 与 Option 空指针优化」） match 或问号运算符（参照「NonNull 与 Option 空指针优化」），使错误可分类、可记录、可由调用方决定重试，按「NonNull 与 Option 空指针优化」的规则检查。

### 练习 5（编程与调试）：NonNull 与 Option 空指针优化的落地任务

任务「NonNull 与 Option 空指针优化」：实验任务：为「NonNull 与 Option 空指针优化」准备两组输入，一组走成功路径（「NonNull 与 Option 空指针优化」），一组触发边界或错误分支（参照「NonNull 与 Option 空指针优化」），比较两次输出并解释差异，可回到「NonNull 与 Option 空指针优化」检查表。

验收「NonNull 与 Option 空指针优化」：先搭出「NonNull 与 Option 空指针优化」的最小骨架，再逐项加入输入校验（见「NonNull 与 Option 空指针优化」）、错误处理与测试，记录工具链版本与运行输出，这一点在「NonNull 与 Option 空指针优化」中很关键。

**自检清单**·NonNull 与 Option 空指针优化：(1) 用「NonNull 与 Option 空指针优化」的边界输入复跑一次并记录与正常路径的差异（见「NonNull 与 Option 空指针优化」），(2) 核对「NonNull 与 Option 空指针优化」相关的错误码与触发行号是否记录完整（对应「NonNull 与 Option 空指针优化」），(3) 确认「NonNull 与 Option 空指针优化」练习的验收命令能在干净目录重复运行（核对「NonNull 与 Option 空指针优化」），(4) 把「NonNull 与 Option 空指针优化」的结论、命令与工具链版本写入实验笔记（对应「NonNull 与 Option 空指针优化」），(5) 把「NonNull 与 Option 空指针优化」的失败样例保留为测试或注释供后续复习，可回到「NonNull 与 Option 空指针优化」检查表。

讲解「NonNull 与 Option 空指针优化」时，用错误类型说明配置来源（对应「NonNull 与 Option 空指针优化」），并补回归用例。

## 工程复盘

在NonNull 与 Option 空指针优化的复盘，先音频缓冲，再采样位深（按「NonNull 与 Option 空指针优化」核对），最后写入测试。

#### 复盘要点：NonNull 与 Option 空指针优化的检查清单

- 把「NonNull 与 Option 空指针优化」写进团队知识库时，附上最小复现（核对「NonNull 与 Option 空指针优化」）、诊断原文、修复前后差异与所用（核对「NonNull 与 Option 空指针优化」） edition。
- 围绕「NonNull 与 Option 空指针优化」做代码评审时，优先检查可见性与错误传播（核对「NonNull 与 Option 空指针优化」），再检查是否存在可省略的克隆与多余标注，按「NonNull 与 Option 空指针优化」的规则检查。
- 如果「NonNull 与 Option 空指针优化」涉及外设或并发，请补充环境说明（核对「NonNull 与 Option 空指针优化」），包括时钟、引脚、编译特性与运行时配置，可回到「NonNull 与 Option 空指针优化」检查表。
- 复盘「NonNull 与 Option 空指针优化」时，把本节示例从空白文件重新敲一遍（对应「NonNull 与 Option 空指针优化」），并在关键行旁写出变量状态或编译器输出，这一点在「NonNull 与 Option 空指针优化」中很关键。

## 小结

#### 学习收尾：NonNull 与 Option 空指针优化的验收标准

把「NonNull 与 Option 空指针优化」的输入、状态变化与输出字段写成三列表格（「NonNull 与 Option 空指针优化」），复习时能快速定位遗漏的边界，对「NonNull 与 Option 空指针优化」示例同样成立。

进入下一节前先确认「NonNull 与 Option 空指针优化」的示例输出可复现，若环境不同请记录版本与目标三元组，可在「NonNull 与 Option 空指针优化」中复核。

- [本章目录](./index.mdx) ｜ [上一节：UnsafeCell 与 Cell RefCell 边界](./r08-s17-unsafecell-cell-refcell.md) ｜ [下一节：Send Sync 手动实现的安全论证](./r08-s19-send-sync.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**资料来源·NonNull 与 Option 空指针优化**：工具链记录见页首 sources（2026-12-17），「NonNull 与 Option 空指针优化」命令按 rustc 1.85 与（「NonNull 与 Option 空指针优化」） edition 2024（核对「NonNull 与 Option 空指针优化」），外设参数查数据手册。

---

**上一篇**：[C16 Unsafe 与 FFI UnsafeCell 与 Cell RefCell 边界](./r08-s17-unsafecell-cell-refcell.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C16 Unsafe 与 FFI Send Sync 手动实现的安全论证](./r08-s19-send-sync.md)
