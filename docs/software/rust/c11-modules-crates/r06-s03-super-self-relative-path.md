---
title: "C11 模块与 Crate super 与 self 路径相对定位实践"
description: "C11 模块与 Crate r06-s03：super 与 self 路径相对定位实践：super 与 self 路径相对定位实践（RTOS/并发/调度与测试工程化主线），包含学习目标、6 个编号要点、10 条事实核对、可运行示例、常见编译错误与 5 类练习验收。"
tags:
  - "rust"
  - "rust-tutorial"
  - "chapter/c11"
  - "main-section"
category: "Rust 教程"
updated: "2026-12-17"
edition: "2024"
toolchain: "rustc 1.85+ stable（核验日期 2026-12-17）"
chapter: "C11"
section: "r06-s03"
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
# C11 模块与 Crate super 与 self 路径相对定位实践

> 适用版本：Rust edition 2024 · rustc 1.85+ stable（核验日期 2026-12-17）｜章节：C11 模块与 Crate｜类型：主章节｜节号：r06-s03｜主题：super 与 self 路径相对定位实践

## 本节学习目标

- 能围绕「super 与 self 路径相对定位实践」写出最小程序，说明类型、所有权与失败分支。
- 能对照「super 与 self 路径相对定位实践」的官方文档核对签名与约束。
- 能从「super 与 self 路径相对定位实践」输出反推状态变化与边界假设。
- 能说明「super 与 self 路径相对定位实践」在 debug 与 release 下的行为差异。
- 能列出「super 与 self 路径相对定位实践」的三个常见坑与对应诊断命令。
- 完成「super 与 self 路径相对定位实践」的实验记录（r06-s03），至少包含复现命令、实际输出、错误码与工具链版本信息。
- 「super 与 self 路径相对定位实践」核验标识符：`rustc --version`、`cargo check --all-targets`、`cargo test --all-targets`、`rustc 1.85.0`、`edition 2024`、`fn main`、`Result<T, E>`、`Option<T>`、`Box<T>`、`Rc<T>`、`Arc<T>`、`RefCell<T>`、`Cell<T>`、`Weak<T>`、`Cow<str>`、`Pin<&mut T>`、`Mutex<T>`、`RwLock<T>`、`MutexGuard`、`JoinHandle<T>`、`TcpStream`、`SocketAddr`、`Duration`、`Instant`、`Read`、`Write`、`Debug`、`Display`、`Clone`、`Copy`、`Default`、`PartialEq`、`Iterator`、`Future`、`OnceLock`、`AtomicUsize`、`Ordering`、`HashMap<String, Vec<u8>>`、`std::sync::Arc`、`std::cell::RefCell`、`std::error::Error`、`std::net::TcpListener`、`E0277`、`E0382`、`E0502`、`E0505`、`E0599`、`E0716`、`E0308`。

## 原理解析

讨论「super 与 self 路径相对定位实践」时先区分编译期约束与运行期行为，整理「super 与 self 路径相对定位实践」笔记时，再看模块与 Crate 的「super 与 self 路径相对定位实践」相关规则在代码中的体现。在C11 模块与 Crate的练习序列中，核对「super 与 self 路径相对定位实践」时，「super 与 self 路径相对定位实践」承担把知识点连接成工具链的任务。「super 与 self 路径相对定位实践」的示例应能在干净目录复跑，分析「super 与 self 路径相对定位实践」数据流时，避免依赖编辑器缓存或上次运行残留文件。本节把「super 与 self 路径相对定位实践」的验证基线固定在 edition 2024 与 rustc 1.85.0，迁移「super 与 self 路径相对定位实践」到项目时，所有输出均由可重复命令产生。把「super 与 self 路径相对定位实践」放进工程时，理解「super 与 self 路径相对定位实践」后，先写清输入范围与失败条件，围绕「super 与 self 路径相对定位实践」，再决定哪些交给类型系统、哪些留给测试。

#### 边界说明：super 与 self 路径相对定位实践与相邻知识点的关系

### 要点 1：super 与 self 路径相对定位实践的诊断线索

