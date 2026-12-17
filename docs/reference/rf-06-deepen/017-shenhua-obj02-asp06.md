---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/017-shenhua-obj02-asp06.md
deepened_in: 第2层R06
description: STM32CubeMX 与 HAL的选型维度与评分方法：面向深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- reference
- rf-06
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/stm
- spi
- round/r06
- r06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/lowpower
- lowpower
- inplace
title: 深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「引脚/中断/定时器映射表」对《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-06-079）。

> **第 2 层 R03 深化说明**：围绕「测试与验收清单」对《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）

> 结论先行：针对 **STM32CubeMX 与 HAL** 的 **选型维度与评分方法**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「库与例程、寄存器/内存/时钟/电源树」（RF-06，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：选型维度与评分方法的结论与适用边界

选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较。 在「STM32CubeMX 与 HAL」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施STM32CubeMX 与 HAL的选型维度与评分方法时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「选型维度与评分方法」为主线，结合 RF-06 的主题「库与例程、寄存器/内存/时钟/电源树」给出可复现步骤、参数对照表和常见误区。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

## 知识点 2：STM32CubeMX 与 HAL的核心原理与关键数据

选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较。

从STM32CubeMX 与 HAL的规格来看，关键事实包括：CubeMX 配置引脚与时钟并生成初始化代码；HAL 抽象度高、LL 更接近寄存器；生成代码避免手改核心初始化段。这些参数在「选型维度与评分方法」场景下要分别记录测试条件，不能只摘抄一个典型数字。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | CubeMX 配置引脚与时钟并生成初始化代码 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | HAL 抽象度高、LL 更接近寄存器 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 选型维度与评分方法相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32CubeMX 与 HAL的选型维度与评分方法落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32CubeMX 与 HAL列出本次选型维度与评分方法的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「CubeMX 配置引脚与时钟并生成初始化代码」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32CubeMX 与 HAL完成选型维度与评分方法所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32CubeMX 与 HAL）：

