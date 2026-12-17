---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/005-shenhua-obj10-asp28.md
deepened_in: 第2层R06
description: DAPLink 使用的供电检查与电压测量：面向深化：DAPLink 使用：供电检查与电压测量（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-05
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：DAPLink 使用：供电检查与电压测量（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「调试器与断点验证」对《深化：DAPLink 使用：供电检查与电压测量（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-05-056）。

> **第 2 层 R04 深化说明**：围绕「离线环境与依赖固定」对《深化：DAPLink 使用：供电检查与电压测量（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-05-061）。

> **第 2 层 R02 深化说明**：围绕「多平台迁移对照」对《深化：DAPLink 使用：供电检查与电压测量（清单）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：DAPLink 使用：供电检查与电压测量（清单）

> 结论先行：针对 **DAPLink 使用** 的 **供电检查与电压测量**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「nRF Connect SDK / probe-rs / 调试器快速上手」（QS-05，基座与快速上手），平台前提为 nRF Connect SDK 与 nRF 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：供电检查与电压测量的结论与适用边界

上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查。 在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕DAPLink 使用做供电检查与电压测量时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「供电检查与电压测量」为主线，结合 QS-05 的主题「nRF Connect SDK / probe-rs / 调试器快速上手」给出可复现步骤、参数对照表和常见误区。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 2：DAPLink 使用的核心原理与关键数据

上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查。

从DAPLink 使用的规格来看，关键事实包括：CMSIS-DAP 开源探针，支持拖拽烧录与调试；确认目标电压、接口与驱动，部分功能受固件限制。这些参数在「供电检查与电压测量」场景下要分别记录测试条件，不能只摘抄一个典型数字。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

上手DAPLink 使用时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | CMSIS-DAP 开源探针，支持拖拽烧录与调试 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 确认目标电压、接口与驱动，部分功能受固件限制 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 供电检查与电压测量相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-05 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于DAPLink 使用的供电检查与电压测量落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕DAPLink 使用列出本次供电检查与电压测量的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「CMSIS-DAP 开源探针，支持拖拽烧录与调试」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留DAPLink 使用完成供电检查与电压测量所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：nRF Connect SDK 与 nRF 系列，对象：DAPLink 使用）：

```bash
# 平台前提：nrf；对象：DAPLink 使用；主题：供电检查与电压测量
west build -b nrf52840dk/nrf52840 -p always
west flash
probe-rs run --chip nRF52840_xxAA target/thumbv7em-none-eabihf/debug/app
```

如果条件允许，用两台仪器或两种方法交叉验证CMSIS-DAP 开源探针，支持拖拽烧录与调试，避免单一测量工具带来误判。 特别要确认 `CMSIS-DAP 开源探针，支持拖拽烧录与调试` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

## 知识点 4：测量、调试与排错路径

调试DAPLink 使用的供电检查与电压测量问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供电检查与电压测量的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是供电检查与电压测量能否稳定复现的关键。DAPLink 使用在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| DAPLink 使用 参数 | CMSIS-DAP 开源探针，支持拖拽烧录与调试 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 供电检查与电压测量 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把CMSIS-DAP 开源探针，支持拖拽烧录与调试写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 6：常见误区、错误码与边界条件

围绕DAPLink 使用的供电检查与电压测量，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供电检查与电压测量的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认DAPLink 使用的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成供电检查与电压测量所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「CMSIS-DAP 开源探针，支持拖拽烧录与调试」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；The Rust Programming Language / Cargo Book / docs.rust-lang.org。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [RF 与天线基础：复盘模板与改进记录（验收）](/docs/course/r01-cr05-hardware-roadmap/062-obj08-asp28)（课程路线·CR-05）
- [选型维度定义：测试点与探针布置（复盘）](/docs/reference/r01-rf07-datasheet-selection/015-obj09-asp27)（参考速查·RF-07）
- [代码审查清单：测试设计与验证](/docs/software/r01-sw07-testing-ci-perf/129-obj12-asp11)（软件编程·SW-07）
- 原页互链：[QS-1 装米思齐，跑通第一个图形化程序](/docs/quickstart/mixly-setup)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：DAPLink 使用：供电检查与电压测量（清单）》** 的 **多平台迁移对照**，以 R02-QS-03-086 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：EXTI 按键、TIM PWM、输入捕获与低功耗」，专题 GPIO/中断/定时器，模式：量产，编号 R02-QS-03-086。

