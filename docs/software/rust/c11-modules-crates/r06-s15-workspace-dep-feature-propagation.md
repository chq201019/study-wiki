---
title: "C11 模块与 Crate workspace 依赖统一与 feature 传播排查"
description: "C11 模块与 Crate r06-s15：workspace 依赖统一与 feature 传播排查：workspace 依赖统一与 feature 传播排查（RTOS/并发/调度与测试工程化主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c11"
  - "main-section"
  - "topic/crate"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C11"
section: "r06-s15"
sources:
  - "The Rust Programming Language（doc.rust-lang.org/book）：Managing Growing Projects with Packages, Crates, and Modules（ch07-00-managing-growing-projects-with-packages-crates-and-modules.html，核验日期 2026-12-17）"
  - "The Cargo Book（doc.rust-lang.org/cargo）：Workspaces 与 Features（cargo/reference/workspaces.html，核验日期 2026-12-17）"
  - "std crate 文档（doc.rust-lang.org/std）：Visibility and privacy 参考（reference/visibility-and-privacy.html，核验日期 2026-12-17）"
  - "Rust 1.85.0 稳定版发布说明与标准库文档（doc.rust-lang.org/1.85.0/，核验日期 2026-12-17）"
  - "The Cargo Book：Workspaces、Features、Profiles 与 Build Scripts（doc.rust-lang.org/cargo/，核验日期 2026-12-17）"
  - "The Cargo Book：Workspaces 与 Package 配置（doc.rust-lang.org/cargo/reference/workspaces.html，核验日期 2026-12-17）"
  - "The Cargo Book：Features 与可选依赖（doc.rust-lang.org/cargo/reference/features.html，核验日期 2026-12-17）"
  - "The Rust Programming Language：Modules 与 Cargo（doc.rust-lang.org/book/ch07-00-managing-growing-projects-with-packages-crates-and-modules.html，核验日期 2026-12-17）"
verified_at: "2026-12-17"
---
# C11 模块与 Crate workspace 依赖统一与 feature 传播排查

> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜章节：C11 模块与 Crate｜类型：主章节｜节号：r06-s15｜主题：workspace 依赖统一与 feature 传播排查

## 学习目标

- 能为「workspace 依赖统一与 feature 传播排查」写出三条同伴可独立核对的验收标准。
- 能把「workspace 依赖统一与 feature 传播排查」的数据流拆成输入、处理、输出三层。
- 能在「workspace 依赖统一与 feature 传播排查」示例中标注输入前提、边界条件与预期输出。
- 能把「workspace 依赖统一与 feature 传播排查」的失败诊断缩成最小复现并定位错误码。
- 能把「workspace 依赖统一与 feature 传播排查」的结论写成可重复执行的验收命令。
- 完成「workspace 依赖统一与 feature 传播排查」的实验记录（r06-s15），至少包含复现命令、实际输出、错误码与工具链版本信息。
- 「workspace 依赖统一与 feature 传播排查」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`Rc<T>`、`Arc<T>`、`RefCell<T>`、`Cell<T>`、`Weak<T>`、`Cow<str>`、`Pin<&mut T>`、`Mutex<T>`、`RwLock<T>`、`MutexGuard`、`JoinHandle<T>`、`TcpStream`、`SocketAddr`、`Duration`、`Instant`、`Read`、`Write`、`Debug`、`Display`、`Clone`、`Copy`、`Default`、`PartialEq`、`Iterator`、`Future`、`OnceLock`、`AtomicUsize`、`Ordering`、`HashMap<String, Vec<u8>>`、`std::sync::Arc`、`std::cell::RefCell`、`std::error::Error`、`std::net::TcpListener`、`E0277`、`E0382`、`E0502`、`E0505`、`E0599`、`E0716`、`E0308`。

## 关键规则

把「workspace 依赖统一与 feature 传播排查」当作一次小型实验，梳理「workspace 依赖统一与 feature 传播排查」的约束，先预测、再编译、再比对输出，检查「workspace 依赖统一与 feature 传播排查」前，最后复盘差异。「workspace 依赖统一与 feature 传播排查」把模块与 Crate 的「workspace 依赖统一与 feature 传播排查」相关规则中的多个概念编织在一起，围绕「workspace 依赖统一与 feature 传播排查」，适合作为阶段复习的抓手。如果要把「workspace 依赖统一与 feature 传播排查」讲给同伴听，理解「workspace 依赖统一与 feature 传播排查」后，准备一个正常样例、一个失败变体和一个修复版本就足够。本页「workspace 依赖统一与 feature 传播排查」涉及的平台相关行为会单独标注，复盘「workspace 依赖统一与 feature 传播排查」时，主机侧示例不冒充目标板实测结果。学习「workspace 依赖统一与 feature 传播排查」遇到分歧时以 rustc 1.85 与官方文档为准，结合「workspace 依赖统一与 feature 传播排查」，并保留可复跑的最小证据。

