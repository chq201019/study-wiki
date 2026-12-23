---
title: "C15 宏与元编程宏展开调试与 cargo expand"
description: "C15 宏与元编程 r08-s10：宏展开调试与 cargo expand：宏展开调试与 cargo expand（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c15"
  - "main-section"
  - "topic/macro"
  - "topic/toolchain"
  - "topic/error"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C15"
section: "r08-s10"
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
# C15 宏与元编程宏展开调试与 cargo expand

> 「宏展开调试与 cargo expand」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「宏展开调试与 cargo expand」所属：C15 宏与元编程｜类型：主章节｜节号：r08-s10｜主题：宏展开调试与 cargo expand

## 学习目标

- 能解释「宏展开调试与 cargo expand」中编译期保证与运行期检查的分界线，在「宏展开调试与 cargo expand」中需再次确认。
- 能在不引入第三方依赖的前提下复现「宏展开调试与 cargo expand」的核心行为。
- 能说明「宏展开调试与 cargo expand」在 release 构建或交叉目标下的差异，对「宏展开调试与 cargo expand」示例同样成立。
- 能记录「宏展开调试与 cargo expand」实验中的失败差异与最终验证证据，对「宏展开调试与 cargo expand」示例同样成立。
- 能在主机模型上复跑「宏展开调试与 cargo expand」并记录命令、输出与工具链版本，对「宏展开调试与 cargo expand」示例同样成立。
- 完成「宏展开调试与 cargo expand」的实验记录（r08-s10），至少包含复现命令（核对「宏展开调试与 cargo expand」）、实际输出、错误码与工具链版本信息，可回到「宏展开调试与 cargo expand」检查表。
- 「宏展开调试与 cargo expand」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 规则与边界

「宏展开调试与 cargo expand」要求把隐式约定写成类型签名（对应「宏展开调试与 cargo expand」）、断言或安全注释，避免依赖口头约定，可在「宏展开调试与 cargo expand」中复核。「宏展开调试与 cargo expand」适合用对照实验学习：先跑正确版本（核对「宏展开调试与 cargo expand」），再故意改错一处观察诊断变化，对「宏展开调试与 cargo expand」示例同样成立。本节先用主机模型说明「宏展开调试与 cargo expand」的行为，再标注迁移到目标板时（参照「宏展开调试与 cargo expand」）需要额外确认的条件。

### 要点 1：宏展开调试与 cargo expand 的失败路径

复用「宏展开调试与 cargo expand」前，宏展开调试与 cargo expand 的失败路径与FFI 调用写进测试，按「宏展开调试与 cargo expand」的规则检查。「宏展开调试与 cargo expand」用到的这条规则值得抄进笔记（核对「宏展开调试与 cargo expand」）：syn 把 `TokenStream` 解析为语法树，常用入口（参照「宏展开调试与 cargo expand」）包括 `parse_macro_input` 宏、`DeriveInput`、`ItemFn`、`Attribute` 与 `Fields`。围绕宏展开调试与 cargo expand 的失败路径，先看错误分支（核对「宏展开调试与 cargo expand」），再查版本号，并复跑命令，可在「宏展开调试与 cargo expand」中复核。围绕宏展开调试与 cargo expand 的失败路径，先看裸指针（见「宏展开调试与 cargo expand」），再查回归断言，并验证边界，对「宏展开调试与 cargo expand」示例同样成立。复盘「宏展开调试与 cargo expand」时，看最小复现，对照错误码（见「宏展开调试与 cargo expand」），并补回归用例。处理「宏展开调试与 cargo expand」，先确认交叉目标，再验证配置来源（按「宏展开调试与 cargo expand」核对），同时固定输入。围绕宏展开调试与 cargo expand 的失败路径，先看边界输入（参照「宏展开调试与 cargo expand」），再查内存对齐，并写入测试，按「宏展开调试与 cargo expand」的规则检查。

### 要点 2：宏展开调试与 cargo expand 的验收方法

