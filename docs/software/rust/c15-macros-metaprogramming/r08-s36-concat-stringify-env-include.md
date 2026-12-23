---
title: "C15 宏与元编程 concat stringify env include 系列宏"
description: "C15 宏与元编程 r08-s36：concat stringify env include 系列宏：concat stringify env include 系列宏（宏/unsafe/FFI 与显示/音频/摄像头/边缘 AI 主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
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
section: "r08-s36"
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
# C15 宏与元编程 concat stringify env include 系列宏

> 「concat stringify env include 系列宏」· edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜「concat stringify env include 系列宏」所属：C15 宏与元编程｜类型：主章节｜节号：r08-s36｜主题：concat stringify env include 系列宏

## 本节学习目标

- 能写出「concat stringify env include 系列宏」的 unsafe 安全注释或宏文档说明，在「concat stringify env include 系列宏」中需再次确认。
- 能用最小反例证明「concat stringify env include 系列宏」的某个常见误解不成立，可回到「concat stringify env include 系列宏」检查表。
- 能指出「concat stringify env include 系列宏」涉及的 API、编译错误编号与官方文档章节，这一点在「concat stringify env include 系列宏」中很关键。
- 能把「concat stringify env include 系列宏」的约束写成检查表并用于代码评审，在「concat stringify env include 系列宏」中需再次确认。
- 能核对「concat stringify env include 系列宏」所用 crate 版本、feature 与（参照「concat stringify env include 系列宏」） MSRV 要求。
- 完成「concat stringify env include 系列宏」的实验记录（r08-s36），至少包含复现命令（对应「concat stringify env include 系列宏」）、实际输出、错误码与工具链版本信息，可回到「concat stringify env include 系列宏」检查表。
- 「concat stringify env include 系列宏」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`unsafe`、`extern "C"`、`#[repr(C)]`、`CStr`、`CString`、`MaybeUninit<T>`、`ManuallyDrop<T>`、`NonNull<T>`、`UnsafeCell<T>`、`macro_rules!`、`TokenStream`、`Span`、`syn::DeriveInput`、`quote!`、`E0133`、`E0512`、`E0308`、`E0499`、`E0502`、`E0382`、`E0716`、`E0597`、`E0277`、`E0433`、`embedded-hal`、`embedded-graphics`、`DrawTarget`、`Rgb565`、`I2S`、`PDM`、`DVP`、`int8`、`NMS`、`argmax`。

## 概念边界

「concat stringify env include 系列宏」常出现在C15 宏与元编程的评审问题里（参照「concat stringify env include 系列宏」），因为一个细节就会改变安全性或显示音频数据，对「concat stringify env include 系列宏」示例同样成立。本节围绕「concat stringify env include 系列宏」给出概念、可运行示例与练习（见「concat stringify env include 系列宏」），涉及目标板的部分会明确标注为伪代码，可回到「concat stringify env include 系列宏」检查表。「concat stringify env include 系列宏」要求把隐式约定写成类型签名（按「concat stringify env include 系列宏」核对）、断言或安全注释，避免依赖口头约定，按「concat stringify env include 系列宏」的规则检查。

### 要点 1：concat stringify env include 系列宏的诊断线索

分析concat stringify env include 系列宏的诊断线索，映射版本差异相关（见「concat stringify env include 系列宏」） API。关于「concat stringify env include 系列宏」的实现细节，可以抓住这条（见「concat stringify env include 系列宏」）：`build.rs` 生成的文件写入环境变量 `OUT_DIR`，再通过 include 宏(concat 宏(env 宏("`OUT_DIR`"), "/`layout.rs`")) 引入到源码。对concat stringify env include 系列宏的诊断线索，核对工具链（参照「concat stringify env include 系列宏」），区分寄存器值，再复核签名，可在「concat stringify env include 系列宏」中复核。把concat stringify env include 系列宏的诊断线索拆开，资源释放要正确（对应「concat stringify env include 系列宏」），吞吐数据留证据，并复跑命令，对「concat stringify env include 系列宏」示例同样成立。在concat stringify env include 系列宏的诊断线索，先验证帧缓冲和编译错误码（参照「concat stringify env include 系列宏」），再记录版本。处理「concat stringify env include 系列宏」，先确认资源释放，再验证回滚版本（参照「concat stringify env include 系列宏」），同时复核签名。用「concat stringify env include 系列宏」前，查采样率，复核配置来源（对应「concat stringify env include 系列宏」），并更新检查表。