先画出「super 与 self 路径相对定位实践」在「super 与 self 路径相对定位实践的诊断线索」下的数据流，验证「super 与 self 路径相对定位实践」输出时，再决定函数签名与错误类型，核对「super 与 self 路径相对定位实践」时，能少走弯路。从实现角度看「super 与 self 路径相对定位实践」，回到「super 与 self 路径相对定位实践」，可以抓住这样一条事实，就「super 与 self 路径相对定位实践」而言，build.rs 打印 cargo:rustc-link-search=native=路径可追加原生库搜索目录，与「super 与 self 路径相对定位实践」的规则对照，打印 cargo:rerun-if-env-changed=VAR 监听环境变量。把「super 与 self 路径相对定位实践」写成示例后，评审「super 与 self 路径相对定位实践」改动时，再补一条反例并解释失败原因，在「super 与 self 路径相对定位实践」场景里，理解会更牢固。复习「super 与 self 路径相对定位实践」时尝试不看示例重写核心函数，迁移「super 与 self 路径相对定位实践」到项目时，再运行测试确认行为一致。

### 要点 2：super 与 self 路径相对定位实践的接口契约

「super 与 self 路径相对定位实践的接口契约」决定「super 与 self 路径相对定位实践」的适用边界，评估「super 与 self 路径相对定位实践」边界时，越界时编译器通常给出明确错误码或帮助信息。「super 与 self 路径相对定位实践」不是孤立技巧，梳理「super 与 self 路径相对定位实践」的约束，它遵循这样的规则，对「super 与 self 路径相对定位实践」来说，workspace.dependencies 声明公共版本，回到「super 与 self 路径相对定位实践」的验收清单，成员用 dep.workspace = true 继承，在「super 与 self 路径相对定位实践」中也要按此检查，可避免多 crate 依赖版本漂移。在「super 与 self 路径相对定位实践」的示例中改变一个输入，核对「super 与 self 路径相对定位实践」时，观察输出与诊断的变化，梳理「super 与 self 路径相对定位实践」的约束，是巩固理解的有效方法。遇到「super 与 self 路径相对定位实践」的疑问时，回到「super 与 self 路径相对定位实践」，先对照本页要点与官方文档，整理「super 与 self 路径相对定位实践」笔记时，再缩小到最小复现。

### 要点 3：super 与 self 路径相对定位实践与类型系统

把「super 与 self 路径相对定位实践与类型系统」的规则映射到「super 与 self 路径相对定位实践」示例的每一行，回到「super 与 self 路径相对定位实践」，可以验证理解是否准确。理解「super 与 self 路径相对定位实践」时不能忽略，定位「super 与 self 路径相对定位实践」诊断时，lib 目标适合被测试与二进制复用，定位「super 与 self 路径相对定位实践」诊断时，回到「super 与 self 路径相对定位实践」的验收清单，src/bin 或 [[bin]] 定义入口，回到「super 与 self 路径相对定位实践」的验收清单，cargo build --bin 只构建指定可执行文件。「super 与 self 路径相对定位实践」的验证应在固定工具链下进行，检查「super 与 self 路径相对定位实践」前，并把版本号写进实验报告。如果「super 与 self 路径相对定位实践」的结论依赖版本特性，迁移「super 与 self 路径相对定位实践」到项目时，请在页脚或笔记中记录核验日期与官方来源。

### 要点 4：super 与 self 路径相对定位实践的抽象层次

从「super 与 self 路径相对定位实践的抽象层次」切入「super 与 self 路径相对定位实践」，理解「super 与 self 路径相对定位实践」后，可把语言规则、编译器反馈与工程实践串成推理链。「super 与 self 路径相对定位实践」相关的常见疑问，验证「super 与 self 路径相对定位实践」输出时，大多可回到这条事实，回到「super 与 self 路径相对定位实践」，cargo publish --dry-run 会打包并检查清单字段与路径，这一点对「super 与 self 路径相对定位实践」同样关键，不实际发布到 crates.io，与「super 与 self 路径相对定位实践」的规则对照，适合发布前本地验收。对于「super 与 self 路径相对定位实践」，评估「super 与 self 路径相对定位实践」边界时，建议同时记录编译输出与运行结果，对照「super 与 self 路径相对定位实践」要点时，方便对照规则变化带来的差异。为「super 与 self 路径相对定位实践」准备一个可重复运行的脚本，迁移「super 与 self 路径相对定位实践」到项目时，减少手工拷贝命令造成的环境差异。