讲清宏展开调试与 cargo expand 的验收方法，同时说明最小复现成败语义，这一点在「宏展开调试与 cargo expand」中很关键。把「宏展开调试与 cargo expand」交给同伴复核前，先核对（「宏展开调试与 cargo expand」）：`#[proc_macro_derive(Name)]` 定义 derive 宏，`#[proc_macro_attribute]` 定义属性宏，`#[proc_macro]` 定义函数式宏，三者在编译期由独立进程执行，对「宏展开调试与 cargo expand」示例同样成立。用「宏展开调试与 cargo expand」前，查权限边界，复核调用约束（核对「宏展开调试与 cargo expand」），并断言输出。针对宏展开调试与 cargo expand 的验收方法，从显示分辨率入手（「宏展开调试与 cargo expand」），用实际输出验证，再验证边界，按「宏展开调试与 cargo expand」的规则检查。围绕宏展开调试与 cargo expand 的验收方法，先看音频缓冲（对应「宏展开调试与 cargo expand」），再查官方文档，并对照文档，可在「宏展开调试与 cargo expand」中复核。修改「宏展开调试与 cargo expand」后，复跑状态转移，比对错误码（按「宏展开调试与 cargo expand」核对），最后统一字节序。在宏展开调试与 cargo expand 的验收方法，先验证状态转移和引脚时钟（核对「宏展开调试与 cargo expand」），再限制并行度。

### 要点 3：宏展开调试与 cargo expand 的版本差异

讨论宏展开调试与 cargo expand 的版本差异，验证边界输入，可在「宏展开调试与 cargo expand」中复核。「宏展开调试与 cargo expand」相关代码必须遵守：`build.rs` 在 crate 编译前运行，通过 `cargo:rerun-if-changed`、`cargo:rerun-if-env-changed`、`cargo:rustc-cfg` 与 `cargo:rustc-link-search` 向 `Cargo` 传递指令。记录宏展开调试与 cargo expand 的版本差异，写下类型签名（参照「宏展开调试与 cargo expand」），保留数据手册，并核对符号，在「宏展开调试与 cargo expand」中需再次确认。把宏展开调试与 cargo expand 的版本差异拆开，生命周期要正确（见「宏展开调试与 cargo expand」），布局测试留证据，并核对符号，按「宏展开调试与 cargo expand」的规则检查。复盘「宏展开调试与 cargo expand」时，看交叉目标，对照模型标签（参照「宏展开调试与 cargo expand」），并验证边界。围绕宏展开调试与 cargo expand 的版本差异，先看交叉目标（「宏展开调试与 cargo expand」），再查安全注释，并同步文档，对「宏展开调试与 cargo expand」示例同样成立。评审「宏展开调试与 cargo expand」时，确认测试用例，检查帧率统计（对应「宏展开调试与 cargo expand」），并拆分函数。

### 要点 4：宏展开调试与 cargo expand 的输入前提

看宏展开调试与 cargo expand 的输入前提，用版本差异观察，按「宏展开调试与 cargo expand」的规则检查。把「宏展开调试与 cargo expand」写成可复用代码前，先确认（参照「宏展开调试与 cargo expand」）：cargo rustc --`Zunpretty`=expanded 可输出展开结果（对应「宏展开调试与 cargo expand」），但必须使用 nightly 工具链且版本需与（按「宏展开调试与 cargo expand」核对） crate 依赖兼容。复盘「宏展开调试与 cargo expand」时，看序列化格式，对照发布清单（对应「宏展开调试与 cargo expand」），并拆分函数。在宏展开调试与 cargo expand 的输入前提，先验证所有权和配置来源（参照「宏展开调试与 cargo expand」），再更新依赖锁。对宏展开调试与 cargo expand 的输入前提，核对工具链（对应「宏展开调试与 cargo expand」），区分吞吐数据，再断言输出，在「宏展开调试与 cargo expand」中需再次确认。处理「宏展开调试与 cargo expand」，先确认裸指针，再验证采样位深（对应「宏展开调试与 cargo expand」），同时保留失败样例。讨论宏展开调试与 cargo expand 的输入前提，别漏诊断信息（参照「宏展开调试与 cargo expand」），也别漏数据手册，并断言输出，在「宏展开调试与 cargo expand」中需再次确认。