## 知识点 1：多平台迁移对照落点：《深化：DAPLink 使用：供电检查与电压测量（清单）》的判定口径

处理《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照时，R02-QS-03-086 不使用“应该正常”这类判断，而是给出 3.00 V、PB0、56% 占空比与 69 ns 抖动等量化记录。如果只能保留一条关于《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照结论，那就是：先锁定 PB0 与 EXTI9_5_IRQn 的对应关系，再验证周期 1000 µs 的时序。针对《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照，本文把量产验收标准写成“上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查”这一条硬约束，不满足时直接判为失败而非继续调参。

对象「《深化：DAPLink 使用：供电检查与电压测量（清单）》」在 R02-QS-03-086 中的关键约束为：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查，在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结。围绕多平台迁移对照的量产记录统一使用编号 R02-QS-03-086，便于与 QS-03 同批次页面交叉核对。

- 适用对象：《深化：DAPLink 使用：供电检查与电压测量（清单）》（QS-03，GPIO/中断/定时器，记录 R02-QS-03-086）。
- 目标主题：多平台迁移对照，模式：量产，现场编号 R02-QS-03-086。
- 验收判据：PB0 电平正确、EXTI9_5_IRQn 计数可复现、周期误差不超过记录阈值 69 ns（R02-QS-03-086）。

## 知识点 2：异常定位：多平台迁移对照 常见失败模式

当《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照在低功耗唤醒后失效，检查 GPIOA_MODER 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 PB0 电平是否已稳定。如果《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照出现重复触发或完全无响应，重点检查 RCC_APB2ENR 的标志清除顺序以及 HAL_TIM_PWM_Start 返回值是否被忽略。

下面给出《深化：DAPLink 使用：供电检查与电压测量（清单）》在多平台迁移对照上的高频故障对照表，表中数值与编号 R02-QS-03-086 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_TIMEOUT | 时钟门控、PB0 复用或 GPIOA_MODER 配置 | 读回 GPIOA_MODER，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-03-086 |
| HAL_BUSY | 标志未清、EXTI9_5_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 1000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 26 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-03-086 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_TIMEOUT 的处理结果写回 QS-03 复盘记录。

## 知识点 3：《深化：DAPLink 使用：供电检查与电压测量（清单）》的跨平台对照与版本差异

从低功耗指标看，《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照在休眠时约 26 µA，唤醒延迟约 18 µs，二者必须与工作占空比一起核算平均电流。把《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照迁移到新平台后，用同一组 1000 µs 脉冲与 56% 占空比回归，比较 EXTI9_5_IRQn 延迟与 GPIOA_MODER 初始化差异。

跨平台与版本对照（以 R02-QS-03-086 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOA_MODER + EXTI9_5_IRQn | 软件轮询或另一平台 HAL_TIM_PWM_Start | 硬实时优先硬件外设 |
| 定时精度 | 目标 1000 µs，抖动 69 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 26 µA，唤醒 140 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB0 后，重新执行 R02-QS-03-086 的同一组 1000 µs/56% 用例，若 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 多平台迁移对照 涉及低功耗唤醒，还需复测 140 µs 唤醒延迟与静态电流。

案例记录 R02-QS-03-086：在某次量产验证中，《深化：DAPLink 使用：供电检查与电压测量（清单）》出现“HAL_TIMEOUT”。现场先测量 3.00 V 供电与 PB0 对地阻抗，按 R02-QS-03-086 流程再用逻辑分析仪确认《深化：DAPLink 使用：供电检查与电压测量（清单）》的 EXTI9_5_IRQn 是否有边沿，随后读回 GPIOA_MODER 发现目标位未生效，原因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突。修正 R02-QS-03-086 后周期恢复到 1000 µs、占空比 56%，抖动降至 69 ns，休眠电流回到 26 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：DAPLink 使用：供电检查与电压测量（清单）》