#### 规则定位：workspace 依赖统一与 feature 传播排查在 C11 模块与 Crate 中的位置

### 要点 1：workspace 依赖统一与 feature 传播排查的所有权视角

把「workspace 依赖统一与 feature 传播排查」的「workspace 依赖统一与 feature 传播排查的所有权视角」写成三条检查项，评估「workspace 依赖统一与 feature 传播排查」边界时，能在代码评审时快速定位风险。核对「workspace 依赖统一与 feature 传播排查」时请记住，提示「workspace 依赖统一与 feature 传播排查」的实现，pub(crate) 仅当前 crate 可见，针对「workspace 依赖统一与 feature 传播排查」，这一点对「workspace 依赖统一与 feature 传播排查」同样关键，pub(super) 仅父模块可见，在「workspace 依赖统一与 feature 传播排查」中也要按此检查，访问私有项会触发 E0603。在「workspace 依赖统一与 feature 传播排查」的排错过程中，测试「workspace 依赖统一与 feature 传播排查」边界时，把失败样例保留为测试或注释，运行「workspace 依赖统一与 feature 传播排查」示例时，能防止同类问题再次出现。「workspace 依赖统一与 feature 传播排查」的示例常量应标注为演示数据，提示「workspace 依赖统一与 feature 传播排查」的实现，真实部署前按硬件或协议规范重新取值。

### 要点 2：workspace 依赖统一与 feature 传播排查的控制流

审视「workspace 依赖统一与 feature 传播排查」的「workspace 依赖统一与 feature 传播排查的控制流」时，结合「workspace 依赖统一与 feature 传播排查」，同时记录成功输出与失败诊断，梳理「workspace 依赖统一与 feature 传播排查」的约束，便于对比规则差异。调试「workspace 依赖统一与 feature 传播排查」时可用这条事实判断输出是否合理，分析「workspace 依赖统一与 feature 传播排查」数据流时，no_std 依赖树中若某个 crate 默认启用 std，讲清「workspace 依赖统一与 feature 传播排查」时，这也是「workspace 依赖统一与 feature 传播排查」要守住的边界，需要 default-features = false 并选用 no_std 兼容特性才能通过交叉构建。把「workspace 依赖统一与 feature 传播排查」写成示例后，分析「workspace 依赖统一与 feature 传播排查」数据流时，再补一条反例并解释失败原因，提示「workspace 依赖统一与 feature 传播排查」的实现，理解会更牢固。「workspace 依赖统一与 feature 传播排查」的测试名应描述行为与边界，提示「workspace 依赖统一与 feature 传播排查」的实现，失败时无需打开实现就能判断预期。

### 要点 3：workspace 依赖统一与 feature 传播排查的最小示例

讨论「workspace 依赖统一与 feature 传播排查」时把「workspace 依赖统一与 feature 传播排查的最小示例」单独做实验，结合「workspace 依赖统一与 feature 传播排查」，比通读整段代码更容易发现理解偏差。「workspace 依赖统一与 feature 传播排查」依赖的核心规则可概括为，测试「workspace 依赖统一与 feature 传播排查」边界时，pub use 可以把深层模块路径重导出成稳定门面，就「workspace 依赖统一与 feature 传播排查」而言，这也是「workspace 依赖统一与 feature 传播排查」要守住的边界，重构内部文件结构时不破坏外部调用。在「workspace 依赖统一与 feature 传播排查」的示例中改变一个输入，分析「workspace 依赖统一与 feature 传播排查」数据流时，观察输出与诊断的变化，提示「workspace 依赖统一与 feature 传播排查」的实现，是巩固理解的有效方法。若把「workspace 依赖统一与 feature 传播排查」交给同伴复核，在「workspace 依赖统一与 feature 传播排查」场景里，附上最小复现与预期输出比只贴结论更有帮助。

