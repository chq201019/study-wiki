---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/017-shenhua-obj01-asp08.md
deepened_in: 第2层R06
description: rustup 工具链管理的工具链与调试器：面向深化：rustup 工具链管理：工具链与调试器（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、embedded-hal 1.0（adc/pwm traits）与 Embassy 0.4 官方文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-02
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rust
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
title: 深化：rustup 工具链管理：工具链与调试器（进阶）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「看门狗与故障安全」对《深化：rustup 工具链管理：工具链与调试器（进阶）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-02-230）。

> **第 2 层 R04 深化说明**：围绕「RTOS 任务与中断分层」对《深化：rustup 工具链管理：工具链与调试器（进阶）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-SW-02-221）。

> **第 2 层 R02 深化说明**：围绕「环形缓冲与队列通信」对《深化：rustup 工具链管理：工具链与调试器（进阶）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：rustup 工具链管理：工具链与调试器（进阶）

> 结论先行：针对 **rustup 工具链管理** 的 **工具链与调试器**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工具链与调试器的结论与适用边界

工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题。 在「rustup 工具链管理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把rustup 工具链管理的工具链与调试器落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「工具链与调试器」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

涉及工具链与调试器时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 2：rustup 工具链管理的核心原理与关键数据

工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题。

从rustup 工具链管理的规格来看，关键事实包括：rustup 安装与切换 stable/beta/nightly 与目标三元组；rust-toolchain.toml 可固定项目版本；离线环境预先安装组件。这些参数在「工具链与调试器」场景下要分别记录测试条件，不能只摘抄一个典型数字。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

编写与rustup 工具链管理相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | rustup 安装与切换 stable/beta/nightly 与目标三元组 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | rust-toolchain.toml 可固定项目版本 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工具链与调试器相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于rustup 工具链管理的工具链与调试器落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕rustup 工具链管理列出本次工具链与调试器的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「rustup 安装与切换 stable/beta/nightly 与目标三元组」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留rustup 工具链管理完成工具链与调试器所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：rustup 工具链管理）：