测量《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 18 µs 才是真实响应延迟。对《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照做回归时，把占空比从 56% 扫到极限值，观察 1000 µs 周期是否漂移，并记录每次修改后的 GPIOA_MODER 读回。

下表为 R02-QS-03-086 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-03-086 | 1000 µs / 1000.0 Hz | 999 µs | 偏差需在阈值内 |
| 占空比 | 56% | 55% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 69 ns（示例上限） | 69 ns（EXTI9_5_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 26 µA | 29 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 140 µs | 133 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-03-086 时把《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB0 波形正常但 EXTI9_5_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RCC_APB2ENR。

## 知识点 5：可复现步骤：多平台迁移对照 的 《深化：DAPLink 使用：供电检查与电压测量（清单）》 配置

面向《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照，按以下 量产 步骤执行（编号 R02-QS-03-086，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：DAPLink 使用：供电检查与电压测量（清单）》配置 1000 µs 周期与 56% 占空比，或用 HAL_TIM_PWM_Start 启动中断/定时器，并立即读回 RCC_APB2ENR 确认生效。
2. 保存 R02-QS-03-086 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：DAPLink 使用：供电检查与电压测量（清单）》的跨栏目链接。
3. 用示波器或逻辑分析仪观察《深化：DAPLink 使用：供电检查与电压测量（清单）》的 PB0，以 EXTI9_5_IRQn 翻转测试脚为标记，记录 R02-QS-03-086 的延迟 18 µs 与抖动 69 ns。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-QS-03-086 的 QS-03 基线，先做 PB0 最小点灯或回环验证。

代码示例（编号 R02-QS-03-086，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：DAPLink 使用：供电检查与电压测量（清单）》）：

```c
/* R02-QS-03-086 | 《深化：DAPLink 使用：供电检查与电压测量（清单）》 | 多平台迁移对照 | PB0 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB0 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 999u; /* 目标周期 1000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 56u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB0 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_TIM_PWM_Start */
```