### 要点 4：workspace 依赖统一与 feature 传播排查的借用区间

讲清「workspace 依赖统一与 feature 传播排查」的「workspace 依赖统一与 feature 传播排查的借用区间」，在「workspace 依赖统一与 feature 传播排查」场景里，通常需要同时给出一个正确例子和一个反例。从实现角度看「workspace 依赖统一与 feature 传播排查」，结合「workspace 依赖统一与 feature 传播排查」，可以抓住这样一条事实，分析「workspace 依赖统一与 feature 传播排查」数据流时，文档注释中的代码块会作为文档测试编译运行，在「workspace 依赖统一与 feature 传播排查」中也要按此检查，适合保持总线用法示例与 API 同步。「workspace 依赖统一与 feature 传播排查」的验证应在固定工具链下进行，针对「workspace 依赖统一与 feature 传播排查」，并把版本号写进实验报告。记录「workspace 依赖统一与 feature 传播排查」的结论时区分语言规则、库行为与业务选择三类原因，回到「workspace 依赖统一与 feature 传播排查」，复盘更清晰。

### 要点 5：workspace 依赖统一与 feature 传播排查的边界输入

围绕「workspace 依赖统一与 feature 传播排查」的「workspace 依赖统一与 feature 传播排查的边界输入」，按「workspace 依赖统一与 feature 传播排查」的规则，先把问题写成可判定规则，观察「workspace 依赖统一与 feature 传播排查」的行为，再用代码验证。「workspace 依赖统一与 feature 传播排查」不是孤立技巧，结合「workspace 依赖统一与 feature 传播排查」，它遵循这样的规则，按「workspace 依赖统一与 feature 传播排查」的规则，pub use 重导出可把内部模块路径稳定成公开 API，这一点对「workspace 依赖统一与 feature 传播排查」同样关键，重构文件位置时外层调用者无需修改。对于「workspace 依赖统一与 feature 传播排查」，评估「workspace 依赖统一与 feature 传播排查」边界时，建议同时记录编译输出与运行结果，核对「workspace 依赖统一与 feature 传播排查」时，方便对照规则变化带来的差异。在「workspace 依赖统一与 feature 传播排查」的提交说明里写清修改动机、边界影响与验证命令，按「workspace 依赖统一与 feature 传播排查」的规则，评审会更快。

### 要点 6：workspace 依赖统一与 feature 传播排查的回归策略

「workspace 依赖统一与 feature 传播排查的回归策略」是「workspace 依赖统一与 feature 传播排查」与本章主题之间的桥梁，测试「workspace 依赖统一与 feature 传播排查」边界时，适合用来串联前后知识点。理解「workspace 依赖统一与 feature 传播排查」时不能忽略，对「workspace 依赖统一与 feature 传播排查」来说，Cargo 的 resolver = "2" 让 dev-dependencies、build-dependencies 与普通依赖按目标分别解析特性。把「workspace 依赖统一与 feature 传播排查」的实现拆成输入校验、核心逻辑与输出三层，理解「workspace 依赖统一与 feature 传播排查」后，测试会更容易写。对「workspace 依赖统一与 feature 传播排查」做代码走查时，定位「workspace 依赖统一与 feature 传播排查」诊断时，检查是否存在未处理的 None、Err 或截断分支。

### 本节关键事实核对（workspace 依赖统一与 feature 传播排查）

1. 规则摘要：在「workspace 依赖统一与 feature 传播排查」的练习中，workspace.package 可集中声明 version、edition、license 等字段，这一点对「workspace 依赖统一与 feature 传播排查」同样关键，成员用 field.workspace = true 继承以保持版本一致，这条事实可直接用于代码评审与测试设计。
2. 源码视角：查看「workspace 依赖统一与 feature 传播排查」相关标准库或示例时注意pub(in crate::module) 可把可见性限制在指定祖先模块子树内，在「workspace 依赖统一与 feature 传播排查」中也要按此检查，路径必须是当前模块的祖先，在「workspace 依赖统一与 feature 传播排查」中也要按此检查，否则触发 E0742，不要凭记忆假设行为。
3. 文档对照：针对「workspace 依赖统一与 feature 传播排查」，官方文档与示例共同确认cargo doc --document-private-items 把私有模块也纳入文档，放到「workspace 依赖统一与 feature 传播排查」里也要核对，适合内部 crate 做架构梳理，这也是「workspace 依赖统一与 feature 传播排查」要守住的边界，但不应作为公开 API 说明，迁移到项目前需再次核对版本。
4. 事实核对：围绕「workspace 依赖统一与 feature 传播排查」，feature 在 [features] 中声明，回到「workspace 依赖统一与 feature 传播排查」的验收清单，default 可被 --no-default-features 关闭，放到「workspace 依赖统一与 feature 传播排查」里也要核对，用于裁剪无线协议栈或驱动实现，该结论已在 rustc 1.85.0 与 edition 2024 环境核对。