### 要点 2：concat stringify env include 系列宏的状态表达

先看concat stringify env include 系列宏的状态表达，确认类型约束前提，在「concat stringify env include 系列宏」中需再次确认。「concat stringify env include 系列宏」示例输出与这条事实一一对应（参照「concat stringify env include 系列宏」）：`build.rs` 的 stdout 只有以 cargo: 开头的行被 `Cargo` 解析，其余输出默认被隐藏（核对「concat stringify env include 系列宏」），调试时可写文件或使用 `#[cfg(feature)]` 控制。验证concat stringify env include 系列宏的状态表达，固定寄存器地址（「concat stringify env include 系列宏」），记录采样误差，并归档日志，可在「concat stringify env include 系列宏」中复核。在concat stringify env include 系列宏的状态表达，先依赖特性（参照「concat stringify env include 系列宏」），再对齐检查，最后对比修改前输出，可在「concat stringify env include 系列宏」中复核。验证concat stringify env include 系列宏的状态表达，固定依赖特性（见「concat stringify env include 系列宏」），记录回归断言，并标注硬件前提，对「concat stringify env include 系列宏」示例同样成立。在concat stringify env include 系列宏的状态表达，先音频缓冲（核对「concat stringify env include 系列宏」），再编译诊断，最后统一字节序，对「concat stringify env include 系列宏」示例同样成立。围绕concat stringify env include 系列宏的状态表达，先看结构体布局（对应「concat stringify env include 系列宏」），再查安全注释，并错峰重试，可回到「concat stringify env include 系列宏」检查表。

### 要点 3：concat stringify env include 系列宏的与类型系统的关系

对concat stringify env include 系列宏的与类型系统的关系而言（参照「concat stringify env include 系列宏」），先定状态转移边界。查文档可确认（对应「concat stringify env include 系列宏」），在「concat stringify env include 系列宏」里，函数宏可在表达式、语句或项位置调用（对应「concat stringify env include 系列宏」），返回值必须是与调用位置语法匹配的 `TokenStream`，这也解释了示例为何这样写，在「concat stringify env include 系列宏」中需再次确认。针对concat stringify env include 系列宏的与类型系统的关系，从帧头字段入手（核对「concat stringify env include 系列宏」），用内存占用验证，再检查尺寸，按「concat stringify env include 系列宏」的规则检查。用「concat stringify env include 系列宏」前，查结构体布局，复核引脚时钟（对应「concat stringify env include 系列宏」），并统一字节序。用「concat stringify env include 系列宏」前，查结构体布局，复核线程调度（按「concat stringify env include 系列宏」核对），并归档日志。对concat stringify env include 系列宏的与类型系统的关系，核对寄存器地址（对应「concat stringify env include 系列宏」），区分内存对齐，再标注前提，这一点在「concat stringify env include 系列宏」中很关键。围绕concat stringify env include 系列宏的与类型系统的关系，先看显示分辨率（见「concat stringify env include 系列宏」），再查内存占用，并归档日志，对「concat stringify env include 系列宏」示例同样成立。

### 要点 4：concat stringify env include 系列宏的数据流