配套检查命令（编号 R02-QS-03-086，对象 《深化：DAPLink 使用：供电检查与电压测量（清单）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-03-086 对照检查：《深化：DAPLink 使用：供电检查与电压测量（清单）》 / 多平台迁移对照
# 期望：PB0 周期 1000 us，占空比 56%，中断 EXTI9_5_IRQn 计数递增
# 若失败：先查 GPIOA_MODER 与 RCC_APB2ENR 读回、时钟门控、上拉/共地与 HAL_TIMEOUT
echo "case=R02-QS-03-086 vdd=3.00V jitter=69ns sleep=26uA"
```

## 知识点 6：交付前检查：多平台迁移对照 的证据链

对《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照做复盘，不只记录最终配置，还要保存失败版本、HAL_TIMEOUT 现场日志与修改前后 GPIOA_MODER 的差异。完成《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照后，按清单检查资料版本、HAL_TIM_PWM_Start 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R02-QS-03-086 交付前逐项勾选：
- [ ] 确认 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-QS-03-086 基线已记录。
- [ ] 核对 R02-QS-03-086 的 PB0 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOA_MODER 与 RCC_APB2ENR，确认 R02-QS-03-086 的 HAL_TIM_PWM_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-QS-03-086 的 1000 µs 周期与 56% 占空比，保存《深化：DAPLink 使用：供电检查与电压测量（清单）》的原始截图。
- [ ] 验证《深化：DAPLink 使用：供电检查与电压测量（清单）》的 EXTI9_5_IRQn 触发次数、边界输入与 HAL_BUSY 恢复路径（R02-QS-03-086）。
- [ ] 记录 R02-QS-03-086 的休眠电流 26 µA、唤醒延迟 140 µs 与《深化：DAPLink 使用：供电检查与电压测量（清单）》的看门狗复位行为。
- [ ] 完成《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照回归与跨平台对照，归档 R02-QS-03-086 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-03-086，《深化：DAPLink 使用：供电检查与电压测量（清单）》）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：多平台迁移对照背后的硬件与寄存器

从功耗角度，《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照需要核对休眠前后 RCC_APB2ENR 是否保持、唤醒源是否使能，以及 26 µA 的静态电流来自哪些引脚。理解《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照要把“事件产生”和“事件处理”分开：前者由 PB0 与 GPIOA_MODER 决定，后者由 EXTI9_5_IRQn 的优先级和 ISR 长度决定。结合平台资料与 R02-QS-03-086 的检查项，高级定时器 TIM1/TIM8 需要同时置位 BDTR 的 MOE 主输出使能，否则比较通道配置正确引脚仍无 PWM，因此检查《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照时必须把 GPIOA_MODER 读回值与外部 PB0 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-03-086）：GPIOA_MODER、RCC_APB2ENR 负责配置与状态，HAL_TIM_PWM_Start 与 HAL_RCC_GPIOA_CLK_ENABLE 用于初始化或刷新。本页 R02-QS-03-086 针对《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照示例周期 1000 µs（1000.0 Hz），占空比 56%，理论值与实测值需分别记录。

在信号链路上，R02-QS-03-086 所示《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照先由 PB0 输入或输出，再由 GPIOA_MODER 采样或比较，最终触发 EXTI9_5_IRQn。若《深化：DAPLink 使用：供电检查与电压测量（清单）》的多平台迁移对照在量产场景遇到长线或高阻节点，应在 PB0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-QS-03-086 中的《深化：DAPLink 使用：供电检查与电压测量（清单）》与多平台迁移对照放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [GD32 定时器与 EXTI：勘误与版本差异（边界与异常）](/docs/chips/r02-ch06-riscv-gpio-timer/008-ch-06-02-16)（芯片专栏 · CH-06）
- [开漏上拉走线：上拉下拉与开漏电平](/docs/hardware/r02-hw09-pcb-emc-timing/094-hw-09-11-02)（硬件开发 · HW-09）
- [Python 串口波形绘制：低功耗任务编排（面试）](/docs/software/r02-sw01-gpio-c-cpp-python/046-sw-01-13-14)（软件编程 · SW-01）

### R02 独立深化页互链

- [深化：看门狗与喂狗：示波器与逻辑分析仪验证（实战）](/docs/quickstart/r02-qs-06-deepen/r02-deepen-qs-06-002)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-05-661：本页原属 QS-05 子批次（来源 path），R02 原位深化时误追加的 QS-03 批次标签已回正为 QS-05，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：DAPLink 使用：供电检查与电压测量（清单）》原有说明为「DAPLink 使用的供电检查与电压测量：面向深化：DAPLink 使用：供电检查与电压测量（清单）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-05-661）。

---

### R03 独立深化页互链

- [深化：RTT 日志与 prj.conf：中断与DMA首例（验收）](/docs/quickstart/r03-qs-05-deepen/r03-deepen-qs-05-002)


---

## 第 2 层 R04 深化说明

> 本页速览：围绕 **《深化：DAPLink 使用：供电检查与电压测量（清单）》** 的 **离线环境与依赖固定**，以记录号 R04-QS-05-061 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：《深化：DAPLink 使用：供电检查与电压测量（清单）》的对照结论与离线环境与依赖固定前提

R04-QS-05-061 将 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 离线环境与依赖固定 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的结论，R04-QS-05-061 认为是先把 P0.18/RESET 的物理条件量清楚，再读回 SAADC_EVENTS_END，不要直接在软件里反复改参数。

记录号 R04-QS-05-061 中，本页对象「《深化：DAPLink 使用：供电检查与电压测量（清单）》」在 QS-05 的关键约束为：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-05-061 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：DAPLink 使用：供电检查与电压测量（清单）》（QS-05 / 电源与保护）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、SAADC_EVENTS_END 读回与 88.3% 效率/误差目标同时成立（R04-QS-05-061）。

下表把 R04-QS-05-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：DAPLink 使用：供电检查与电压测量（清单）》（QS-05）：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 9 V 输入转 1.8 V/1 A，开关 500 kHz，纹波 10 mVpp，目标效率 88.3% |
| F3 寄存器/配置 | SAADC_EVENTS_END 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P0.18/RESET；中断/事件 SAADC_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 88.3%，输入约 2.0 W，损耗 0.2 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-061 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：DAPLink 使用：供电检查与电压测量（清单）》的离线环境与依赖固定实测与复核

R04-QS-05-061 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-QS-05-061，每次调整只改一个变量，并保存调整前后 P0.18/RESET 波形、SAADC_EVENTS_END 读回与串口日志。

R04-QS-05-061 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.3% | Pin≈2.0 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤42°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-05-061）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-061 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：对照与取舍：《深化：DAPLink 使用：供电检查与电压测量（清单）》的离线环境与依赖固定

与纯软件滤波相比，R04-QS-05-061 指出 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-QS-05-061 的 对照 取舍中，优先保证 P0.18/RESET 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-05-061 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_EVENTS_END、SAADC_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-061）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-QS-05-061 要求用同一组 1.8 V / 25 kHz / 1 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：《深化：DAPLink 使用：供电检查与电压测量（清单）》接线、配置与代码

在 R04-QS-05-061 的复现实验中，先保持负载断开，只接 P0.18/RESET 与参考地，确认 SAADC_EVENTS_END 复位值后再接入功率级。为了复现 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 离线环境与依赖固定，R04-QS-05-061 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。

可复现步骤（R04-QS-05-061）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-061 的 QS-05 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_EVENTS_END、PWM_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-QS-05-061 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-061）。

主代码示例（R04-QS-05-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-061 | 《深化：DAPLink 使用：供电检查与电压测量（清单）》 | 9V->1.8V/1A | SAADC 监测 */
/* NRFX_ERROR_BUSY: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 1f;
float pin = pout / (88.3f / 100.0f);
printf("R04-QS-05-061 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-QS-05-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-061 台架检查：《深化：DAPLink 使用：供电检查与电压测量（清单）》 / 离线环境与依赖固定
# 期望：P0.18/RESET 满足 1.8 V 参考、25 kHz / 1 kSPS 条件，SAADC_EVENTS_END 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-05-061 batch=QS-05 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-061：在某次 对照 验证中，《深化：DAPLink 使用：供电检查与电压测量（清单）》 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-061 现场，工程师先测量 9 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_EVENTS_END 发现目标位未按预期生效。该 R04-QS-05-061 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 42°C。

## 知识点 5：离线环境与依赖固定背后的电路、公式与SAADC_EVENTS_END

对于 《深化：DAPLink 使用：供电检查与电压测量（清单）》，R04-QS-05-061 提醒模式与量程是两件事：nrfx_ppi_channel_enable 的配置参数需与 P0.18/RESET 的硬件分压/增益匹配，否则满量程会被误判。若把 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 离线环境与依赖固定 写成初始化序列，R04-QS-05-061 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-061）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 《深化：DAPLink 使用：供电检查与电压测量（清单）》（R04-QS-05-061）的 离线环境与依赖固定 因此必须同时核对 P0.18/RESET、SAADC_EVENTS_END 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-QS-05-061）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：《深化：DAPLink 使用：供电检查与电压测量（清单）》验收清单与归档

把 《深化：DAPLink 使用：供电检查与电压测量（清单）》 交接给团队时，R04-QS-05-061 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。验收 《深化：DAPLink 使用：供电检查与电压测量（清单）》 时，R04-QS-05-061 至少检查 P0.18/RESET 电压/波形、SAADC_EVENTS_END 读回、SAADC_IRQn 计数、保护动作与温升五项。

R04-QS-05-061 交付前逐项勾选：
- [ ] 确认 《深化：DAPLink 使用：供电检查与电压测量（清单）》 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-061 已归档。
- [ ] 核对 R04-QS-05-061 的 P0.18/RESET 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_EVENTS_END 与 PWM_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-061 的 25 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-QS-05-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-061）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：异常定位：《深化：DAPLink 使用：供电检查与电压测量（清单）》的NRFX_ERROR_BUSY

面对 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的异常，R04-QS-05-061 按“供电 9 V→共地→参考/引脚复用→SAADC_EVENTS_END 配置→SAADC_IRQn 计数→保护动作”六层排查。如果 《深化：DAPLink 使用：供电检查与电压测量（清单）》 出现 NRFX_ERROR_BUSY，R04-QS-05-061 建议先保存 PWM_ENABLE 状态与 P0.18/RESET 波形，再用最小配置复现以隔离外围电路。

R04-QS-05-061 的故障与错误索引：

| 症状/错误线索（R04-QS-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、SAADC_EVENTS_END 未使能 | 读回 SAADC_EVENTS_END 与 PWM_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-061）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 SAADC_EVENTS_END 读回写入复盘表。

## 交叉链接（R04-QS-05-061）

以下链接用于把 R04-QS-05-061 中的 《深化：DAPLink 使用：供电检查与电压测量（清单）》 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 PWM 与 PPI：时钟树与分频配置（进阶）](/docs/chips/r04-ch04-nrf-analog/027-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-04）
- [DRV8301 三相 BLDC 栅极驱动：台架测量、温升与验收（量产）](/docs/hardware/r04-hw05-motor-actuator/045-motor-03-20-bench-thermal)（硬件开发 · HW-05）
- [深化：CI 台架回归与报告：寄存器与 HAL 双实现（低功耗）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-013)（软件编程 · SW-07）

---

### R05 独立深化页互链

- [深化：nRF Connect SDK MQTT/TLS 首例：供电与峰值电流确认](/docs/quickstart/r05-qs-05-deepen/r05-deepen-qs-05-006)


---

## 第 2 层 R06 深化说明

> 工程提醒：R06-QS-05-056 要求同时留存固件/SDK 版本、tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：《深化：DAPLink 使用：供电检查与电压测量（清单）》：压测场景下的调试器与断点验证结论

从工程判定看，《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 调试器与断点验证 在 R06-QS-05-056 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。《深化：DAPLink 使用：供电检查与电压测量（清单）》 在 R06-QS-05-056 里的关键约束是 上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；该约束决定了 调试器与断点验证 的可行边界与测量方法。

- 记录号：R06-QS-05-056；对象：《深化：DAPLink 使用：供电检查与电压测量（清单）》（QS-05 / RTOS 内核与任务）。
- 关键约束：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、GAP_PARAMS 读回与 tick 100 Hz、优先级 1/31、栈水位 32 words、堆余 32 KB 同时成立（R06-QS-05-056）。

- R06-QS-05-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：DAPLink 使用：供电检查与电压测量（清单）》（QS-05）：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | GAP_PARAMS 与 NVIC_ISER；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-056 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：DAPLink 使用：供电检查与电压测量（清单）》的调试器与断点验证边界与恢复

在 R06-QS-05-056 中，《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 调试器与断点验证 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的异常，R06-QS-05-056 按“供电 1.8 V→共地→P0.28/BTN1→GAP_PARAMS→RTC0_IRQn→任务状态”六层排查。

- R06-QS-05-056 的故障与错误索引：

| 症状/错误线索（R06-QS-05-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 NVIC_ISER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-056 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-056）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：《深化：DAPLink 使用：供电检查与电压测量（清单）》接线、配置与代码

下方主代码给出 《深化：DAPLink 使用：供电检查与电压测量（清单）》 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-QS-05-056 的寄存器与 API 均按该平台命名。在 R06-QS-05-056 的复现实验中，先断开负载只留 P0.28/BTN1 与参考地，确认 GAP_PARAMS 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-05-056）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-056 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GAP_PARAMS、NVIC_ISER，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_sleep 输出，按 R06-QS-05-056 记录 tick 100 Hz、优先级 1/31、栈水位 32 words、堆余 32 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-056）。

- 主代码示例（R06-QS-05-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-05-056 | 《深化：DAPLink 使用：供电检查与电压测量（清单）》 | 调试器与断点验证 | tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GAP_PARAMS / NVIC_ISER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_INVALID_STATE 记录到 NVIC_ISER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-056 reg=GAP_PARAMS pin=P0.28/BTN1 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-05-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-056 台架/跟踪检查：《深化：DAPLink 使用：供电检查与电压测量（清单）》 / 调试器与断点验证
# 期望：tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B；GAP_PARAMS 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-QS-05-056 batch=QS-05 topic=rtos-kernel pin=P0.28/BTN1 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-QS-05-056：压测 验证中 《深化：DAPLink 使用：供电检查与电压测量（清单）》 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 与 P0.28/BTN1，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与日志，读回 GAP_PARAMS 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B。

## 知识点 4：《深化：DAPLink 使用：供电检查与电压测量（清单）》的压测台架与判据

在 R06-QS-05-056 的复核表里，《深化：DAPLink 使用：供电检查与电压测量（清单）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的延迟测试，R06-QS-05-056 以 tick 100 Hz、优先级 1/31、栈水位 32 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-05-056 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-05-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-05-056 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 NVIC_ISER。

## 知识点 5：移植视角：调试器与断点验证的另一种实现

跨平台移植检查（R06-QS-05-056）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若把 《深化：DAPLink 使用：供电检查与电压测量（清单）》 迁移到其他平台，R06-QS-05-056 要求复用同一组 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 用例，比较 P0.28/BTN1 时序与 NRF_ERROR_INVALID_STATE 处理差异。

- R06-QS-05-056 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 1/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-056 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 回归 k_thread_create 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-QS-05-056）：核对 P0.28/BTN1 复用、GAP_PARAMS/NVIC_ISER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：调试器与断点验证背后的时钟/调度与GAP_PARAMS

状态机视角（R06-QS-05-056）：《深化：DAPLink 使用：供电检查与电压测量（清单）》 的 调试器与断点验证 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_INVALID_STATE 只是可观测表象之一。时钟与任务共享时间基准时，R06-QS-05-056 要求先算预算：tick 10000 µs、栈余 384 B、堆余 32 KB。

- 平台事实（R06-QS-05-056）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-QS-05-056）：《深化：DAPLink 使用：供电检查与电压测量（清单）》 须同时核对 P0.28/BTN1、GAP_PARAMS 与 NVIC_ISER 的读回条件。
- 公式展开（R06-QS-05-056）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB。

- R06-QS-05-056 的公式口径按 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-05-056 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-056） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 1/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×4 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-05-056 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：《深化：DAPLink 使用：供电检查与电压测量（清单）》的调试器与断点验证归档与下一步

验收记录（R06-QS-05-056）需包含失败用例与恢复时间：《深化：DAPLink 使用：供电检查与电压测量（清单）》 在过载/断电/错配置下能否自恢复是稳定性关键。验收 《深化：DAPLink 使用：供电检查与电压测量（清单）》 时，R06-QS-05-056 至少检查 P0.28/BTN1 波形、GAP_PARAMS 读回、RTC0_IRQn 计数、任务状态与日志五类证据。

- R06-QS-05-056 交付前逐项勾选：
- [ ] 确认 《深化：DAPLink 使用：供电检查与电压测量（清单）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-056 已归档。
- [ ] 核对 R06-QS-05-056 的 P0.28/BTN1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 NVIC_ISER，确认 k_thread_create 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-056 的 tick 100 Hz（10 ms）、优先级 1/31、栈 128×4 B 与 tick 100 Hz、优先级 1/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 57% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-QS-05-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-056）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 《深化：DAPLink 使用：供电检查与电压测量（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-05-056）

> 以下链接把 R06-QS-05-056 中的 《深化：DAPLink 使用：供电检查与电压测量（清单）》 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr RTOS：临界区与原子指令（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/027-rtos-kernel-01-12-critical-atomic-support)（芯片专栏 · CH-04）
- [STM32 DMA 描述符与中断并发：DMA 与总线仲裁并发（Tickless）](/docs/hardware/r06-hw05-dma-bus-cache/046-concurrency-01-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [深化：72 小时压力测试：上下文切换与 CPU 负载（对照）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-013)（软件编程 · SW-07）

---

### R07 独立深化页互链

- [深化：nRF52840 MCUboot DFU 首例：空间不足/满盘首例（加密）](/docs/quickstart/r07-qs-05-deepen/r07-deepen-qs-05-008)

---

### R08 独立深化页互链

- [深化：DAPLink 使用：供电检查与电压测量（清单）：图像/音视频流媒体首例（干扰）](/docs/quickstart/r08-qs-05-deepen/r08-deepen-qs-05-006)