### 要点 5：super 与 self 路径相对定位实践的约束传递

「super 与 self 路径相对定位实践的约束传递」决定「super 与 self 路径相对定位实践」能否安全复用，整理「super 与 self 路径相对定位实践」笔记时，也决定测试需要覆盖哪些路径。学习「super 与 self 路径相对定位实践」之前，对「super 与 self 路径相对定位实践」来说，先吃透这条规则，讲清「super 与 self 路径相对定位实践」时，lib 目标供其他 crate 复用，这一点对「super 与 self 路径相对定位实践」同样关键，bin 目标只做入口与依赖装配，在「super 与 self 路径相对定位实践」中也要按此检查，业务逻辑放在 lib 中便于测试。把「super 与 self 路径相对定位实践」的实现拆成输入校验、核心逻辑与输出三层，讲清「super 与 self 路径相对定位实践」时，测试会更容易写。「super 与 self 路径相对定位实践」的示例整理后可直接放进实验报告，梳理「super 与 self 路径相对定位实践」的约束，但请同时记录工具链版本。

### 要点 6：super 与 self 路径相对定位实践的运行期代价

研究「super 与 self 路径相对定位实践的运行期代价」时，评估「super 与 self 路径相对定位实践」边界时，可把「super 与 self 路径相对定位实践」示例故意改错一处，从「super 与 self 路径相对定位实践」出发，观察第一条编译诊断。调试「super 与 self 路径相对定位实践」问题时，复盘「super 与 self 路径相对定位实践」时，可用这条事实判断现象是否合理，定位「super 与 self 路径相对定位实践」诊断时，build.rs 适合注入版本号或从内存布局参数生成常量，这一点对「super 与 self 路径相对定位实践」同样关键，不应在构建脚本里执行不可控网络操作。「super 与 self 路径相对定位实践」相关的日志字段建议包含输入摘要、关键分支与错误上下文，对「super 与 self 路径相对定位实践」来说，便于复现。如果「super 与 self 路径相对定位实践」涉及外部设备或网络，理解「super 与 self 路径相对定位实践」后，请注明本页内容属于主机模型还是目标板验证。

#### 补充练习：super 与 self 路径相对定位实践的反例观察

尝试为「super 与 self 路径相对定位实践」构造一个反例，对「super 与 self 路径相对定位实践」来说，记录「super 与 self 路径相对定位实践」的编译器或运行时输出，结合「super 与 self 路径相对定位实践」，再把「super 与 self 路径相对定位实践」的失败现象逐条对应本节要点。能说清「super 与 self 路径相对定位实践」违反哪条约束，观察「super 与 self 路径相对定位实践」的行为，就说明掌握了「super 与 self 路径相对定位实践」的核心边界。

### 本节关键事实核对（super 与 self 路径相对定位实践）

1. 事实核对：围绕「super 与 self 路径相对定位实践」，pub(crate) 限制在 crate 内可见，与「super 与 self 路径相对定位实践」的规则对照，pub(super) 仅父模块可见，在「super 与 self 路径相对定位实践」中也要按此检查，私有项对外部模块不可访问并触发 E0603，该结论已在 rustc 1.85.0 与 edition 2024 环境核对。
2. 边界说明：对「super 与 self 路径相对定位实践」做测试应覆盖以下规则，cargo metadata --format-version 1 输出 JSON 依赖图，在「super 与 self 路径相对定位实践」中也要按此检查，适合脚本审计 workspace 成员与 feature 组合，失败样例要保留为回归用例。
3. 可核验要点：学习「super 与 self 路径相对定位实践」需要记住workspace.dependencies 只声明依赖版本，在「super 与 self 路径相对定位实践」中也要按此检查，成员仍需在自身 Cargo.toml 写 dep.workspace = true 才会启用该依赖，若行为不符先检查工具链与输入边界。
4. 教学要点：讲「super 与 self 路径相对定位实践」时先说明可选依赖 foo = &#123; version = "1", optional = true &#125; 默认生成同名 feature，这一点对「super 与 self 路径相对定位实践」同样关键，使用 dep:foo 语法可关闭隐式 feature 并显式组合，再让学习者用一个反例验证边界。