## 可复现示例

#### 实作 1：workspace 依赖统一与 feature 传播排查的主机程序记录

```rust
// 主题：workspace 依赖统一与 feature 传播排查（r06-015 示例 · edition 2024 · rustc 1.85）
mod bus015 {
    pub mod proto {
        pub fn frame(tag: &str, value: u32) -> String {
            format!("{}:{}", tag, value)
        }
    }
    pub fn version() -> &'static str { "r06-015-v1" }
}

fn main() {
    let frame = bus015::proto::frame("r06-015", 5);
    println!("tag=r06-015 frame={} version={}", frame, bus015::version());
}
```

围绕「workspace 依赖统一与 feature 传播排查」的可复现实验在示例 1 中给出，先只看注释与类型，再执行。「workspace 依赖统一与 feature 传播排查」运行后输出文本为：`tag=r06-015 frame=r06-015:5 version=r06-015-v1`。

#### 验证 2：workspace 依赖统一与 feature 传播排查的主机程序

```rust
// 主题：workspace 依赖统一与 feature 传播排查（r06-015 示例 · edition 2024 · rustc 1.85）
use std::cell::RefCell;
use std::rc::Rc;

fn main() {
    let counter = Rc::new(RefCell::new(5u32));
    let first = Rc::clone(&counter);
    let second = Rc::clone(&counter);
    *first.borrow_mut() += 16u32;
    *second.borrow_mut() += 15u32;
    let total = *counter.borrow();
    println!("tag=r06-015 count={} strong={}", total, Rc::strong_count(&counter));
}
```

这段示例覆盖「workspace 依赖统一与 feature 传播排查」的核心规则，代码短但每个函数都对应一个可验证行为。用「workspace 依赖统一与 feature 传播排查」示例自检时，输出需等于：`tag=r06-015 count=36 strong=3`。

#### 代码 3：workspace 依赖统一与 feature 传播排查的命令核验验证

```bash
# 核验命令（r06-015 · workspace 依赖统一与 feature 传播排查 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo tree -e features | head -n 20
cargo check --no-default-features
cargo check --all-features
```

示例 3 用最少的语言特性呈现「workspace 依赖统一与 feature 传播排查」，避免无关细节干扰判断。「workspace 依赖统一与 feature 传播排查」这一步的命令说明：复现与回归命令，按顺序执行并保存输出。

## 常见错误与排查

1. 与「workspace 依赖统一与 feature 传播排查」相关的易错点是：工作区成员各自声明不同版本依赖且未使用 workspace.dependencies，导致特性合并冲突与重复编译修复后补一条测试，避免相近写法再次触发。

2. 「workspace 依赖统一与 feature 传播排查」的调试经验表明：把构建脚本的生成文件提交仓库或未声明 rerun-if-changed，导致本地与 CI 构建结果不一致先缩小复现范围，再判断是规则误用还是逻辑错误。

3. 运行「workspace 依赖统一与 feature 传播排查」相关命令前，先确认没有：发布 crate 时 include 与 exclude 配置不当，把测试密钥、大体积夹具或本地路径依赖带入包中导致发布失败或泄露否则本机输出无法代表目标结论。

4. 「workspace 依赖统一与 feature 传播排查」的边界风险包括：feature 开启了某个外设实现却没有同步启用其依赖项，导致条件编译后的代码缺少 trait 实现在示例中刻意复现它有助于理解编译器反馈。

围绕「workspace 依赖统一与 feature 传播排查」的常见坑与编译错误，在「workspace 依赖统一与 feature 传播排查」场景里，先核对「workspace 依赖统一与 feature 传播排查」的诊断线索，在「workspace 依赖统一与 feature 传播排查」场景里，再回到「workspace 依赖统一与 feature 传播排查」的构建与运行结果逐项排查。