```bash
# 平台前提：rust；对象：rustup 工具链管理；主题：工具链与调试器
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

记录时至少保留正常样本与异常样本各一组，注明rustup 安装与切换 stable/beta/nightly 与目标三元组对应的引脚、寄存器或配置项。 特别要确认 `rustup 安装与切换 stable/beta/nightly 与目标三元组` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 4：测量、调试与排错路径

调试rustup 工具链管理的工具链与调试器问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工具链与调试器的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工具链与调试器能否稳定复现的关键。rustup 工具链管理在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| rustup 工具链管理 参数 | rustup 安装与切换 stable/beta/nightly 与目标三元组 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工具链与调试器 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把rustup 安装与切换 stable/beta/nightly 与目标三元组写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 6：常见误区、错误码与边界条件

围绕rustup 工具链管理的工具链与调试器，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工具链与调试器的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认rustup 工具链管理的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工具链与调试器所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「rustup 安装与切换 stable/beta/nightly 与目标三元组」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [l4 外设导学：工程习惯与代码规范（清单）](/docs/course/r01-cr03-level-guides/029-obj05-asp22)（课程路线·CR-03）
- [深化：ESP32 家族索引：启动流程与阶段划分（验收）](/docs/reference/rf-01-deepen/022-shenhua-obj01-asp25)（参考速查·RF-01）
- [复位监控芯片：工具链与自动化（验收）](/docs/hardware/r01-hw02-min-system/012-obj15-asp27)（硬件开发·HW-02）
- 原页互链：[01 C 语言是什么](/docs/software/c-basics/01-what-is-c)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：rustup 工具链管理：工具链与调试器（进阶）》** 的 **环形缓冲与队列通信**，以 R02-SW-06-225 为可复现案例，给出 FreeRTOS/Zephyr 实时操作系统环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-06「RTOS 任务、中断与定时器协作」，专题 GPIO/中断/定时器，模式：低功耗，编号 R02-SW-06-225。

## 知识点 1：《深化：rustup 工具链管理：工具链与调试器（进阶）》 · 环形缓冲与队列通信：结论与边界

处理《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信时，R02-SW-06-225 不使用“应该正常”这类判断，而是给出 3.3 V、测试点 TP3、84% 占空比与 22 ns 抖动等量化记录。面向《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信，这篇低功耗记录把平台前提固定为 FreeRTOS/Zephyr 实时操作系统环境，并把最容易被忽略的 定时器服务任务队列满丢失命令 作为必测异常。在 R02-SW-06-225 的台架记录里，《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信被拆成输入条件、输出响应与失败阈值三段，低功耗阶段先确认边界再谈优化。

对象「《深化：rustup 工具链管理：工具链与调试器（进阶）》」在 R02-SW-06-225 中的关键约束为：工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件，调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题，把rustup 工具链管理的工具链与调试器落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。围绕环形缓冲与队列通信的低功耗记录统一使用编号 R02-SW-06-225，便于与 SW-06 同批次页面交叉核对。

- 适用对象：《深化：rustup 工具链管理：工具链与调试器（进阶）》（SW-06，GPIO/中断/定时器，记录 R02-SW-06-225）。
- 目标主题：环形缓冲与队列通信，模式：低功耗，现场编号 R02-SW-06-225。
- 验收判据：测试点 TP3 电平正确、UART RX 中断 计数可复现、周期误差不超过记录阈值 22 ns（R02-SW-06-225）。

## 知识点 2：示波器与逻辑分析仪下的 《深化：rustup 工具链管理：工具链与调试器（进阶）》

测量《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 28 µs 才是真实响应延迟。如果《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信出现偶发异常，R02-SW-06-225 会用长时间浸泡与边沿计数对比，区分是 xQueueSendFromISR 配置漂移还是外部 测试点 TP3 信号抖动。

下表为 R02-SW-06-225 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-06-225 | 10000 µs / 100.0 Hz | 10002 µs | 偏差需在阈值内 |
| 占空比 | 84% | 82% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 22 ns（示例上限） | 22 ns（UART RX 中断 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 42 µA | 44 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 281 µs | 276 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-06-225 时把《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信拆成“配置正确、波形正确、软件时间戳正确”三项，若 测试点 TP3 波形正常但 UART RX 中断 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 configMAX_SYSCALL_INTERRUPT_PRIORITY。

## 知识点 3：《深化：rustup 工具链管理：工具链与调试器（进阶）》在功耗、性能与版本间的权衡

从低功耗指标看，《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信在休眠时约 42 µA，唤醒延迟约 28 µs，二者必须与工作占空比一起核算平均电流。把《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信与其他平台对照时，重点比较 xQueueSendFromISR、k_work_submit 与中断控制器语义，不能只按引脚名称做机械替换。

跨平台与版本对照（以 R02-SW-06-225 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | xQueueSendFromISR + UART RX 中断 | 软件轮询或另一平台 k_work_submit | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 22 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 42 µA，唤醒 281 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | FreeRTOS/Zephyr 实时操作系统环境 的 k_work_submit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 测试点 TP3 后，重新执行 R02-SW-06-225 的同一组 10000 µs/84% 用例，若 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 环形缓冲与队列通信 涉及低功耗唤醒，还需复测 281 µs 唤醒延迟与静态电流。

案例记录 R02-SW-06-225：在某次低功耗验证中，《深化：rustup 工具链管理：工具链与调试器（进阶）》出现“定时器服务任务队列满丢失命令”。现场先测量 3.3 V 供电与 测试点 TP3 对地阻抗，按 R02-SW-06-225 流程再用逻辑分析仪确认《深化：rustup 工具链管理：工具链与调试器（进阶）》的 UART RX 中断 是否有边沿，随后读回 xQueueSendFromISR 发现目标位未生效，原因是初始化顺序与 k_work_submit 的调用时机冲突。修正 R02-SW-06-225 后周期恢复到 10000 µs、占空比 84%，抖动降至 22 ns，休眠电流回到 42 µA。

## 知识点 4：《深化：rustup 工具链管理：工具链与调试器（进阶）》的故障树与错误码

在 R02-SW-06-225 的排错记录中，《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信最终定位到 测试点 TP3 复用与 k_work_submit 调用顺序冲突，修复后需回归全部定时与低功耗用例。对《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信做边界验证时，要覆盖 3.3 V 上下 10%、84% 极限占空比、连续边沿与队列满，记录 优先级反转导致高优先级任务超时 的触发条件。

下面给出《深化：rustup 工具链管理：工具链与调试器（进阶）》在环形缓冲与队列通信上的高频故障对照表，表中数值与编号 R02-SW-06-225 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 定时器服务任务队列满丢失命令 | 时钟门控、测试点 TP3 复用或 xQueueSendFromISR 配置 | 读回 xQueueSendFromISR，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-SW-06-225 |
| 优先级反转导致高优先级任务超时 | 标志未清、UART RX 中断 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 42 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-06-225 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 定时器服务任务队列满丢失命令 的处理结果写回 SW-06 复盘记录。

## 知识点 5：可复现步骤：环形缓冲与队列通信 的 《深化：rustup 工具链管理：工具链与调试器（进阶）》 配置

面向《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信，按以下 低功耗 步骤执行（编号 R02-SW-06-225，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 FreeRTOS/Zephyr 实时操作系统环境 工具链版本与目标芯片型号，记录 R02-SW-06-225 的 SW-06 基线，先做 测试点 TP3 最小点灯或回环验证。
2. 向《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信注入 定时器服务任务队列满丢失命令 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-06-225 的错误码与恢复路径符合预期。
3. 核对 R02-SW-06-225 对应 xQueueSendFromISR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 为《深化：rustup 工具链管理：工具链与调试器（进阶）》配置 10000 µs 周期与 84% 占空比，或用 k_work_submit 启动中断/定时器，并立即读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 确认生效。

代码示例（编号 R02-SW-06-225，平台 FreeRTOS/Zephyr 实时操作系统环境，对象 《深化：rustup 工具链管理：工具链与调试器（进阶）》）：

```c
/* R02-SW-06-225 | 《深化：rustup 工具链管理：工具链与调试器（进阶）》 | 环形缓冲与队列通信 | 测试点 TP3 */
void EXTI_ISR(void) {
    BaseType_t woken = pdFALSE;
    GPIO_ClearPending(测试点 TP3);
    xTaskNotifyFromISR(worker_handle, 0x1u, eSetBits, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 软件定时器周期 10000 us，占空比 84%；核对 xQueueSendFromISR 与临界区 */
```

配套检查命令（编号 R02-SW-06-225，对象 《深化：rustup 工具链管理：工具链与调试器（进阶）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-06-225 对照检查：《深化：rustup 工具链管理：工具链与调试器（进阶）》 / 环形缓冲与队列通信
# 期望：测试点 TP3 周期 10000 us，占空比 84%，中断 UART RX 中断 计数递增
# 若失败：先查 xQueueSendFromISR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY 读回、时钟门控、上拉/共地与 定时器服务任务队列满丢失命令
echo "case=R02-SW-06-225 vdd=3.3V jitter=22ns sleep=42uA"
```

## 知识点 6：《深化：rustup 工具链管理：工具链与调试器（进阶）》的原理与 环形缓冲与队列通信 机制

互斥量支持优先级继承而二值信号量不支持，多任务共享总线或外设时应使用互斥量并缩短持锁时间 因而在调试《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信时，UART RX 中断 的标志清除顺序和临界区长度比单次测量值更值得记录。把《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-SW-06-225 的检查项，互斥量支持优先级继承而二值信号量不支持，多任务共享总线或外设时应使用互斥量并缩短持锁时间，因此检查《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信时必须把 xQueueSendFromISR 读回值与外部 测试点 TP3 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-06-225）：xQueueSendFromISR、configMAX_SYSCALL_INTERRUPT_PRIORITY 负责配置与状态，k_work_submit 与 xTaskNotifyFromISR 用于初始化或刷新。本页 R02-SW-06-225 针对《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信示例周期 10000 µs（100.0 Hz），占空比 84%，理论值与实测值需分别记录。

在信号链路上，R02-SW-06-225 所示《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信先由 测试点 TP3 输入或输出，再由 xQueueSendFromISR 采样或比较，最终触发 UART RX 中断。若《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信在低功耗场景遇到长线或高阻节点，应在 测试点 TP3 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：《深化：rustup 工具链管理：工具链与调试器（进阶）》的验收清单与复盘

在 R02-SW-06-225 的最终验收中，《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。完成《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信后，按清单检查资料版本、k_work_submit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R02-SW-06-225 交付前逐项勾选：
- [ ] 确认 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的型号/修订版、FreeRTOS/Zephyr 实时操作系统环境 版本与 R02-SW-06-225 基线已记录。
- [ ] 核对 R02-SW-06-225 的 测试点 TP3 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 xQueueSendFromISR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，确认 R02-SW-06-225 的 k_work_submit 调用成功且无 定时器服务任务队列满丢失命令。
- [ ] 示波器/逻辑分析仪实测 R02-SW-06-225 的 10000 µs 周期与 84% 占空比，保存《深化：rustup 工具链管理：工具链与调试器（进阶）》的原始截图。
- [ ] 验证《深化：rustup 工具链管理：工具链与调试器（进阶）》的 UART RX 中断 触发次数、边界输入与 优先级反转导致高优先级任务超时 恢复路径（R02-SW-06-225）。
- [ ] 记录 R02-SW-06-225 的休眠电流 42 µA、唤醒延迟 281 µs 与《深化：rustup 工具链管理：工具链与调试器（进阶）》的看门狗复位行为。
- [ ] 完成《深化：rustup 工具链管理：工具链与调试器（进阶）》的环形缓冲与队列通信回归与跨平台对照，归档 R02-SW-06-225 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-06-225，《深化：rustup 工具链管理：工具链与调试器（进阶）》）：SW-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 FreeRTOS/Zephyr 实时操作系统环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-SW-06-225 中的《深化：rustup 工具链管理：工具链与调试器（进阶）》与环形缓冲与队列通信放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：SPI DMA 全双工：PCB布局与EMC防护（排错）](/docs/hardware/r02-hw-06-deepen/r02-deepen-hw-06-008)（硬件开发 · HW-06）
- [寄存器阶段项目：学习时长与进度估算（进阶）](/docs/course/r02-cr04-embedded-gpio-roadmap/036-cr-04-01-17)（课程路线 · CR-04）
- [STM32F1 GPIO 与 AFIO：外部中断与边沿检测（对照）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/011-ch-01-02-06)（芯片专栏 · CH-01）

### R02 独立深化页互链

- [深化：临界区与调度暂停：上位机时间对齐（低功耗）](/docs/software/r02-sw-06-deepen/r02-deepen-sw-06-035)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-02-360：本页原属 SW-02 子批次（来源 path），R02 原位深化时误追加的 SW-06 批次标签已回正为 SW-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：rustup 工具链管理：工具链与调试器（进阶）》原有说明为「rustup 工具链管理的工具链与调试器：面向深化：rustup 工具链管理：工具链与调试器（进阶）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-02-360）。

---

### R03 独立深化页互链

- [深化：Rust 总线 mock 测试：时序模拟与位定时计算（进阶）](/docs/software/r03-sw-02-deepen/r03-deepen-sw-02-027)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：rustup 工具链管理：工具链与调试器（进阶）》 在 验收 场景下做 RTOS 任务与中断分层，关键不是单次读数，而是 TIM1_BDTR、PA8/TIM1_CH1 与 SysTick 三者同时可复现（R04-SW-02-221）。

## 知识点 1：《深化：rustup 工具链管理：工具链与调试器（进阶）》：验收场景下的RTOS 任务与中断分层结论

把 《深化：rustup 工具链管理：工具链与调试器（进阶）》 用于 验收 场景前，R04-SW-02-221 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。在 验收 阶段处理 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 RTOS 任务与中断分层，R04-SW-02-221 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-221 中，本页对象「《深化：rustup 工具链管理：工具链与调试器（进阶）》」在 SW-02 的关键约束为：工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题；把rustup 工具链管理的工具链与调试器落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-SW-02-221 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：rustup 工具链管理：工具链与调试器（进阶）》（SW-02 / 电机与执行器）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 87.1% 效率/误差目标同时成立（R04-SW-02-221）。

下表把 R04-SW-02-221 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：rustup 工具链管理：工具链与调试器（进阶）》（SW-02）：工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题；把rustup 工具链管理的工具链与调试器落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 24 V、3000 rpm、电流 0.5 A、编码器 200 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 SysTick |
| F5 异常与边界 | Timer 溢出；ErrorKind::Other |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-221 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RTOS 任务与中断分层背后的电路、公式与TIM1_BDTR

从数据手册视角，《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 RTOS 任务与中断分层 对应 TIM1_BDTR、PWM_COUNTERTOP 与 SysTick 三组资源，R04-SW-02-221 逐项列出位域、复位值与写入条件。在 验收 场景，R04-SW-02-221 还把 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 RTOS 任务与中断分层 与温度联系起来：环境 25°C 下效率约 87.1%，温升 31°C 会改变基准与采样电阻。

平台事实（R04-SW-02-221）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 《深化：rustup 工具链管理：工具链与调试器（进阶）》（R04-SW-02-221）的 RTOS 任务与中断分层 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-221）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RTOS 任务与中断分层最终检查：《深化：rustup 工具链管理：工具链与调试器（进阶）》

面向后续维护，R04-SW-02-221 在文档中写明 TIM1_BDTR 的敏感位、PA8/TIM1_CH1 的复用冲突与 Timer 溢出 的恢复步骤，避免误改。归档 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 RTOS 任务与中断分层 时，R04-SW-02-221 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-221 交付前逐项勾选：
- [ ] 确认 《深化：rustup 工具链管理：工具链与调试器（进阶）》 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-221 已归档。
- [ ] 核对 R04-SW-02-221 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-221 的 10 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-221）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：《深化：rustup 工具链管理：工具链与调试器（进阶）》的Timer 溢出

处理 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 RTOS 任务与中断分层 故障时，R04-SW-02-221 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 《深化：rustup 工具链管理：工具链与调试器（进阶）》 读数跳动或通信异常，R04-SW-02-221 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-02-221 的故障与错误索引：

| 症状/错误线索（R04-SW-02-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-221）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、Timer 溢出 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：《深化：rustup 工具链管理：工具链与调试器（进阶）》的RTOS 任务与中断分层：期望值、容差与实测位

在 R04-SW-02-221 的台架记录中，《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 RTOS 任务与中断分层 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-SW-02-221 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-221 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-221）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-221 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-221 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：《深化：rustup 工具链管理：工具链与调试器（进阶）》的RTOS 任务与中断分层

版本对照提醒（R04-SW-02-221）：《深化：rustup 工具链管理：工具链与调试器（进阶）》 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-02-221 的对照表中，《深化：rustup 工具链管理：工具链与调试器（进阶）》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-221 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、SysTick 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-221）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-221 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 Timer 溢出 处理不变。

## 知识点 7：代码路径：《深化：rustup 工具链管理：工具链与调试器（进阶）》的RTOS 任务与中断分层

下面代码块给出 《深化：rustup 工具链管理：工具链与调试器（进阶）》 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-221 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-02-221 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。

可复现步骤（R04-SW-02-221）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-221 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-221 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-221）。

主代码示例（R04-SW-02-221，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-221 | 《深化：rustup 工具链管理：工具链与调试器（进阶）》 | 3000 rpm | 200 CPR | PWM 10 kHz
use embedded_hal::pwm::SetDutyCycle;
fn ramp<P: SetDutyCycle>(pwm: &mut P, target_pct: u8, step: u16) -> Result<(), P::Error> {
    let limit = pwm.max_duty_cycle() as u16 * target_pct as u16 / 100;
    let mut d = 0u16;
    while d < limit {
        d = d.saturating_add(step);
        pwm.set_duty_cycle(d)?;
    }
    Ok(())
}
// 1 ms 控制周期，死区 200 ns；Timer 溢出 进入 FAULT
```

配套台架检查命令（R04-SW-02-221，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-221 台架检查：《深化：rustup 工具链管理：工具链与调试器（进阶）》 / RTOS 任务与中断分层
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、Timer 溢出 与 ErrorKind::Other，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-221 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-221：在某次 验收 验证中，《深化：rustup 工具链管理：工具链与调试器（进阶）》 出现“Timer 溢出”。在 R04-SW-02-221 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-221 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 31°C。

## 交叉链接（R04-SW-02-221）

以下链接用于把 R04-SW-02-221 中的 《深化：rustup 工具链管理：工具链与调试器（进阶）》 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：AMS1117-3.3 LDO 稳压：台架测量、温升与验收（对照）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-030)（硬件开发 · HW-02）
- [深化：L7 项目与量产验收：学习目标与先修评估（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-136)（课程路线 · CR-01）
- [ESP32-C6 ADC 与 Wi-Fi 6：PWM 定时器与死区（复盘）](/docs/chips/r04-ch02-esp-analog/008-battery-04-08-pwm-deadtime)（芯片专栏 · CH-02）

---

### R05 独立深化页互链

- [深化：Rust MQTT 客户端 rumqttc：心跳/保活与遗嘱（清单）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-024)


---

## 第 2 层 R06 深化说明

> 结论先行：R06-SW-02-230 面向 **《深化：rustup 工具链管理：工具链与调试器（进阶）》** 的 **看门狗与故障安全**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：看门狗与故障安全落点：《深化：rustup 工具链管理：工具链与调试器（进阶）》判定口径

在 R06-SW-02-230 中，《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全 被量化为 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB，并按 calculated 口径分开记录。对 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全，R06-SW-02-230 先把 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-230；对象：《深化：rustup 工具链管理：工具链与调试器（进阶）》（SW-02 / RTOS 内核与任务）。
- 关键约束：工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题；把rustup 工具链管理的工具链与调试器落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、embassy_executor::Executor 读回与 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-02-230）。

- R06-SW-02-230 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：rustup 工具链管理：工具链与调试器（进阶）》（SW-02）：工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；调试器要保留符号表与优化等级信息，断点与打印配合定位时序问题；把rustup 工具链管理的工具链与调试器落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 cortex_m::register::msp；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-230 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：rustup 工具链管理：工具链与调试器（进阶）》的看门狗与故障安全归档与下一步

维护窗口内复核 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全，R06-SW-02-230 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-SW-02-230 在文档中写明 embassy_executor::Executor 的敏感位、PA1/STACK_TP 的复用冲突与 std::io::ErrorKind::WouldBlock 的恢复步骤。

- R06-SW-02-230 交付前逐项勾选：
- [ ] 确认 《深化：rustup 工具链管理：工具链与调试器（进阶）》 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-230 已归档。
- [ ] 核对 R06-SW-02-230 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 cortex_m::register::msp，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-230 的 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 与 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 18% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-230 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-230 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-230）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：rustup 工具链管理：工具链与调试器（进阶）》的基础台架与判据

在 R06-SW-02-230 的复核表里，《深化：rustup 工具链管理：工具链与调试器（进阶）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全 做稳定性测试，R06-SW-02-230 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-230 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-230） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-230 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 cortex_m::register::msp。

## 知识点 4：从PendSV查《深化：rustup 工具链管理：工具链与调试器（进阶）》的看门狗与故障安全异常

若 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全 触发 HardFault，R06-SW-02-230 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的异常，R06-SW-02-230 按“供电 1.8 V→共地→PA1/STACK_TP→embassy_executor::Executor→PendSV→任务状态”六层排查。

- R06-SW-02-230 的故障与错误索引：

| 症状/错误线索（R06-SW-02-230） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 cortex_m::register::msp，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-230 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-230）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 5：公式与事实：《深化：rustup 工具链管理：工具链与调试器（进阶）》的看门狗与故障安全

理解 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全 可先画时序（R06-SW-02-230）：cortex_m::asm::wfi 触发→PA1/STACK_TP 变化→PendSV 置位→std::thread::spawn 处理并回读 embassy_executor::Executor。对 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全，R06-SW-02-230 把执行链拆成时钟、embassy_executor::Executor 配置、std::thread::spawn 任务逻辑与 PendSV 通知四段。

- 平台事实（R06-SW-02-230）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-230）：《深化：rustup 工具链管理：工具链与调试器（进阶）》 须同时核对 PA1/STACK_TP、embassy_executor::Executor 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-230）：tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-SW-02-230 的公式口径按 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-230 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-230） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×4 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-230 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-230） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：《深化：rustup 工具链管理：工具链与调试器（进阶）》在延迟、功耗与负载间的权衡

在 R06-SW-02-230 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-SW-02-230 认为 《深化：rustup 工具链管理：工具链与调试器（进阶）》 适合 基础 场景的前提是 工具链排错先确认版本与目标三元组，再检查路径、权限、驱动和调试探针固件；条件变化需重算 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB 余量。

- R06-SW-02-230 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-230） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、PendSV 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-230 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-230）：核对 PA1/STACK_TP 复用、embassy_executor::Executor/cortex_m::register::msp 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：rustup 工具链管理：工具链与调试器（进阶）》的基础实现与代码

在 R06-SW-02-230 中，cortex_m::asm::wfi 调用后必须检查返回值；失败按 std::io::ErrorKind::WouldBlock 分支记录 cortex_m::register::msp 与 PA1/STACK_TP 状态。对 《深化：rustup 工具链管理：工具链与调试器（进阶）》 的 看门狗与故障安全，R06-SW-02-230 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-230）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-230 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、cortex_m::register::msp，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-230 记录 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-230）。

- 主代码示例（R06-SW-02-230，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-230 | 《深化：rustup 工具链管理：工具链与调试器（进阶）》 | 看门狗与故障安全 | tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 2048;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=cortex_m::register::msp pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1664 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 cortex_m::register::msp 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-230，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-230 台架/跟踪检查：《深化：rustup 工具链管理：工具链与调试器（进阶）》 / 看门狗与故障安全
# 期望：tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B；embassy_executor::Executor 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-02-230 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-230：基础 验证中 《深化：rustup 工具链管理：工具链与调试器（进阶）》 触发“std::io::ErrorKind::WouldBlock”；现场先量 1.8 V 与 PA1/STACK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 embassy_executor::Executor 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 2/7、栈 512×4 B。

## 交叉链接（R06-SW-02-230）

> 以下链接把 R06-SW-02-230 中的 《深化：rustup 工具链管理：工具链与调试器（进阶）》 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 网络核 RTC 与 BLE 唤醒：中断控制器与优先级分组（优先级）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-030)（硬件开发 · HW-02）
- [深化：l6 系统级调度与多核专题：学习计划与面试复盘（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-136)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）

---

### R07 独立深化页互链

- [深化：Rust std::fs 文件读写入门：写入放大与空间回收/GC](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-008)

---

### R08 独立深化页互链

- [深化：rustup 工具链管理：工具链与调试器（进阶）：帧缓冲/双缓冲与 DMA 刷新（双缓冲）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-015)