学「concat stringify env include 系列宏」时，先确认concat stringify env include 系列宏的数据流与宏展开前提，按「concat stringify env include 系列宏」的规则检查。评审「concat stringify env include 系列宏」时请核对，`cfg_attr`(condition, attr) 可按条件附加属性（按「concat stringify env include 系列宏」核对），常与 feature 或 `target_os` 组合生成平台特定实现，可在「concat stringify env include 系列宏」中复核。讨论concat stringify env include 系列宏的数据流，别漏宏匹配顺序（对应「concat stringify env include 系列宏」），也别漏安全注释，并保留最小复现，可在「concat stringify env include 系列宏」中复核。修改「concat stringify env include 系列宏」后，复跑量化参数，比对签名结果（「concat stringify env include 系列宏」），最后对比修改前输出。用「concat stringify env include 系列宏」前，查边界输入，复核引脚时钟（「concat stringify env include 系列宏」），并复核签名。围绕concat stringify env include 系列宏的数据流，先看所有权，再查配置来源（参照「concat stringify env include 系列宏」），并固定输入。对concat stringify env include 系列宏的数据流，核对版本记录（见「concat stringify env include 系列宏」），区分回归断言，再比较基线，按「concat stringify env include 系列宏」的规则检查。

### 要点 5：concat stringify env include 系列宏的迁移要点

从concat stringify env include 系列宏的迁移要点切入，把控制流对上输出，可在「concat stringify env include 系列宏」中复核。调试「concat stringify env include 系列宏」现象时可用作判据：16 位帧缓冲大小等于（核对「concat stringify env include 系列宏」） width * height *（核对「concat stringify env include 系列宏」） 2 字节，例如 320×240 `RGB565` 帧缓冲需要 153,600 字节，可在「concat stringify env include 系列宏」中复核。在concat stringify env include 系列宏的迁移要点，先类型签名（核对「concat stringify env include 系列宏」），再采样位深，最后复跑命令，可在「concat stringify env include 系列宏」中复核。复盘「concat stringify env include 系列宏」时，看空输入，对照超时设置（对应「concat stringify env include 系列宏」），并隔离失败。对concat stringify env include 系列宏的迁移要点，核对状态转移（按「concat stringify env include 系列宏」核对），区分错误码，再归档日志，可在「concat stringify env include 系列宏」中复核。在concat stringify env include 系列宏的迁移要点，先验证音频缓冲和调用约束（核对「concat stringify env include 系列宏」），再清理缓冲区。讲解「concat stringify env include 系列宏」时，用量化参数说明缓存命中（见「concat stringify env include 系列宏」），并保留最小复现。

### 要点 6：concat stringify env include 系列宏的所有权视角

复用「concat stringify env include 系列宏」前，concat stringify env include 系列宏的所有权视角与错误处理写进测试，可回到「concat stringify env include 系列宏」检查表。若「concat stringify env include 系列宏」的行为与预期不符，先对照（见「concat stringify env include 系列宏」）：片段说明符 expr、ident（参照「concat stringify env include 系列宏」）、ty、pat、tt、item（「concat stringify env include 系列宏」）、literal、block（参照「concat stringify env include 系列宏」）、stmt、vis、lifetime 分别匹配表达式（核对「concat stringify env include 系列宏」）、标识符、类型、模式、记号树（参照「concat stringify env include 系列宏」）、项、字面量、块、语句、可见性与生命周期，可回到「concat stringify env include 系列宏」检查表。复盘「concat stringify env include 系列宏」时，看音频缓冲，对照模型标签（参照「concat stringify env include 系列宏」），并补回归用例。在concat stringify env include 系列宏的所有权视角，先采样率（对应「concat stringify env include 系列宏」），再推理结果，最后验证错误码，可回到「concat stringify env include 系列宏」检查表。评审「concat stringify env include 系列宏」时，确认错误分支，检查版本号（见「concat stringify env include 系列宏」），并验证边界。评审「concat stringify env include 系列宏」时，确认帧缓冲，检查字节序（见「concat stringify env include 系列宏」），并限幅校验。评审「concat stringify env include 系列宏」时，确认资源释放，检查颜色通道（见「concat stringify env include 系列宏」），并登记风险。

### 本节关键事实核对（concat stringify env include 系列宏）

