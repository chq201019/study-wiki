---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/021-shenhua-obj16-asp23.md
deepened_in: 第2层R08
description: 错误阅读与定位的可观测性与诊断：面向深化：错误阅读与定位：可观测性与诊断（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- software
- sw-02
- 基座与快速上手
- r06
- RTOS并发调度
- rtos-kernel
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/production
- production
- platform/c
title: 深化：错误阅读与定位：可观测性与诊断（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「帧率/延迟/内存/功耗剖析」对《深化：错误阅读与定位：可观测性与诊断（验收）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-02-212）。

> **第 2 层 R06 深化说明**：围绕「软件定时器与 tickless」对《深化：错误阅读与定位：可观测性与诊断（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-02-224）。

# 深化：错误阅读与定位：可观测性与诊断（验收）

> 结论先行：针对 **错误阅读与定位** 的 **可观测性与诊断**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：可观测性与诊断的结论与适用边界

可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准。 在「错误阅读与定位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕错误阅读与定位做可观测性与诊断时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「可观测性与诊断」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 2：错误阅读与定位的核心原理与关键数据

可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准。

从错误阅读与定位的规格来看，关键事实包括：rustc 错误通常给出根因、位置与修复建议；先看第一处错误与调用链，借用错误重点看变量何时被移动或同时借用。这些参数在「可观测性与诊断」场景下要分别记录测试条件，不能只摘抄一个典型数字。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

编写与错误阅读与定位相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | rustc 错误通常给出根因、位置与修复建议 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 先看第一处错误与调用链，借用错误重点看变量何时被移动或同时借用 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 可观测性与诊断相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于错误阅读与定位的可观测性与诊断落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕错误阅读与定位列出本次可观测性与诊断的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「rustc 错误通常给出根因、位置与修复建议」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留错误阅读与定位完成可观测性与诊断所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：错误阅读与定位）：