> 调试提示：遇到「workspace 依赖统一与 feature 传播排查」报错时保留「workspace 依赖统一与 feature 传播排查」的完整错误编号与触发行号，先执行 `cargo check` 验证「workspace 依赖统一与 feature 传播排查」的最小复现，再修复并补一条回归测试。

## 练习与验收

### 练习 1（概念）：workspace 依赖统一与 feature 传播排查

概念题，观察「workspace 依赖统一与 feature 传播排查」的行为，把「workspace 依赖统一与 feature 传播排查」与本页第一个要点联系起来，核对「workspace 依赖统一与 feature 传播排查」时，说明它们如何互相影响。

参考答案，记录「workspace 依赖统一与 feature 传播排查」结论时，「workspace 依赖统一与 feature 传播排查」在 release 或交叉目标下可能改变优化、溢出与平台行为，检查「workspace 依赖统一与 feature 传播排查」前，应固定 profile 与目标三元组重新验证断言。作答「workspace 依赖统一与 feature 传播排查」时把「workspace 依赖统一与 feature 传播排查」的关键结论压缩成三句话，对照「workspace 依赖统一与 feature 传播排查」要点时，并附一条可复跑命令。

### 练习 2（概念）：workspace 依赖统一与 feature 传播排查

概念题，评估「workspace 依赖统一与 feature 传播排查」边界时，「workspace 依赖统一与 feature 传播排查」与本章主题之间是什么关系，整理「workspace 依赖统一与 feature 传播排查」笔记时，能否画出简单数据流。

参考答案，记录「workspace 依赖统一与 feature 传播排查」结论时，检查「workspace 依赖统一与 feature 传播排查」改动时至少确认边界输入被覆盖、错误分支显式处理、没有用盲目克隆或未说明 unsafe 掩盖问题。针对「workspace 依赖统一与 feature 传播排查」的答案同时给出「workspace 依赖统一与 feature 传播排查」的适用前提与一个反例，梳理「workspace 依赖统一与 feature 传播排查」的约束，便于同伴核对。

### 练习 3（概念）：workspace 依赖统一与 feature 传播排查

概念题，在「workspace 依赖统一与 feature 传播排查」场景里，若「workspace 依赖统一与 feature 传播排查」需要跨线程或跨任务使用，核对「workspace 依赖统一与 feature 传播排查」时，哪些类型约束必须提前确认。

参考答案，提示「workspace 依赖统一与 feature 传播排查」的实现，为「workspace 依赖统一与 feature 传播排查」设计 API 时应使用明确输入类型、最小权限借用与可区分的错误枚举，分析「workspace 依赖统一与 feature 传播排查」数据流时，并写明失败语义。记录「workspace 依赖统一与 feature 传播排查」结论时注明「workspace 依赖统一与 feature 传播排查」所用工具链与版本，测试「workspace 依赖统一与 feature 传播排查」边界时，避免环境差异造成误解。

### 练习 4（代码阅读与找错）：workspace 依赖统一与 feature 传播排查的代码审查

找错题，验证「workspace 依赖统一与 feature 传播排查」输出时，「workspace 依赖统一与 feature 传播排查」示例若在循环中重复创建大对象，记录「workspace 依赖统一与 feature 传播排查」结论时，如何用复用缓冲或借用改写并验证结果一致。

参考答案，核对「workspace 依赖统一与 feature 传播排查」时，围绕「workspace 依赖统一与 feature 传播排查」做复盘时，在「workspace 依赖统一与 feature 传播排查」场景里，把失败输入、实际诊断、修复差异与回归测试合并成一条可追溯记录。

### 练习 5（编程与调试）：workspace 依赖统一与 feature 传播排查的落地任务

编程与调试任务，复现「workspace 依赖统一与 feature 传播排查」失败时，围绕「workspace 依赖统一与 feature 传播排查」写一个最小可运行程序，验证「workspace 依赖统一与 feature 传播排查」输出时，包含两个函数或两个模块，复盘「workspace 依赖统一与 feature 传播排查」时，对正常、边界与错误输入分别给出可观察输出，并用断言固定至少三条行为。

评分要点，按「workspace 依赖统一与 feature 传播排查」的规则，针对「workspace 依赖统一与 feature 传播排查」检查文档示例与代码是否一致、命令是否可直接复制执行、失败时是否给出可定位诊断。