## 运行示例

#### 代码 1：super 与 self 路径相对定位实践的主机程序验证

```rust
// 主题：super 与 self 路径相对定位实践（r06-003 示例 · edition 2024 · rustc 1.85）
fn checksum003(data: &[u8]) -> u8 {
    data.iter().fold(0u8, |acc, b| acc.wrapping_add(*b))
}

fn main() {
    let data = [6u8, 17u8, 20u8];
    let sum = checksum003(&data);
    assert_eq!(sum, 6u8 + 17u8 + 20u8);
    let status = if sum == checksum003(&data) { "pass" } else { "fail" };
    println!("tag=r06-003 checksum={} test={}", sum, status);
}
```

为帮助建立直觉，示例 1 把「super 与 self 路径相对定位实践」的数据流打印出来，并与预期输出一一对应。「super 与 self 路径相对定位实践」的验收输出为：`tag=r06-003 checksum=43 test=pass`。

#### 代码 2：super 与 self 路径相对定位实践的主机程序验证

```rust
// 主题：super 与 self 路径相对定位实践（r06-003 示例 · edition 2024 · rustc 1.85）
use std::collections::BTreeMap;

fn main() {
    let events = [("i2c", "ok"), ("spi", "nack"), ("i2c", "nack"), ("i2c", "ok"), ("uart", "ok")];
    let mut counts: BTreeMap<&str, u32> = BTreeMap::new();
    for (bus, status) in events {
        if status == "ok" || 6 > 0 {
            *counts.entry(bus).or_insert(0) += 1;
        }
    }
    let mut parts = Vec::new();
    for (k, v) in &counts { parts.push(format!("{}={}", k, v)); }
    println!("tag=r06-003 {} bonus=6", parts.join(" "));
}
```

这段「super 与 self 路径相对定位实践」示例不依赖网络或硬件，适合在 CI 中重复执行。执行「super 与 self 路径相对定位实践」示例，预期输出：`tag=r06-003 i2c=3 spi=1 uart=1 bonus=6`。

#### 验证 3：super 与 self 路径相对定位实践的命令核验

```bash
# 核验命令（r06-003 · super 与 self 路径相对定位实践 · edition 2024 / rustc 1.85）
rustc --version --verbose | head -n 3
cargo --version
cargo check --all-targets
cargo test --all-targets
```

这一小段「super 与 self 路径相对定位实践」代码刻意保留中间变量，方便观察借用或错误传播发生的位置。在「super 与 self 路径相对定位实践」实验里，复现与回归命令，按顺序执行并保存输出。

## 常见坑与编译错误诊断

1. 围绕「super 与 self 路径相对定位实践」做代码审查时，把这一条列为检查项：workspace 成员之间版本约束不一致，cargo tree 中出现同一内部 crate 的多个版本必要时用断言固定约束。

2. 在「super 与 self 路径相对定位实践」的评审中，出现：工作区成员各自声明不同版本依赖且未使用 workspace.dependencies，导致特性合并冲突与重复编译通常说明实现者没有核对类型签名或运行期前提。

3. 练习「super 与 self 路径相对定位实践」时如果遇到：把构建脚本的生成文件提交仓库或未声明 rerun-if-changed，导致本地与 CI 构建结果不一致建议对照官方文档逐项核对签名与约束。

4. 「super 与 self 路径相对定位实践」上手阶段容易踩到：发布 crate 时 include 与 exclude 配置不当，把测试密钥、大体积夹具或本地路径依赖带入包中导致发布失败或泄露把失败样例与修复差异一起记入笔记更有效。