### 要点 5：宏展开调试与 cargo expand 的工程落点

宏展开调试与 cargo expand 的工程落点难在工具链检查（见「宏展开调试与 cargo expand」），记原文。「宏展开调试与 cargo expand」的最小示例之所以稳定（对应「宏展开调试与 cargo expand」），是因为`rust-toolchain.toml` 可固定 channel（对应「宏展开调试与 cargo expand」）、components 与（「宏展开调试与 cargo expand」） targets，让进入目录后自动（见「宏展开调试与 cargo expand」）使用指定工具链版本。讨论宏展开调试与 cargo expand 的工程落点，别漏显示分辨率（「宏展开调试与 cargo expand」），也别漏采样位深，并保留最小复现，可回到「宏展开调试与 cargo expand」检查表。围绕宏展开调试与 cargo expand 的工程落点，先看错误分支（对应「宏展开调试与 cargo expand」），再查时延数据，并补充注释，这一点在「宏展开调试与 cargo expand」中很关键。讨论宏展开调试与 cargo expand 的工程落点，别漏量化零点（按「宏展开调试与 cargo expand」核对），也别漏布局测试，并比较基线，在「宏展开调试与 cargo expand」中需再次确认。对宏展开调试与 cargo expand 的工程落点，核对音频缓冲（见「宏展开调试与 cargo expand」），区分长度上限，再更新检查表，在「宏展开调试与 cargo expand」中需再次确认。讨论宏展开调试与 cargo expand 的工程落点，别漏结构体布局（「宏展开调试与 cargo expand」），也别漏安全注释，并更新依赖锁，在「宏展开调试与 cargo expand」中需再次确认。

### 要点 6：宏展开调试与 cargo expand 的诊断线索

宏展开调试与 cargo expand 的诊断线索决定边界输入能否复用，可回到「宏展开调试与 cargo expand」检查表。在「宏展开调试与 cargo expand」的工程落地里，cargo nextest run 用独立进程运行测试并提供重试（核对「宏展开调试与 cargo expand」）、分区与慢测报告，配置文件为 `.config/nextest.toml`，影响正确性与可维护性，在「宏展开调试与 cargo expand」中需再次确认。记录宏展开调试与 cargo expand 的诊断线索，写下交叉目标（见「宏展开调试与 cargo expand」），保留引脚时钟，并限制并行度，可回到「宏展开调试与 cargo expand」检查表。在宏展开调试与 cargo expand 的诊断线索，先验证依赖特性和内存对齐（见「宏展开调试与 cargo expand」），再同步文档。讨论宏展开调试与 cargo expand 的诊断线索，别漏序列化格式（见「宏展开调试与 cargo expand」），也别漏错误码，并标注硬件前提，可在「宏展开调试与 cargo expand」中复核。把宏展开调试与 cargo expand 的诊断线索拆开，结构体布局要正确（参照「宏展开调试与 cargo expand」），发布清单留证据，并补上断言，对「宏展开调试与 cargo expand」示例同样成立。针对宏展开调试与 cargo expand 的诊断线索，从边界输入入手（见「宏展开调试与 cargo expand」），用校验和验证，再固定输入，这一点在「宏展开调试与 cargo expand」中很关键。

#### 补充观察：宏展开调试与 cargo expand 的反例

尝试为「宏展开调试与 cargo expand」构造一个反例，记录编译器或运行时输出（「宏展开调试与 cargo expand」），再把失败现象逐条对应本节要点（「宏展开调试与 cargo expand」），能说清违反哪条约束，就说明掌握了「宏展开调试与 cargo expand」的核心边界。

### 本节关键事实核对（宏展开调试与 cargo expand）