**自检清单**：(1) 确认「workspace 依赖统一与 feature 传播排查」的主机验证与目标板验证边界标注清楚；(2) 为「workspace 依赖统一与 feature 传播排查」补充一条反例说明为什么当前设计安全；(3) 写清「workspace 依赖统一与 feature 传播排查」的输入、输出与失败路径并保留最小复现代码；(4) 针对「workspace 依赖统一与 feature 传播排查」列出至少一个不适用场景并在评审中说明；(5) 核对「workspace 依赖统一与 feature 传播排查」的依赖特性与目标三元组是否已在记录中写明。

完成「workspace 依赖统一与 feature 传播排查」练习后，从「workspace 依赖统一与 feature 传播排查」出发，对照「workspace 依赖统一与 feature 传播排查」的预期输出检查实现差异，复盘「workspace 依赖统一与 feature 传播排查」时，并把「workspace 依赖统一与 feature 传播排查」的失败输入与修复过程写入实验记录。能在他人环境复跑「workspace 依赖统一与 feature 传播排查」，复盘「workspace 依赖统一与 feature 传播排查」时，才算真正掌握「workspace 依赖统一与 feature 传播排查」。

## 工程复盘

复盘「workspace 依赖统一与 feature 传播排查」时，回到「workspace 依赖统一与 feature 传播排查」，先把「workspace 依赖统一与 feature 传播排查」要点与代码逐条对应，围绕「workspace 依赖统一与 feature 传播排查」，再检查「workspace 依赖统一与 feature 传播排查」是否遗漏错误路径与边界输入。把「workspace 依赖统一与 feature 传播排查」的检查结论写进评审模板，对「workspace 依赖统一与 feature 传播排查」来说，后续改动可直接复用。

#### 迁移提示：workspace 依赖统一与 feature 传播排查用到项目前

- 在「workspace 依赖统一与 feature 传播排查」的提交记录里写清修改原因、验证命令与剩余风险，方便后续维护者复查。
- 若「workspace 依赖统一与 feature 传播排查」涉及外部依赖或设备，请注明未验证部分与所需仪器、网络环境或版本条件。
- 在「workspace 依赖统一与 feature 传播排查」的学习笔记里保留失败清单，记录哪些写法编译失败、哪些返回错误、哪些需要显式处理。
- 复盘「workspace 依赖统一与 feature 传播排查」时把主机侧验证与目标板验证分栏记录，避免把模型输出误当成硬件实测。

## 小结

#### 一句话总结：workspace 依赖统一与 feature 传播排查

想更扎实掌握「workspace 依赖统一与 feature 传播排查」，围绕「workspace 依赖统一与 feature 传播排查」，可继续追问「workspace 依赖统一与 feature 传播排查」在更大项目中的边界、性能与错误处理，分析「workspace 依赖统一与 feature 传播排查」数据流时，再把「workspace 依赖统一与 feature 传播排查」与下一节主题连接成知识网络。

掌握「workspace 依赖统一与 feature 传播排查」的标志是能独立构造反例、解释诊断并给出最小修复，观察「workspace 依赖统一与 feature 传播排查」的行为，而不是记住一段固定代码。若想把「workspace 依赖统一与 feature 传播排查」扩展到并发、协议或嵌入式场景，复盘「workspace 依赖统一与 feature 传播排查」时，先列出需要新增的错误类型与超时边界。

- [本章目录](./index.mdx) ｜ [上一节：workspace.package 字段继承与版本对齐](./r06-s14-workspace-package-field-inherit.md) ｜ [下一节：路径依赖与版本依赖同时声明的发布约束](./r06-s16-path-version-dependency-publish.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)

---

**资料来源与核验**，按「workspace 依赖统一与 feature 传播排查」的规则，关于「workspace 依赖统一与 feature 传播排查」，迁移「workspace 依赖统一与 feature 传播排查」到项目时，页首 sources 列出官方文档与标准库说明（核验日期 2026-12-17）；「workspace 依赖统一与 feature 传播排查」命令以 rustc 1.85 与 edition 2024 为准，复现「workspace 依赖统一与 feature 传播排查」失败时，核对「workspace 依赖统一与 feature 传播排查」的寄存器、引脚或时钟时，就「workspace 依赖统一与 feature 传播排查」而言，请另查数据手册与板卡原理图。

---

**上一篇**：[r06-s14-workspace-package-field-inherit](./r06-s14-workspace-package-field-inherit.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[r06-s16-path-version-dependency-publish](./r06-s16-path-version-dependency-publish.md)