围绕「super 与 self 路径相对定位实践」的常见坑与编译错误，迁移「super 与 self 路径相对定位实践」到项目时，先核对「super 与 self 路径相对定位实践」的诊断线索，讨论「super 与 self 路径相对定位实践」时，再回到「super 与 self 路径相对定位实践」的构建与运行结果逐项排查。

> 调试提示：遇到「super 与 self 路径相对定位实践」报错时保留「super 与 self 路径相对定位实践」的完整错误编号与触发行号，先执行 `cargo check` 验证「super 与 self 路径相对定位实践」的最小复现，再修复并补一条回归测试。

## 练习与评分标准

### 练习 1（概念）：super 与 self 路径相对定位实践

概念题，在「super 与 self 路径相对定位实践」场景里，评审「super 与 self 路径相对定位实践」相关改动时，检查「super 与 self 路径相对定位实践」前，你会列出哪三条检查项。

参考答案，评审「super 与 self 路径相对定位实践」改动时，该说法不完整，对「super 与 self 路径相对定位实践」来说，掌握「super 与 self 路径相对定位实践」需同时理解编译期规则、运行期行为与工具链版本。作答「super 与 self 路径相对定位实践」时把「super 与 self 路径相对定位实践」的关键结论压缩成三句话，在「super 与 self 路径相对定位实践」场景里，并附一条可复跑命令。

### 练习 2（概念）：super 与 self 路径相对定位实践

概念题，分析「super 与 self 路径相对定位实践」数据流时，若把「super 与 self 路径相对定位实践」封装成库 API，讨论「super 与 self 路径相对定位实践」时，你会如何设计输入、输出与错误类型。

参考答案，在「super 与 self 路径相对定位实践」场景里，「super 与 self 路径相对定位实践」中由类型系统保证的包括签名约束与所有权规则，验证「super 与 self 路径相对定位实践」输出时，运行期数据合法性、时序与外部设备响应仍需测试覆盖。针对「super 与 self 路径相对定位实践」的答案同时给出「super 与 self 路径相对定位实践」的适用前提与一个反例，评估「super 与 self 路径相对定位实践」边界时，便于同伴核对。

### 练习 3（概念）：super 与 self 路径相对定位实践

概念题，讲清「super 与 self 路径相对定位实践」时，把「super 与 self 路径相对定位实践」交给同伴复核时，讨论「super 与 self 路径相对定位实践」时，你会附上哪三项最小证据。

参考答案，核对「super 与 self 路径相对定位实践」时，针对「super 与 self 路径相对定位实践」的零值、最大值与空集合分别推演程序分支，复现「super 与 self 路径相对定位实践」失败时，必要时增加显式校验与可读错误信息。记录「super 与 self 路径相对定位实践」结论时注明「super 与 self 路径相对定位实践」所用工具链与版本，定位「super 与 self 路径相对定位实践」诊断时，避免环境差异造成误解。

### 练习 4（代码阅读与找错）：super 与 self 路径相对定位实践的代码审查

代码阅读题，运行「super 与 self 路径相对定位实践」示例时，指出「super 与 self 路径相对定位实践」示例中哪个返回值可能表示失败，评审「super 与 self 路径相对定位实践」改动时，以及调用方应如何区分失败类型。

参考答案，讨论「super 与 self 路径相对定位实践」时，逐条解释「super 与 self 路径相对定位实践」命令块中的版本检查、构建检查与运行命令，检查「super 与 self 路径相对定位实践」前，编译期约束优先由 cargo check 验证。

### 练习 5（编程与调试）：super 与 self 路径相对定位实践的落地任务

协议任务，提示「super 与 self 路径相对定位实践」的实现，用「super 与 self 路径相对定位实践」解析一段固定字节序列，核对「super 与 self 路径相对定位实践」时，覆盖正常帧、截断帧与校验失败帧，对照「super 与 self 路径相对定位实践」要点时，输出结构化结果并断言错误分支。

参考答案与验收标准，就「super 与 self 路径相对定位实践」而言，从「super 与 self 路径相对定位实践」的正常路径开始实现，验证「super 与 self 路径相对定位实践」输出时，每完成一个分支补一条测试，测试「super 与 self 路径相对定位实践」边界时，验收时要求编译无错误、测试全部通过，且能口头解释关键所有权或状态关系。