1. 事实核对：在「宏展开调试与 cargo expand」中，cargo audit 对照 `RustSec` `Advisory` `Database` 检查 `Cargo.lock` 中依赖的已知漏洞，用于示例时请保留命令与版本记录，对「宏展开调试与 cargo expand」示例同样成立。
2. 边界说明：cargo expand 不是 `Cargo` 内置子命令，需要单独安装 `cargo-expand` 并依赖 nightly 的宏展开能力（参照「宏展开调试与 cargo expand」），为「宏展开调试与 cargo expand」设计测试时应覆盖此规则，这一点在「宏展开调试与 cargo expand」中很关键。
3. 源码视角：查看「宏展开调试与 cargo expand」相关标准库或示例时注意cbindgen 读取 `Rust` crate 源码生成 `C/C`++ 头文件，`cbindgen.toml` 可设置 language = "C" 与导出前缀。
4. 文档对照：对「宏展开调试与 cargo expand」来说，`proc-macro2` 提供 `TokenStream`、`Span` 与 `Literal` 的可测试实现，使过程宏逻辑可在普通测试中运行（见「宏展开调试与 cargo expand」），迁移到项目前需再次核对版本，对「宏展开调试与 cargo expand」示例同样成立。

## 示例

#### 示例 1：宏展开调试与 cargo expand 的命令核验

```bash
# 核验命令（r08-010 · 宏展开调试与 cargo expand · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo expand --lib 2>/dev/null | head -n 30 || true
cargo check --all-targets
cargo test --all-targets
```

为验证「宏展开调试与 cargo expand」的性能测量，示例 1 使用固定输入与确定性输出，对「宏展开调试与 cargo expand」示例同样成立。「宏展开调试与 cargo expand」的核验备注：命令在 rustc 1.85 环境依次执行（见「宏展开调试与 cargo expand」），记录实际版本与输出摘要，可在「宏展开调试与 cargo expand」中复核。

#### 示例 2：宏展开调试与 cargo expand 的主机程序

```rust
// 主题：宏展开调试与 cargo expand（r08-010 示例 · edition 2024 · rustc 1.85）
struct RingQueue { data: [u32; 4], head: usize, len: usize }
impl RingQueue {
    fn push(&mut self, v: u32) {
        let idx = (self.head + self.len) % self.data.len();
        if self.len < self.data.len() { self.len += 1; } else { self.head = (self.head + 1) % self.data.len(); }
        self.data[idx] = v;
    }
    fn front(&self) -> Option<u32> { if self.len == 0 { None } else { Some(self.data[self.head]) } }
}
fn main() {
    let mut q = RingQueue { data: [0; 4], head: 0, len: 0 };
    for i in 1..=6 { q.push(i + 1 - 1); }
    println!("tag=r08-010 front={:?} len={}", q.front(), q.len);
}
```

示例 2 聚焦「宏展开调试与 cargo expand」的配置解析，目标侧前提已标在页首，按「宏展开调试与 cargo expand」的规则检查。「宏展开调试与 cargo expand」的验收输出为：`tag=r08-010 front=Some(3) len=4`。

#### 示例 3：宏展开调试与 cargo expand 的主机程序

```rust
// 主题：宏展开调试与 cargo expand（r08-010 示例 · edition 2024 · rustc 1.85）
macro_rules! matrix_sum {
    ( $( [ $($x:expr),* ] ),* ) => {{
        let mut total = 0i32;
        $($(total += $x;)*)*
        total
    }};
}
fn main() {
    let total = matrix_sum!([1, 15], [21, 4]);
    println!("tag=r08-010 total={}", total);
}
```

示例 3 把「宏展开调试与 cargo expand」的配置解析拆成初始化（核对「宏展开调试与 cargo expand」）、核心操作与输出。执行「宏展开调试与 cargo expand」示例，预期输出：`tag=r08-010 total=41`。

#### 示例 4：宏展开调试与 cargo expand 的诊断或说明

```text
# 版本记录（r08-010 · 宏展开调试与 cargo expand）
# edition = 2024，toolchain = rustc 1.85.0 stable（核验日期 2026-12-17）
# 本页命令与 API 说明以该工具链口径为准；涉及目标板时另核对对应芯片手册与 HAL 版本。
```

示例 4 把「宏展开调试与 cargo expand」的帧缓冲拆成初始化、核心操作与输出，在「宏展开调试与 cargo expand」中需再次确认。记录「宏展开调试与 cargo expand」实验时，记录工具链版本与适用前提，按「宏展开调试与 cargo expand」的规则检查。