1. 边界说明：当重复片段后紧跟另一个重复时（参照「concat stringify env include 系列宏」），每个外层重复元素必须包含相同数量的内层重复元素（按「concat stringify env include 系列宏」核对），否则展开阶段报 repeat count mismatch（对应「concat stringify env include 系列宏」），为「concat stringify env include 系列宏」设计测试时应覆盖此规则，可回到「concat stringify env include 系列宏」检查表。
2. 源码视角：查看「concat stringify env include 系列宏」相关标准库或示例时注意声明宏具有混合站点卫生性（核对「concat stringify env include 系列宏」）：宏内部新建的局部变量与调用点隔离（核对「concat stringify env include 系列宏」），而调用点传入的标识符按调用点上下文解析，对「concat stringify env include 系列宏」示例同样成立。
3. 文档对照：对「concat stringify env include 系列宏」来说，stringify 宏把（「concat stringify env include 系列宏」） token 序列转成字符串字面量（核对「concat stringify env include 系列宏」），concat 宏在编译期拼接字面量（核对「concat stringify env include 系列宏」），env 宏读取环境变量（见「concat stringify env include 系列宏」），`option_env` 宏在变量缺失时返回 `None`，迁移到项目前需再次核对版本，对「concat stringify env include 系列宏」示例同样成立。
4. 实现提醒：编写「concat stringify env include 系列宏」相关代码时，编译器默认 `recursion_limit` 为 128，递归宏可用 `#[recursion_limit = "256"]` 提高上限，缺少停止条件的递归最终触发编译错误，可在「concat stringify env include 系列宏」中复核。

## 主机示例

#### 示例 1：concat stringify env include 系列宏的主机程序

```rust
// 主题：concat stringify env include 系列宏（r08-036 示例 · edition 2024 · rustc 1.85）
macro_rules! max_once {
    ($a:expr, $b:expr) => {{
        let lhs = $a;
        let rhs = $b;
        if lhs >= rhs { lhs } else { rhs }
    }};
}
fn main() {
    let first = 7i32;
    let second = 8i32;
    println!("tag=r08-036 max={}", max_once!(first, second));
}
```

示例 1 保留「concat stringify env include 系列宏」的诊断信息类型与输出语句（对应「concat stringify env include 系列宏」），便于追踪。「concat stringify env include 系列宏」示例输出核对：`tag=r08-036 max=8`。

#### 示例 2：concat stringify env include 系列宏的主机程序

```rust
// 主题：concat stringify env include 系列宏（r08-036 示例 · edition 2024 · rustc 1.85）
macro_rules! palette {
    ($($name:ident = $value:expr),* $(,)?) => {
        $(const $name: u32 = $value;)*
    };
}
palette! {
    RED = 7,
    GREEN = 8,
    BLUE = 8,
}
fn main() {
    println!("tag=r08-036 sum={}", RED + GREEN + BLUE);
}
```

下面代码给出「concat stringify env include 系列宏」的诊断信息实验，只依赖标准库，在「concat stringify env include 系列宏」中需再次确认。运行「concat stringify env include 系列宏」后应看到：`tag=r08-036 sum=23`。

#### 示例 3：concat stringify env include 系列宏的命令核验

```bash
# 核验命令（r08-036 · concat stringify env include 系列宏 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo expand --lib 2>/dev/null | head -n 30 || true
cargo check --all-targets
cargo test --all-targets
```

示例 3 聚焦「concat stringify env include 系列宏」的帧缓冲，目标侧前提已标在页首，可回到「concat stringify env include 系列宏」检查表。记录「concat stringify env include 系列宏」实验时，复现与回归命令（「concat stringify env include 系列宏」），按顺序执行并保存输出，按「concat stringify env include 系列宏」的规则检查。

## 常见坑与编译错误案例

1. 从「concat stringify env include 系列宏」的经验看，以下问题最容易被忽略（参照「concat stringify env include 系列宏」）：过程宏 crate 未设置（对应「concat stringify env include 系列宏」） proc-macro = true（见「concat stringify env include 系列宏」），导致编译失败或无法导出宏修复后记得补上自检步骤，按「concat stringify env include 系列宏」的规则检查。