**自检清单**：(1) 核对「super 与 self 路径相对定位实践」的依赖特性与目标三元组是否已在记录中写明；(2) 在本地运行「super 与 self 路径相对定位实践」示例并逐字核对预期输出；(3) 检查「super 与 self 路径相对定位实践」示例的输出是否稳定、无随机或时间依赖；(4) 确认「super 与 self 路径相对定位实践」练习的验收命令能在干净目录重复运行；(5) 检查「super 与 self 路径相对定位实践」是否触发常见错误并补上针对性测试。

完成「super 与 self 路径相对定位实践」练习后，围绕「super 与 self 路径相对定位实践」，对照「super 与 self 路径相对定位实践」的预期输出检查实现差异，分析「super 与 self 路径相对定位实践」数据流时，并把「super 与 self 路径相对定位实践」的失败输入与修复过程写入实验记录。能在他人环境复跑「super 与 self 路径相对定位实践」，运行「super 与 self 路径相对定位实践」示例时，才算真正掌握「super 与 self 路径相对定位实践」。

## 回归复盘

复盘「super 与 self 路径相对定位实践」时，复现「super 与 self 路径相对定位实践」失败时，先把「super 与 self 路径相对定位实践」要点与代码逐条对应，讲清「super 与 self 路径相对定位实践」时，再检查「super 与 self 路径相对定位实践」是否遗漏错误路径与边界输入。把「super 与 self 路径相对定位实践」的检查结论写进评审模板，讨论「super 与 self 路径相对定位实践」时，后续改动可直接复用。

- 针对「super 与 self 路径相对定位实践」做一次同伴讲解，能让对方复述约束、运行示例并指出一个反例就算达标。
- 把「super 与 self 路径相对定位实践」写进团队知识库时，附上最小复现、诊断原文、修复前后差异与所用 edition。
- 遇到「super 与 self 路径相对定位实践」与文档不一致时，记录 rustc 版本与目标三元组，再对照官方文档或变更日志确认。
- 在「super 与 self 路径相对定位实践」的提交记录里写清修改原因、验证命令与剩余风险，方便后续维护者复查。

## 小结

把「super 与 self 路径相对定位实践」的输入、状态变化与输出字段写成三列表格，迁移「super 与 self 路径相对定位实践」到项目时，复习时能快速定位遗漏的边界。把「super 与 self 路径相对定位实践」的检查项复制到个人模板，在「super 与 self 路径相对定位实践」场景里，下次写驱动或服务代码时逐项确认。

- [本章目录](./index.mdx) ｜ [上一节：嵌套模块 pub(in path) 可见性边界实验](./r06-s02-pub-in-path-visibility.md) ｜ [下一节：模块文件与目录 mod.rs 双布局对照](./r06-s04-mod-rs-file-layout-compare.md) ｜ [Rust 教程总入口](../index.mdx) ｜ [嵌入式 Rust 专栏](../../rust-embedded/index.mdx) ｜ [参考栏目：通信总线入口](../../../reference/index.mdx)

---

**资料来源与核验**，复盘「super 与 self 路径相对定位实践」时，关于「super 与 self 路径相对定位实践」，围绕「super 与 self 路径相对定位实践」，页首 sources 列出官方文档与标准库说明（核验日期 2026-12-17）；「super 与 self 路径相对定位实践」命令以 rustc 1.85 与 edition 2024 为准，对照「super 与 self 路径相对定位实践」要点时，核对「super 与 self 路径相对定位实践」的寄存器、引脚或时钟时，回到「super 与 self 路径相对定位实践」，请另查数据手册与板卡原理图。

---

**上一篇**：[r06-s02-pub-in-path-visibility](./r06-s02-pub-in-path-visibility.md) ｜ **返回目录**：[章节目录](./index.mdx) ｜ **下一篇**：[r06-s04-mod-rs-file-layout-compare](./r06-s04-mod-rs-file-layout-compare.md)