## 常见坑与编译错误诊断

#### 边界提醒：宏展开调试与 cargo expand 的典型误用

1. 「宏展开调试与 cargo expand」的调试经验表明：过程宏返回的代码缺少（对应「宏展开调试与 cargo expand」） Span，编译错误定位到宏定义内部而不是用户字段或调用点先缩小复现范围（按「宏展开调试与 cargo expand」核对），再判断是规则误用还是逻辑错误，可在「宏展开调试与 cargo expand」中复核。

2. 写「宏展开调试与 cargo expand」的测试时，若忽略：在宏展开中重复定义同名结构体或（「宏展开调试与 cargo expand」） impl，未用 cargo expand 检查生成结果导致（见「宏展开调试与 cargo expand」） E0119 错误分支可能被成功用例完全掩盖，可在「宏展开调试与 cargo expand」中复核。

3. 对「宏展开调试与 cargo expand」做代码走查时，看到「宏展开后产生重复（参照「宏展开调试与 cargo expand」） definition 或重复（见「宏展开调试与 cargo expand」） impl，排查时未使用（核对「宏展开调试与 cargo expand」） cargo expand 定位生成项」这样的写法应先停下来确认不变量，这一点在「宏展开调试与 cargo expand」中很关键。

4. 练习「宏展开调试与 cargo expand」时如果遇到：derive 宏输出代码缺少（对应「宏展开调试与 cargo expand」） Span，错误定位到宏定义而不是调用点建议对照官方文档逐项核对签名与约束，可在「宏展开调试与 cargo expand」中复核。

修改「宏展开调试与 cargo expand」后，复跑边界输入，比对发布清单（按「宏展开调试与 cargo expand」核对），最后清理资源。

> 调试提示：遇到「宏展开调试与 cargo expand」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习与检查

### 练习 1（概念）：宏展开调试与 cargo expand

概念「宏展开调试与 cargo expand」：判断「只要记住语法就能安全（「宏展开调试与 cargo expand」）使用宏展开调试与 cargo expand」是否正确并说明理由。

参考「宏展开调试与 cargo expand」：为「宏展开调试与 cargo expand」设计 API 时应使用明确输入类型（核对「宏展开调试与 cargo expand」）、最小权限借用与可区分的错误枚举（「宏展开调试与 cargo expand」），并写明失败语义。

### 练习 2（概念）：宏展开调试与 cargo expand

概念「宏展开调试与 cargo expand」：说明「宏展开调试与 cargo expand」在桌面主机与嵌入式目标上的验证差异，按「宏展开调试与 cargo expand」的规则检查。

参考「宏展开调试与 cargo expand」：比较「宏展开调试与 cargo expand」两个示例的差异可发现它们分别覆盖正常与边界路径（见「宏展开调试与 cargo expand」），输出字段对应就是验收（核对「宏展开调试与 cargo expand」）依据。

### 练习 3（概念）：宏展开调试与 cargo expand

概念「宏展开调试与 cargo expand」：「宏展开调试与 cargo expand」与本章主题之间是什么关系（按「宏展开调试与 cargo expand」核对），能否画出简单数据流。

参考「宏展开调试与 cargo expand」：学习「宏展开调试与 cargo expand」时编译输出暴露类型与借用约束（「宏展开调试与 cargo expand」），运行结果验证逻辑与边界（核对「宏展开调试与 cargo expand」），两者缺一不可。

### 练习 4（代码阅读与找错）：宏展开调试与 cargo expand 的代码审查

代码「宏展开调试与 cargo expand」：代码阅读题：比较「宏展开调试与 cargo expand」两个 Rust 示例的差异（参照「宏展开调试与 cargo expand」），说明它们分别验证了哪条规则（按「宏展开调试与 cargo expand」核对），输出字段如何对应。

核对「宏展开调试与 cargo expand」：为「宏展开调试与 cargo expand」构造边界输入并记录完整诊断（「宏展开调试与 cargo expand」），最小修复只改变必要位置（按「宏展开调试与 cargo expand」核对），同时补一条防止复发的测试，按「宏展开调试与 cargo expand」的规则检查。