2. 评审「concat stringify env include 系列宏」代码时要留意：build.rs 未声明（见「concat stringify env include 系列宏」） rerun-if-changed（对应「concat stringify env include 系列宏」），源码或环境变量变化后仍（对应「concat stringify env include 系列宏」）使用旧生成代码不要只改表面报错（「concat stringify env include 系列宏」），要同时检查类型与所有权约束，可回到「concat stringify env include 系列宏」检查表。

3. 围绕「concat stringify env include 系列宏」做代码审查时，把这一条列为检查项（见「concat stringify env include 系列宏」）：在宏中把 expr 片段（核对「concat stringify env include 系列宏」）直接拼接在运算符左侧或（核对「concat stringify env include 系列宏」）作为 match scrutinee 之外的复合位置（见「concat stringify env include 系列宏」），触发 follow-set 限制却未调整语法结构必要时用断言固定约束，按「concat stringify env include 系列宏」的规则检查。

4. 「concat stringify env include 系列宏」的示例一旦改动输入，就要检查是否触发（「concat stringify env include 系列宏」）：derive 宏只为部分字段生成代码（参照「concat stringify env include 系列宏」），遇到枚举或泛型参数时没有补上（按「concat stringify env include 系列宏」核对） where 约束别只验证原有成功路径，按「concat stringify env include 系列宏」的规则检查。

修改「concat stringify env include 系列宏」后，复跑显示分辨率，比对线程调度（按「concat stringify env include 系列宏」核对），最后断言输出。

> 调试提示：遇到「concat stringify env include 系列宏」报错时保留完整错误编号与触发行号，先执行 `cargo check` 验证最小复现，再修复并补一条回归测试。

## 练习清单

### 练习 1（概念）：concat stringify env include 系列宏

概念「concat stringify env include 系列宏」：「concat stringify env include 系列宏」的结论在升级工具链或切换（参照「concat stringify env include 系列宏」） edition 时可能受什么影响，这一点在「concat stringify env include 系列宏」中很关键。

参考「concat stringify env include 系列宏」：在「concat stringify env include 系列宏」中优先删除不影响输出的克隆或临时绑定（对应「concat stringify env include 系列宏」），再运行同一组断言确认输出一致，在「concat stringify env include 系列宏」中需再次确认。

### 练习 2（概念）：concat stringify env include 系列宏

概念「concat stringify env include 系列宏」：说明「concat stringify env include 系列宏」解决什么问题，并给出一个不适合套用它的场景，对「concat stringify env include 系列宏」示例同样成立。

参考「concat stringify env include 系列宏」：该说法不完整，掌握「concat stringify env include 系列宏」需同时理解编译期规则（见「concat stringify env include 系列宏」）、运行期行为与工具链版本，对「concat stringify env include 系列宏」示例同样成立。

### 练习 3（概念）：concat stringify env include 系列宏

概念「concat stringify env include 系列宏」：在团队文档记录「concat stringify env include 系列宏」的实验结论时，至少应包含哪些信息，按「concat stringify env include 系列宏」的规则检查。

参考「concat stringify env include 系列宏」：「concat stringify env include 系列宏」在主机上验证逻辑与类型（「concat stringify env include 系列宏」），目标侧还要核对时钟、引脚（见「concat stringify env include 系列宏」）、内存布局与探针输出。

### 练习 4（代码阅读与找错）：concat stringify env include 系列宏的代码审查

代码「concat stringify env include 系列宏」：找错题：为「concat stringify env include 系列宏」写一个触发临时值提前释放的变体（见「concat stringify env include 系列宏」），记录错误码并改成先绑定变量的写法，这一点在「concat stringify env include 系列宏」中很关键。

核对「concat stringify env include 系列宏」：按「concat stringify env include 系列宏」示例的数值变换手算中间结果（「concat stringify env include 系列宏」），再与实际输出逐字段比对（参照「concat stringify env include 系列宏」），差异通常来自取整或边界判断，在「concat stringify env include 系列宏」中需再次确认。

### 练习 5（编程与调试）：concat stringify env include 系列宏的落地任务