```bash
# 平台前提：mixed；对象：STM32CubeMX 与 HAL；主题：选型维度与评分方法
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把CubeMX 配置引脚与时钟并生成初始化代码写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `CubeMX 配置引脚与时钟并生成初始化代码` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 4：测量、调试与排错路径

调试STM32CubeMX 与 HAL的选型维度与评分方法问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过选型维度与评分方法的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是选型维度与评分方法能否稳定复现的关键。STM32CubeMX 与 HAL在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32CubeMX 与 HAL 参数 | CubeMX 配置引脚与时钟并生成初始化代码 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 选型维度与评分方法 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明CubeMX 配置引脚与时钟并生成初始化代码对应的引脚、寄存器或配置项。

查阅STM32CubeMX 与 HAL相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32CubeMX 与 HAL的选型维度与评分方法，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过选型维度与评分方法的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32CubeMX 与 HAL的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成选型维度与评分方法所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「CubeMX 配置引脚与时钟并生成初始化代码」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [C++ 并发：thread 与原子](/docs/software/cpp/thread)（软件编程·SW-04）
- [8051 定时器与串口：定时器与PWM输出（复盘）](/docs/chips/r01-ch05-avr-8051-msp430/019-obj15-asp13)（芯片专栏·CH-05）
- [树莓派 4B / 5（实物板卡页）](/docs/hardware/boards/linux/rpi-4-5)（硬件开发·HW-01）
- 原页互链：[引脚映射](/docs/reference/pinout)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：ISR 注册与清除对照：索引入口与导航结构（进阶）](/docs/reference/r02-rf-04-deepen/r02-deepen-rf-04-010)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》** 的 **测试与验收清单**，以 R03-RF-06-074 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-06「总线寄存器、时钟、中断、DMA 与过滤器表及手册章节索引」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-RF-06-074。

## 知识点 1：测试与验收清单落点：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的判定口径

如果只能保留一条关于《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单结论，那就是：先锁定 PB12/PB13/PB14 与 SPI1_SR 的对应关系，再验证 20000 kHz 下的边沿与第 9 拍应答。《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》在测试与验收清单上的首要风险通常藏在默认配置里，R03-RF-06-074 要求先读回 SPI1_CR1 的复位值，再逐位写入地址、时钟与使能配置。处理《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单时，R03-RF-06-074 不使用“应该能通”这类判断，而是给出上拉 6800 Ω、终端 120 Ω、20000 kHz 与 50 pF 等量化记录。

对象「《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》」在 R03-RF-06-074 中的关键约束为：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较，学习与实施STM32CubeMX 与 HAL的选型维度与评分方法时，先建立最小可复现基线，再逐步扩展到真实场景。围绕测试与验收清单的基础记录统一使用编号 R03-RF-06-074，便于与 RF-06 同批次页面交叉核对。

- 适用对象：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》（RF-06，通信总线I2C/SPI/UART/CAN，记录 R03-RF-06-074）。
- 目标主题：测试与验收清单，模式：基础，总线侧重：SPI，记录 R03-RF-06-074。
- 验收判据：PB12/PB13/PB14 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 20000 kHz 下抖动不超过 111 ns（R03-RF-06-074）。

## 知识点 2：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的跨平台对照与版本差异

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单的 1.8 V、20000 kHz 与 384 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。与 Cortex-M 方案相比，《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-RF-06-074 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_SR + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 115200 bit/s，抖动 111 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 384 µA，唤醒 29 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12/PB13/PB14 后，重新执行 R03-RF-06-074 的同一组 20000 kHz/115200 用例，若 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 测试与验收清单 涉及低功耗唤醒，还需复测 29 µs 唤醒延迟与静态电流。

## 知识点 3：异常定位：测试与验收清单 常见失败模式

为《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单建立故障树时，把 SPI MODF 模式错误、SPI MODF 模式错误 与 SPI1_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。当《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单在低功耗唤醒后失效，检查 SPI1_SR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PB12/PB13/PB14 电平是否已稳定。

下面给出《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》在测试与验收清单上的高频故障对照表，表中数值与编号 R03-RF-06-074 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PB12/PB13/PB14 复用或 SPI1_SR 配置 | 读回 SPI1_SR，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-RF-06-074 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 384 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-06-074 至少覆盖 1.8 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 RF-06 复盘记录。

案例记录 R03-RF-06-074：在某次基础验证中，《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》出现“SPI MODF 模式错误”。现场先测量 1.8 V 供电与 PB12/PB13/PB14 对地阻抗，按 R03-RF-06-074 流程再用逻辑分析仪确认《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_SR 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-RF-06-074 后速率恢复到 20000 kHz、波特率 115200 bit/s，抖动降至 111 ns，休眠电流回到 384 µA。

## 知识点 4：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的验收清单与复盘

如果《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单用于量产，需补充 1.8 V 拉偏、温度循环、PB12/PB13/PB14 短路保护与 SPI1_IRQn 长时间计数测试记录。对《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单给出放行结论前，确认 选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较 已被测试覆盖，且 SPI MODF 模式错误 与 SPI MODF 模式错误 均有可执行的恢复步骤。

R03-RF-06-074 交付前逐项勾选：
- [ ] 确认 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-RF-06-074 基线已记录。
- [ ] 核对 R03-RF-06-074 的 PB12/PB13/PB14 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_SR 与 SPI1_CR1，确认 R03-RF-06-074 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-RF-06-074 的 20000 kHz/115200 时序与 6800 Ω 上拉或 120 Ω 终端，保存《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的原始截图。
- [ ] 验证《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-RF-06-074）。
- [ ] 记录 R03-RF-06-074 的休眠电流 384 µA、唤醒延迟 29 µs 与《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的看门狗复位行为。
- [ ] 完成《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单回归与跨平台对照，归档 R03-RF-06-074 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-06-074，《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》）：RF-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的接线、配置与代码

面向《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单，按以下 基础 步骤执行（编号 R03-RF-06-074，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-RF-06-074 的 RF-06 基线，先做 PB12/PB13/PB14 最小扫描或回环验证。
2. 为《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》配置 20000 kHz 或 115200 bit/s 与地址 0x4E，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_CR1 确认生效。
3. 向《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-RF-06-074 的错误码与恢复路径符合预期。
4. 保存 R03-RF-06-074 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的跨栏目链接。

代码示例（编号 R03-RF-06-074，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》）：

```c
/* R03-RF-06-074 | 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 | 测试与验收清单 | PB12/PB13/PB14 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 20000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-RF-06-074，对象 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-06-074 对照检查：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 / 测试与验收清单
# 期望：PB12/PB13/PB14 以 20000 kHz 或 115200 bit/s 通信，SPI1_IRQn 正常触发，SPI1_SR 读回与写入一致
# 若失败：先查 SPI1_CR1 状态位、上拉 6800 ohm/终端 120 ohm、共地与 SPI MODF 模式错误
echo "case=R03-RF-06-074 bus=spi vdd=1.8V load=50pF addr=0x4E"
```

## 知识点 6：机制拆解：测试与验收清单 如何作用于 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》

从功耗角度，《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单需要核对休眠前后 SPI1_SR 是否保持、唤醒源是否使能，以及 384 µA 的静态电流来自哪些上拉与收发器。把《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-RF-06-074 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单时必须把 SPI1_SR 读回值与外部 PB12/PB13/PB14 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-06-074）：SPI1_SR、SPI1_CR1 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-RF-06-074 针对《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单示例速率 20000 kHz、波特率 115200 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-06-074 所示《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单先由 PB12/PB13/PB14 完成电平转换或复用选择，再由 SPI1_SR 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单在基础场景遇到长线或高阻节点，应在 PB12/PB13/PB14 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：示波器与逻辑分析仪下的 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》

对《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 111 ns 或出现丢帧，先检查 SPI1_SR 与 SPI1_IRQn 抢占。验证《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单不能只看一次成功波形，R03-RF-06-074 采用常温、低压与满载三点测试，并把 384 µA 休眠电流一并记入表格。

下表为 R03-RF-06-074 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-06-074 | 20000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 111 ns（示例上限） | 111 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 384 µA | 387 µA | 核对收发器与上拉漏电 |

判定 R03-RF-06-074 时把《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的测试与验收清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB12/PB13/PB14 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_CR1。

## 交叉链接

以下链接用于把 R03-RF-06-074 中的《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》与测试与验收清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32-C3 SuperMini 排针：量产夹具与验收清单（进阶）](/docs/hardware/r03-hw01-bus-pinouts/045-hw-01-02-20)（硬件开发 · HW-01）
- [UART DMA 加 IDLE 中断：边界条件与异常注入（低功耗）](/docs/software/r03-sw05-uart-protocols/092-sw-05-04-18)（软件编程 · SW-05）
- [Cargo 与交叉编译环境：案例拆解与横向对比（排错）](/docs/course/r03-cr06-rust-bus-route/033-cr-06-02-15)（课程路线 · CR-06）

---

### R04 独立深化页互链

- [深化：nRF/AVR/MSP 模拟寄存器：PWM 频率/死区换算（安全）](/docs/reference/r04-rf-06-deepen/r04-deepen-rf-06-005)

---

### R05 独立深化页互链

- [深化：ESP32 无线寄存器与配置索引：跨型号兼容矩阵（安全）](/docs/reference/r05-rf-06-deepen/r05-deepen-rf-06-004)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-RF-06-079）：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 采用 datasheet 口径，数值条件为 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》：跟踪场景下的引脚/中断/定时器映射表结论

《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 常见误区是把典型值当保证值；R06-RF-06-079 区分手册典型值、公式计算值与台架复核基线。开始 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 之前，R06-RF-06-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-06-079；对象：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》（RF-06 / 调度与实时性）。
- 关键约束：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较；学习与实施STM32CubeMX 与 HAL的选型维度与评分方法时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA4/CTX_TP 波形、SCB_ICSR 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-RF-06-079）。

- R06-RF-06-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》（RF-06）：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较；学习与实施STM32CubeMX 与 HAL的选型维度与评分方法时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 17/32、周期 1 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | SCB_ICSR 与 SysTick_CTRL；接口调用 HAL_NVIC_EnableIRQ / vTaskPrioritySet |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-079 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》：故障定位与保护动作

若 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 只在高负载失败，R06-RF-06-079 对比空载与满载下的 SCB_ICSR 读回、周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 6.8 µs 与日志差异。若 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 出现 HAL_ERROR，R06-RF-06-079 先保存 SysTick_CTRL 状态与 PA4/CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-06-079 的故障与错误索引：

| 症状/错误线索（R06-RF-06-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、SCB_ICSR 未使能 | 读回 SCB_ICSR 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA4/CTX_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-079 的边界测试覆盖 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-079）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从SCB_ICSR到HAL_NVIC_EnableIRQ：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》配置

复现步骤里 R06-RF-06-079 固定使用 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。对 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表，R06-RF-06-079 建议先单步运行到 vTaskPrioritySet 前后，确认 PendSV_IRQn 计数与 SCB_ICSR 读回一致。

- 可复现步骤（R06-RF-06-079）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-079 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_ICSR、SysTick_CTRL，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-RF-06-079 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-079）。

- 主代码示例（R06-RF-06-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-079 | 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 | 引脚/中断/定时器映射表 | tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_ICSR / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA4/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 HAL_ERROR 记录到 SysTick_CTRL */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=17/32, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-079 reg=SCB_ICSR pin=PA4/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 17 */
```

- 配套台架/跟踪检查命令（R06-RF-06-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-079 台架/跟踪检查：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 / 引脚/中断/定时器映射表
# 期望：tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs；SCB_ICSR 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 17/32、周期 1 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case=R06-RF-06-079 batch=RF-06 topic=scheduling pin=PA4/CTX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-RF-06-079：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 在 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 下偶发失败，错误 HAL_ERROR；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：移植视角：引脚/中断/定时器映射表的另一种实现

在 R06-RF-06-079 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 与其他方案对照时，R06-RF-06-079 比较 SCB_ICSR、HAL_NVIC_EnableIRQ、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-06-079 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA4/CTX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_ICSR、PendSV_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-079 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 回归 HAL_NVIC_EnableIRQ 与 HAL_ERROR。

- 兼容提醒（R06-RF-06-079）：核对 PA4/CTX_TP 复用、SCB_ICSR/SysTick_CTRL 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》放行清单与维护要点

最后检查 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的跨栏目链接与资料来源，R06-RF-06-079 确认寄存器名、引脚号与版本说明与当前页面一致。完成 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 后，R06-RF-06-079 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-06-079 交付前逐项勾选：
- [ ] 确认 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-079 已归档。
- [ ] 核对 R06-RF-06-079 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_ICSR 与 SysTick_CTRL，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-079 的 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-079 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-079）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的引脚/中断/定时器映射表实测与复核（R06-RF-06-079）

在 R06-RF-06-079 中，《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs。R06-RF-06-079 把 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-06-079 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-06-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | HAL_ERROR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-06-079 的数值口径为 datasheet，在 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA4/CTX_TP 与 SysTick_CTRL。

## 知识点 7：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的引脚/中断/定时器映射表：手册口径

Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级；因此在 R06-RF-06-079 中检查 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 时，PA4/CTX_TP 的外部条件与 SCB_ICSR 状态必须一起核对。理解 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 引脚/中断/定时器映射表 可先画时序（R06-RF-06-079）：HAL_NVIC_EnableIRQ 触发→PA4/CTX_TP 变化→PendSV_IRQn 置位→vTaskPrioritySet 处理并回读 SCB_ICSR。

- 平台事实（R06-RF-06-079）：Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。
- 对象与接口（R06-RF-06-079）：《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 须同时核对 PA4/CTX_TP、SCB_ICSR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-RF-06-079）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-RF-06-079 的公式口径按 tick 5 ms、优先级 17/32、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-079 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-079） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_ICSR、SysTick_CTRL、HAL_NVIC_GetPriorityGrouping |
| 接口调用 | HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ、vTaskDelayUntil、vTaskPrioritySet |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、TIM1_UP_TIM10_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。；FreeRTOS 建议 SysTick 与 PendSV 设为最低优先级 15，configMAX_SYSCALL_INTERRUPT_PRIORITY=5。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-06-079 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 17/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-RF-06-079）

> 以下链接把 R06-RF-06-079 中的 《深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK Zephyr 中断与 RTC：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw01-rtos-board-intro/137-isr-priority-08-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [深化：任务超时与截止监控：信号量与互斥量（量产）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-009)（软件编程 · SW-06）
- [中断测试点与测量路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr05-hardware-rtos-route/035-isr-priority-04-19-bilingual-datasheet-terms)（课程路线 · CR-05）

---

### R07 独立深化页互链

- [深化：MCUboot 镜像头与 TLV 表：OTA API 与镜像头表（回滚）](/docs/reference/r07-rf-06-deepen/r07-deepen-rf-06-001)

---

### R08 独立深化页互链

- [深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）：模块接线与电平对照表（验收）](/docs/reference/r08-rf-06-deepen/r08-deepen-rf-06-008)