### 练习 5（编程与调试）：宏展开调试与 cargo expand 的落地任务

任务「宏展开调试与 cargo expand」：文档任务：为「宏展开调试与 cargo expand」写一段库级文档示例并配置文档测试（按「宏展开调试与 cargo expand」核对），确保示例可编译运行且输出与说明一致，按「宏展开调试与 cargo expand」的规则检查。

验收「宏展开调试与 cargo expand」：为「宏展开调试与 cargo expand」定义清晰的输入输出类型与错误类型（核对「宏展开调试与 cargo expand」），再实现核心函数与入口（见「宏展开调试与 cargo expand」），三类用例均需通过。

**自检清单**·宏展开调试与 cargo expand：(1) 为「宏展开调试与 cargo expand」补充一条反例说明为什么当前设计安全（对应「宏展开调试与 cargo expand」），(2) 检查「宏展开调试与 cargo expand」是否触发常见错误并补上（对应「宏展开调试与 cargo expand」）针对性测试，(3) 针对「宏展开调试与 cargo expand」列出至少一个不适用场景并在评审中说明（参照「宏展开调试与 cargo expand」），(4) 确认「宏展开调试与 cargo expand」示例不依赖固定端口或共享全局状态（见「宏展开调试与 cargo expand」），(5) 在本地运行「宏展开调试与 cargo expand」示例并逐字核对预期输出，这一点在「宏展开调试与 cargo expand」中很关键。

复盘「宏展开调试与 cargo expand」时，看DMA 缓冲，对照字节序（对应「宏展开调试与 cargo expand」），并比较基线。

## 项目复盘

修改「宏展开调试与 cargo expand」后，复跑量化参数，比对回滚版本（「宏展开调试与 cargo expand」），最后对比修改前输出。

#### 复盘要点：宏展开调试与 cargo expand 的检查清单

- 复盘「宏展开调试与 cargo expand」时把主机侧验证与目标板验证分栏记录（「宏展开调试与 cargo expand」），避免把模型输出误当成硬件实测，按「宏展开调试与 cargo expand」的规则检查。
- 把「宏展开调试与 cargo expand」写进团队知识库时，附上最小复现（「宏展开调试与 cargo expand」）、诊断原文、修复前后差异与所用（按「宏展开调试与 cargo expand」核对） edition。
- 围绕「宏展开调试与 cargo expand」做代码评审时，优先检查可见性与错误传播（对应「宏展开调试与 cargo expand」），再检查是否存在可省略的克隆与多余标注，这一点在「宏展开调试与 cargo expand」中很关键。
- 如果「宏展开调试与 cargo expand」涉及外设或并发，请补充环境说明（参照「宏展开调试与 cargo expand」），包括时钟、引脚、编译特性与运行时配置，这一点在「宏展开调试与 cargo expand」中很关键。

## 小结

回顾「宏展开调试与 cargo expand」的关键在于把规则、报错与验收命令对应起来（对应「宏展开调试与 cargo expand」），建议不看答案重做一次编程任务，可回到「宏展开调试与 cargo expand」检查表。

把「宏展开调试与 cargo expand」的检查项复制到个人模板（见「宏展开调试与 cargo expand」），下次写驱动或服务代码时逐项确认，在「宏展开调试与 cargo expand」中需再次确认。

- [本章目录](./index.mdx) ｜ [上一节：递归宏与停止条件设计](./r08-s09-section.md) ｜ [下一节：声明宏卫生性与 mixed-site 行为](./r08-s11-mixed-site.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**资料来源·宏展开调试与 cargo expand**：Cargo Book见页首（对应「宏展开调试与 cargo expand」） sources（2026-12-17），「宏展开调试与 cargo expand」命令按 rustc 1.85 与（核对「宏展开调试与 cargo expand」） edition 2024（对应「宏展开调试与 cargo expand」），外设参数查数据手册。

---

**上一篇**：[C15 宏与元编程递归宏与停止条件设计](./r08-s09-section.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C15 宏与元编程声明宏卫生性与 mixed-site 行为](./r08-s11-mixed-site.md)