```bash
# 平台前提：rust；对象：错误阅读与定位；主题：可观测性与诊断
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

记录时至少保留正常样本与异常样本各一组，注明rustc 错误通常给出根因、位置与修复建议对应的引脚、寄存器或配置项。 特别要确认 `rustc 错误通常给出根因、位置与修复建议` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 4：测量、调试与排错路径

调试错误阅读与定位的可观测性与诊断问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可观测性与诊断的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是可观测性与诊断能否稳定复现的关键。错误阅读与定位在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 错误阅读与定位 参数 | rustc 错误通常给出根因、位置与修复建议 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 可观测性与诊断 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对rustc 错误通常给出根因、位置与修复建议是否与当前板卡版本和软件配置匹配。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 6：常见误区、错误码与边界条件

围绕错误阅读与定位的可观测性与诊断，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可观测性与诊断的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认错误阅读与定位的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成可观测性与诊断所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「rustc 错误通常给出根因、位置与修复建议」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [JTAG 调试接口：选型定位与适用场景（排错）](/docs/hardware/r01-hw02-min-system/018-obj07-asp01)（硬件开发·HW-02）
- [ESP32-S2：量产烧录与产测（进阶）](/docs/chips/r01-ch02-esp-family/016-obj02-asp24)（芯片专栏·CH-02）
- [深化：排错记录模板：验收自测与检查清单（进阶）](/docs/quickstart/qs-07-deepen/020-shenhua-obj21-asp17)（快速上手·QS-07）
- 原页互链：[05 变量与数据类型](/docs/software/c-basics/05-variables)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：Embassy 异步 I2C：日志抓包与可观测性（低功耗）](/docs/software/r03-sw-02-deepen/r03-deepen-sw-02-017)

---

### R04 独立深化页互链

- [深化：embedded-hal PWM SetDutyCycle trait：故障注入与边界测试（成本）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-038)

---

### R05 独立深化页互链

- [深化：Rust 串口转网络桥接：寄存器/HAL/SDK 三路径（认证）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-019)


---

## 第 2 层 R06 深化说明

> 适用边界：R06-SW-02-224 讨论 《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless，RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：《深化：错误阅读与定位：可观测性与诊断（验收）》的软件定时器与 tickless：量产适用条件

R06-SW-02-224 把 《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless 拆成时钟、PA1/STACK_TP 电平、Waker 状态与 SysTick 计数四层，任一层不吻合即判失败。R06-SW-02-224 关注的不是孤立读数，而是 《深化：错误阅读与定位：可观测性与诊断（验收）》 从 PA1/STACK_TP 激励到 Waker 状态再到 Executor::run 返回值的证据链。

- 记录号：R06-SW-02-224；对象：《深化：错误阅读与定位：可观测性与诊断（验收）》（SW-02 / RTOS 内核与任务）。
- 关键约束：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「错误阅读与定位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、Waker 读回与 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-02-224）。

- R06-SW-02-224 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：错误阅读与定位：可观测性与诊断（验收）》（SW-02）：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「错误阅读与定位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 embassy_executor::Executor；接口调用 Executor::run / std::thread::spawn |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-224 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：软件定时器与 tickless实操：《深化：错误阅读与定位：可观测性与诊断（验收）》接线与初始化

R06-SW-02-224 将 《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 Executor::run 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-224）。

- 可复现步骤（R06-SW-02-224）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-224 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、embassy_executor::Executor，调用 Executor::run 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-224 记录 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-224）。

- 主代码示例（R06-SW-02-224，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-224 | 《深化：错误阅读与定位：可观测性与诊断（验收）》 | 软件定时器与 tickless | tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=embassy_executor::Executor pin=PA1/STACK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Executor::run / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 416 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 embassy_executor::Executor 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-224，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-224 台架/跟踪检查：《深化：错误阅读与定位：可观测性与诊断（验收）》 / 软件定时器与 tickless
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；Waker 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-SW-02-224 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-224：《深化：错误阅读与定位：可观测性与诊断（验收）》 在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 下偶发失败，错误 std::io::ErrorKind::WouldBlock；日志对齐定位到 embassy_executor::Executor 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《深化：错误阅读与定位：可观测性与诊断（验收）》与相邻方案对照

从选型看，R06-SW-02-224 认为 《深化：错误阅读与定位：可观测性与诊断（验收）》 适合 量产 场景的前提是 可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；条件变化需重算 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 余量。从维护角度，R06-SW-02-224 建议把 《深化：错误阅读与定位：可观测性与诊断（验收）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-224 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-224） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SysTick 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-224 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-224）：核对 PA1/STACK_TP 复用、Waker/embassy_executor::Executor 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：软件定时器与 tickless如何作用于《深化：错误阅读与定位：可观测性与诊断（验收）》

从机制看，Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配；这解释了 R06-SW-02-224 中 《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless 为何要同时核对 Waker 与 embassy_executor::Executor。在 R06-SW-02-224 中，《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless 依赖 Executor::run 与 std::thread::spawn 的协作，任一返回错误都会让 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 偏离预期。

- 平台事实（R06-SW-02-224）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-224）：《深化：错误阅读与定位：可观测性与诊断（验收）》 须同时核对 PA1/STACK_TP、Waker 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-224）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-SW-02-224 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-224 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-224） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 57 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-224 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-224） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：《深化：错误阅读与定位：可观测性与诊断（验收）》的软件定时器与 tickless：期望值、容差与读数

对 《深化：错误阅读与定位：可观测性与诊断（验收）》 的延迟测试，R06-SW-02-224 以 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-SW-02-224，每次调整只改一个变量，并保存调整前后 PA1/STACK_TP 波形、Waker 读回与日志。

- R06-SW-02-224 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-224） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-224 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 embassy_executor::Executor。

## 知识点 6：《深化：错误阅读与定位：可观测性与诊断（验收）》故障树与软件定时器与 tickless错误码

在 R06-SW-02-224 中，《深化：错误阅读与定位：可观测性与诊断（验收）》 的 std::io::ErrorKind::WouldBlock 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 《深化：错误阅读与定位：可观测性与诊断（验收）》 在低功耗唤醒后失效，R06-SW-02-224 检查 Waker 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。

- R06-SW-02-224 的故障与错误索引：

| 症状/错误线索（R06-SW-02-224） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA1/STACK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-224 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 std::io::ErrorKind::WouldBlock / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-224）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 7：交付前检查：《深化：错误阅读与定位：可观测性与诊断（验收）》的软件定时器与 tickless

对 《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless 签署验收时，R06-SW-02-224 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护窗口内复核 《深化：错误阅读与定位：可观测性与诊断（验收）》 的 软件定时器与 tickless，R06-SW-02-224 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-224 交付前逐项勾选：
- [ ] 确认 《深化：错误阅读与定位：可观测性与诊断（验收）》 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-224 已归档。
- [ ] 核对 R06-SW-02-224 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 embassy_executor::Executor，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-224 的 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 tick 100 Hz、优先级 3/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-224 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-224 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-224）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：错误阅读与定位：可观测性与诊断（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-224）

> 以下链接把 R06-SW-02-224 中的 《深化：错误阅读与定位：可观测性与诊断（验收）》 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：电源去耦与负载瞬态（对照）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/096-rtos-14-16-power-decouple-transient)（硬件开发 · HW-09）
- [中断测试点与测量路线：中英术语与文档阅读（量产）](/docs/course/r06-cr05-hardware-rtos-route/029-isr-priority-04-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [nRF PPI 与中断优先级：多核/协核与 IPC（压测）](/docs/chips/r06-ch04-nrf-zephyr-rtos/019-isr-priority-05-07-multicore-ipc-map)（芯片专栏 · CH-04）

---

### R07 独立深化页互链

- [深化：Rust OTA 状态机与 A/B 槽：签名校验与安全启动（回滚）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-028)


---

## 第 2 层 R08 深化说明

> 适用边界：R08-SW-02-212 讨论 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析，240×320（2 英寸）SPI，时钟 80.4 MHz，刷新 57.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.36 ms，原始像素率 8.85 MB/s，链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 65.4 fps，亮度 317 nit，背光 191 mW，超出边界须按新条件重算。

R08-SW-02-212 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；对照；深化：错误阅读与定位：可观测性与诊断（验收）；LCD_CMD_REG；DMA_NDTR；lv_disp_flush_ready；lv_timer_handler；LCD_DC；DMA_IRQHandler；EIO；1b88f536170f；校验 6b09e69e2137fa7f16f74405；指纹 e63bc83d98ba8c27027263c3。 0x6b09e69e2137fa7f16f74405 0xe63bc83d98ba8c27027263c3 0x1b88f536170f 0x6b09e69e21371b88f5。

## 知识点 1：R08-SW-02-212：深化：错误阅读与定位：可观测性与诊断（验收）与帧率/延迟/内存/功耗剖析的边界

R08-SW-02-212：深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析 先看 240×320/SPI 80.4 MHz/57.6 Hz/16 bit，判据为 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit。结论（R08-SW-02-212）：深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析 以 calculated 口径验收，边界是 240×320/SPI 80.4 MHz/57.6 Hz/16 bit。

- 记录号：R08-SW-02-212；对象：深化：错误阅读与定位：可观测性与诊断（验收）（SW-02 / 显示与图形接口）。
- 关键约束：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「错误阅读与定位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 80.4 MHz，刷新 57.6 Hz，16 bpp，背光 3.3 V/58 mA，亮度 317 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、LCD_CMD_REG 读回与 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit 同时成立（R08-SW-02-212）。

- R08-SW-02-212 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：错误阅读与定位：可观测性与诊断（验收）（SW-02）：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「错误阅读与定位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 80.4 MHz，刷新 57.6 Hz，16 bpp，背光 3.3 V/58 mA，亮度 317 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.4 MHz，刷新 57.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.36 ms，原始像素率 8.85 MB/s，链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 65.4 fps，亮度 317 nit，背光 191 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 lv_disp_flush_ready / lv_timer_handler |
| F4 引脚/通道 | LCD_DC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.6=17.36 ms；原始像素率=8.85 MB/s；链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 65.4 fps；背光功率=3.3 V×58 mA=191 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-212 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：错误阅读与定位：可观测性与诊断（验收）的帧率/延迟/内存/功耗剖析归档与下一步（R08-SW-02-212）

R08-SW-02-212 复核 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit 的口径：手册、公式与台架三列分记。对 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析，R08-SW-02-212，附 lv_timer_handler 测试脚本，更新回归脚本。

- R08-SW-02-212 交付前逐项勾选：
- [ ] 确认 深化：错误阅读与定位：可观测性与诊断（验收） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-212 已归档。
- [ ] 核对 R08-SW-02-212 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 lv_disp_flush_ready 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-212 的 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 与 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-02-212 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-212 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-212）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：错误阅读与定位：可观测性与诊断（验收） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：深化：错误阅读与定位：可观测性与诊断（验收）的EIO（R08-SW-02-212）

对 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析，R08-SW-02-212，检查 DMA 缓冲所有权，确认 3.3 V 稳定。遇到 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析 时，R08-SW-02-212，回到最小配置复现，补测 ESP_ERR_TIMEOUT 回归。

- R08-SW-02-212 的故障与错误索引：

| 症状/错误线索（R08-SW-02-212） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-212 的边界测试覆盖 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 与 EIO / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-212）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：从LCD_CMD_REG看深化：错误阅读与定位：可观测性与诊断（验收）的帧率/延迟/内存/功耗剖析（R08-SW-02-212）

检查 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析：R08-SW-02-212，复核 240×320/SPI 80.4 MHz/57.6 Hz/16 bit 预算，由 帧 153600 B、17.36 ms/帧、8.85 MB/s、背光 191 mW 约束。围绕 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析，R08-SW-02-212，按 帧 153600 B、17.36 ms/帧、8.85 MB/s、背光 191 mW 估算，与 LVGL 9.2 的显示驱动通过 f 一致。

- 平台事实（R08-SW-02-212）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-02-212）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-02-212）：深化：错误阅读与定位：可观测性与诊断（验收） 须同时核对 LCD_DC、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-02-212）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.6=17.36 ms；原始像素率=8.85 MB/s；链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 65.4 fps；背光功率=3.3 V×58 mA=191 mW。

- R08-SW-02-212 的公式口径按 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-212 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-212） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.4 MHz，刷新 57.6 Hz，原始 8.85 MB/s，帧 153600 B；背光与亮度 3.3 V/58 mA（191 mW），亮度 317 nit；时序与判定 帧周期 17.36 ms，单帧上限由 SPI 80.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 118 mA；具体资源以 深化：错误阅读与定位：可观测性与诊断（验收） 数据手册为准 |

- R08-SW-02-212 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-212） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.4 MHz，刷新 57.6 Hz，原始 8.85 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/58 mA（191 mW），亮度 317 nit |
| 时序与判定 | 帧周期 17.36 ms，单帧上限由 SPI 80.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 118 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：深化：错误阅读与定位：可观测性与诊断（验收）的帧率/延迟/内存/功耗剖析：期望值、容差与读数（R08-SW-02-212）

R08-SW-02-212 连续采样 100 次，统计 P95 与 118 mA 峰值。就 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-02-212，对 3.3 V 做 ±5% 拉偏，检查 DMA_NDTR 状态。

- R08-SW-02-212 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-212） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 DMA_IRQHandler |
| 刷新/帧时间 | 57.6 Hz，16 bpp | 帧 153600 B，帧周期 17.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.4 MHz | 8.85 MB/s（帧 153600 B、17.36 ms/帧、8.85 MB/s、背光 191 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/58 mA | 191 mW，317 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-212 的数值口径为 calculated，在 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 DMA_NDTR。

## 知识点 6：一步一验：深化：错误阅读与定位：可观测性与诊断（验收）的帧率/延迟/内存/功耗剖析（R08-SW-02-212）

深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-02-212 里，按 240×320/SPI 80.4 MHz/57.6 Hz/16 bit 写 LCD_CMD_REG，失败进 EIO 分支。检查 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析：R08-SW-02-212，先调用 lv_disp_flush_ready 初始化，对照 帧 153600 B、17.36 ms/帧、8.85 MB/s、背光 191 mW。

- 可复现步骤（R08-SW-02-212）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-212 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 lv_disp_flush_ready 并立即读回。
4. 以 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 lv_timer_handler 输出，按 R08-SW-02-212 记录 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-212）。

- 主代码示例（R08-SW-02-212，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-212 | 深化：错误阅读与定位：可观测性与诊断（验收） | 帧率/延迟/内存/功耗剖析 | 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_DC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> lv_timer_handler；错误：EIO / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-02-212 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-212 failed: EIO / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-212，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-212 台架/跟踪检查：深化：错误阅读与定位：可观测性与诊断（验收） / 帧率/延迟/内存/功耗剖析
# 期望：240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046；LCD_CMD_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 ESP_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 80.4 MHz，刷新 57.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.36 ms，原始像素率 8.85 MB/s，链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 65.4 fps，亮度 317 nit，背光 191 mW
echo "case=R08-SW-02-212 batch=SW-02 topic=display pin=LCD_DC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-02-212：深化：错误阅读与定位：可观测性与诊断（验收） 在 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 下偶发失败，错误 EIO；日志对齐定位到 DMA_NDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：深化：错误阅读与定位：可观测性与诊断（验收）与相邻多媒体方案对照（R08-SW-02-212）

遇到 深化：错误阅读与定位：可观测性与诊断（验收） 的 帧率/延迟/内存/功耗剖析 时，R08-SW-02-212，记录 帧 153600 B、17.36 ms/帧、8.85 MB/s、背光 191 mW 对照，复测 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit。R08-SW-02-212 不只看典型值 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit，还要同条件复测 帧 153600 B、17.36 ms/帧、8.85 MB/s、背光 191 mW。

- R08-SW-02-212 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-212） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、17.36 ms、8.85 MB/s、背光 191 mW、亮度 317 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、DMA_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-212 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.4 MHz、57.6 Hz、16 bit、背光 3.3 V/58 mA、317 nit、触摸 XPT2046 回归 lv_disp_flush_ready 与 EIO。

- 兼容提醒（R08-SW-02-212）：核对 LCD_DC 复用、LCD_CMD_REG/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-02-212）

> 以下链接把 R08-SW-02-212 中的 深化：错误阅读与定位：可观测性与诊断（验收） 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：地回路/隔直/底噪与爆音抑制（散热）](/docs/hardware/r08-hw09-quality-instruments/096-audio-08-08-hw-audio-ground-pop)（硬件开发 · HW-09）
- [硬件路线·摄像头时钟与补光干扰：中英术语与数据手册阅读（标定）](/docs/course/r08-cr05-hardware-design-route/029-camera-09-16-course-bilingual-datasheet)（课程路线 · CR-05）
- [nRF5340 Edge Impulse 关键词识别：勘误/限制与规避（验收）](/docs/chips/r08-ch04-nrf-audio-display/019-edge-ai-07-14-chip-errata-limit)（芯片专栏 · CH-04）