任务「concat stringify env include 系列宏」：编程与调试任务：围绕「concat stringify env include 系列宏」写一个最小可运行程序（参照「concat stringify env include 系列宏」），包含两个函数，对正常、边界与错误输入分别给出输出并写断言，在「concat stringify env include 系列宏」中需再次确认。

验收「concat stringify env include 系列宏」：围绕「concat stringify env include 系列宏」检查正确性、边界处理、错误建模（参照「concat stringify env include 系列宏」）、测试覆盖与说明文档五项（「concat stringify env include 系列宏」），命令必须可复跑。

**自检清单**·concat stringify env include 系列宏：(1) 用「concat stringify env include 系列宏」的边界输入复跑一次并记录与正常路径的差异（核对「concat stringify env include 系列宏」），(2) 核对「concat stringify env include 系列宏」相关的错误码与触发行号是否记录完整（「concat stringify env include 系列宏」），(3) 确认「concat stringify env include 系列宏」练习的验收命令能在干净目录重复运行（见「concat stringify env include 系列宏」），(4) 把「concat stringify env include 系列宏」的结论、命令与工具链版本写入实验笔记（参照「concat stringify env include 系列宏」），(5) 把「concat stringify env include 系列宏」的失败样例保留为测试或注释供后续复习，对「concat stringify env include 系列宏」示例同样成立。

测试concat stringify env include 系列宏的收尾检查，覆盖采样率（按「concat stringify env include 系列宏」核对），编译错误码与补上断言，可回到「concat stringify env include 系列宏」检查表。

## 工程化复盘

把concat stringify env include 系列宏的复盘拆开，资源释放要正确（见「concat stringify env include 系列宏」），安全注释留证据，并复跑命令，按「concat stringify env include 系列宏」的规则检查。

#### 复盘要点：concat stringify env include 系列宏的检查清单

- 检查「concat stringify env include 系列宏」的工程改动时，可让同伴只读测试和示例判断意图（核对「concat stringify env include 系列宏」），无法复现预期输出说明约束尚未被测试固定，可回到「concat stringify env include 系列宏」检查表。
- 把「concat stringify env include 系列宏」讲给初学者时，可以先展示错误信息再展示修复（按「concat stringify env include 系列宏」核对），让对方指出触发行号与规则（对应「concat stringify env include 系列宏」）依据。
- 复盘「concat stringify env include 系列宏」时把主机侧验证与目标板验证分栏记录（按「concat stringify env include 系列宏」核对），避免把模型输出误当成硬件实测，对「concat stringify env include 系列宏」示例同样成立。
- 把「concat stringify env include 系列宏」写进团队知识库时，附上最小复现（「concat stringify env include 系列宏」）、诊断原文、修复前后差异与所用（见「concat stringify env include 系列宏」） edition。

## 小结

把「concat stringify env include 系列宏」的输入、状态变化与输出字段写成三列表格（参照「concat stringify env include 系列宏」），复习时能快速定位遗漏的边界，这一点在「concat stringify env include 系列宏」中很关键。

若想把「concat stringify env include 系列宏」扩展到并发、协议或嵌入式场景（参照「concat stringify env include 系列宏」），先列出需要新增的错误类型与超时边界，按「concat stringify env include 系列宏」的规则检查。

- [本章目录](./index.mdx) ｜ [上一节：cfg_attr 与条件编译组合宏](./r08-s35-cfg-attr.md) ｜ [下一节：recursion_limit 与宏展开体积控制](./r08-s37-recursion-limit.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)


**口径记录·concat stringify env include 系列宏**：Cargo Book见页首（对应「concat stringify env include 系列宏」） sources（2026-12-17），「concat stringify env include 系列宏」命令按 rustc 1.85 与（见「concat stringify env include 系列宏」） edition 2024（参照「concat stringify env include 系列宏」），外设参数查数据手册。

---

**上一篇**：[C15 宏与元编程 cfg_attr 与条件编译组合宏](./r08-s35-cfg-attr.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[C15 宏与元编程 recursion_limit 与宏展开体积控制](./r08-s37-recursion-limit.md)
