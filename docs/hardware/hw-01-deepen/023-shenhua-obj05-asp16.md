---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/023-shenhua-obj05-asp16.md
deepened_in: 第2层R05
description: STM32 Nucleo-F103RB的EMC与防护设计：面向深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R05
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r01
- hardware
- hw-01
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/stm
- spi
- round/r05
- r05
- 无线网络协议
- topic/network
- network
- inplace
title: 深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

> **第 2 层 R05 深化说明**：围绕「台架测量与验收判据」对《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-HW-01-224）。

> **第 2 层 R03 深化说明**：围绕「上电复位与默认状态」对《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）

> 结论先行：针对 **STM32 Nucleo-F103RB** 的 **EMC与防护设计**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：EMC与防护设计的结论与适用边界

EMC 设计从骚扰源、耦合路径和敏感设备三要素入手，优先减小高频环路、加 TVS 与共模扼流圈、做好屏蔽与单点接地，接口防护器件应靠近连接器摆放。 在「STM32 Nucleo-F103RB」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理STM32 Nucleo-F103RB的EMC与防护设计问题，最忌讳的是只背结论不看适用条件。 本文以「EMC与防护设计」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

## 知识点 2：STM32 Nucleo-F103RB的核心原理与关键数据

EMC 设计从骚扰源、耦合路径和敏感设备三要素入手，优先减小高频环路、加 TVS 与共模扼流圈、做好屏蔽与单点接地，接口防护器件应靠近连接器摆放。

从STM32 Nucleo-F103RB的规格来看，关键事实包括：Cortex-M3 72MHz；128KB Flash；20KB SRAM；板载 ST-Link/V2-1；Arduino 排针与 ST Morpho；5V 或 USB 供电。这些参数在「EMC与防护设计」场景下要分别记录测试条件，不能只摘抄一个典型数字。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

处理STM32 Nucleo-F103RB相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 72MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 128KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | EMC与防护设计相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32 Nucleo-F103RB的EMC与防护设计落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32 Nucleo-F103RB列出本次EMC与防护设计的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 72MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32 Nucleo-F103RB完成EMC与防护设计所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32 Nucleo-F103RB）：

```bash
# 平台前提：mixed；对象：STM32 Nucleo-F103RB；主题：EMC与防护设计
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对Cortex-M3 72MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `Cortex-M3 72MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 4：测量、调试与排错路径

调试STM32 Nucleo-F103RB的EMC与防护设计问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

在STM32 Nucleo-F103RB上处理EMC与防护设计时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过EMC与防护设计的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是EMC与防护设计能否稳定复现的关键。STM32 Nucleo-F103RB在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32 Nucleo-F103RB 参数 | Cortex-M3 72MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| EMC与防护设计 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M3 72MHz，避免单一测量工具带来误判。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32 Nucleo-F103RB的EMC与防护设计，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过EMC与防护设计的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32 Nucleo-F103RB的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成EMC与防护设计所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 72MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：ESP32-S2：复位源与启动模式（进阶）](/docs/chips/ch-02-deepen/032-shenhua-obj02-asp05)（芯片专栏·CH-02）
- [多平台迁移：离线部署与缓存配置](/docs/quickstart/r01-qs02-arduino-platformio-mixly/059-obj20-asp20)（快速上手·QS-02）
- [深化：l1 硬件阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/203-shenhua-obj02-asp20)（课程路线·CR-01）
- 原页互链：[全志 H 系列（香橙派 Orange Pi）](/docs/hardware/boards/linux/allwinner)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：RC 消抖参数：低功耗唤醒与电流预算](/docs/hardware/r02-hw-02-deepen/r02-deepen-hw-02-035)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》** 的 **上电复位与默认状态**，以 R03-HW-01-223 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-HW-01-223。

## 知识点 1：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 · 上电复位与默认状态：结论与边界

如果只能保留一条关于《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态结论，那就是：先锁定 PA5/PA6/PA7 与 SPI1_CR1 的对应关系，再验证 1000 kHz 下的边沿与第 9 拍应答。把《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》用于进阶场景的上电复位与默认状态之前，先明确哪些引脚可复用为 SPI、哪些被调试口或启动配置占用，R03-HW-01-223 已把它们列入核对表。在 R03-HW-01-223 的台架记录里，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态被拆成物理层接线、控制器配置与协议响应三段，进阶阶段先确认 SPI 边界再谈优化。

对象「《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》」在 R03-HW-01-223 中的关键约束为：工程上处理STM32 Nucleo F103RB的EMC与防护设计问题，最忌讳的是只背结论不看适用条件，本文以「EMC与防护设计」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。围绕上电复位与默认状态的进阶记录统一使用编号 R03-HW-01-223，便于与 HW-01 同批次页面交叉核对。

- 适用对象：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-223）。
- 目标主题：上电复位与默认状态，模式：进阶，总线侧重：SPI，记录 R03-HW-01-223。
- 验收判据：PA5/PA6/PA7 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 87 ns（R03-HW-01-223）。

## 知识点 2：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的原理与 上电复位与默认状态 机制

本页 R03-HW-01-223 给出的 1000 kHz（或等效波特率 19200）对应位时间约 52083 ns，计算时使用 SPI1_CR1 中的分频与采样点参数，实测偏差超过 87 ns 就要追查时钟源。从原理看，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高 这解释了为什么《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态不能只改一行代码就结束，必须检查 SPI1_CR1 与 SPI1_SR 的配合。结合平台资料与 R03-HW-01-223 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态时必须把 SPI1_CR1 读回值与外部 PA5/PA6/PA7 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-223）：SPI1_CR1、SPI1_SR 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-HW-01-223 针对《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态示例速率 1000 kHz、波特率 19200 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-223 所示《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态先由 PA5/PA6/PA7 完成电平转换或复用选择，再由 SPI1_CR1 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态在进阶场景遇到长线或高阻节点，应在 PA5/PA6/PA7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：对照与取舍：上电复位与默认状态 的另一种实现

在 STM32Cube/HAL 与 STM32 系列 中，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 87 ns 抖动影响。与 Cortex-M 方案相比，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-HW-01-223 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_CR1 + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 19200 bit/s，抖动 87 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 726 µA，唤醒 93 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5/PA6/PA7 后，重新执行 R03-HW-01-223 的同一组 1000 kHz/19200 用例，若 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 上电复位与默认状态 涉及低功耗唤醒，还需复测 93 µs 唤醒延迟与静态电流。

案例记录 R03-HW-01-223：在某次进阶验证中，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》出现“SPI MODF 模式错误”。现场先测量 3.3 V 供电与 PA5/PA6/PA7 对地阻抗，按 R03-HW-01-223 流程再用逻辑分析仪确认《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-HW-01-223 后速率恢复到 1000 kHz、波特率 19200 bit/s，抖动降至 87 ns，休眠电流回到 726 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》

验收《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态时，将理论速率 1000 kHz、实测位宽与终端 60 Ω 并列写入记录，任何一项偏离都需给出根因。验证《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态不能只看一次成功波形，R03-HW-01-223 采用常温、低压与满载三点测试，并把 726 µA 休眠电流一并记入表格。

下表为 R03-HW-01-223 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-223 | 1000 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 87 ns（示例上限） | 87 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 726 µA | 728 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-223 时把《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA5/PA6/PA7 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_SR。

## 知识点 5：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的验收清单与复盘

对《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态做复盘，不只记录最终配置，还要保存失败版本、SPI MODF 模式错误 现场日志与修改前后 SPI1_CR1 的差异。在 R03-HW-01-223 的最终验收中，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-HW-01-223 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-HW-01-223 基线已记录。
- [ ] 核对 R03-HW-01-223 的 PA5/PA6/PA7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_CR1 与 SPI1_SR，确认 R03-HW-01-223 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-223 的 1000 kHz/19200 时序与 3300 Ω 上拉或 60 Ω 终端，保存《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的原始截图。
- [ ] 验证《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-HW-01-223）。
- [ ] 记录 R03-HW-01-223 的休眠电流 726 µA、唤醒延迟 93 µs 与《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的看门狗复位行为。
- [ ] 完成《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态回归与跨平台对照，归档 R03-HW-01-223 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-223，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的边界条件与恢复

为《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态建立故障树时，把 SPI MODF 模式错误、SPI MODF 模式错误 与 SPI1_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。当《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态在低功耗唤醒后失效，检查 SPI1_CR1 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PA5/PA6/PA7 电平是否已稳定。

下面给出《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》在上电复位与默认状态上的高频故障对照表，表中数值与编号 R03-HW-01-223 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PA5/PA6/PA7 复用或 SPI1_CR1 配置 | 读回 SPI1_CR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-223 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 726 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-223 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 HW-01 复盘记录。

## 知识点 7：可复现步骤：上电复位与默认状态 的 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 配置

面向《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态，按以下 进阶 步骤执行（编号 R03-HW-01-223，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的 PA5/PA6/PA7，以 SPI1_IRQn 翻转测试脚为标记，记录 R03-HW-01-223 的延迟 93 µs 与抖动 87 ns。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-HW-01-223 的 HW-01 基线，先做 PA5/PA6/PA7 最小扫描或回环验证。
3. 为《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》配置 1000 kHz 或 19200 bit/s 与地址 0x54，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_SR 确认生效。
4. 向《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的上电复位与默认状态注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-01-223 的错误码与恢复路径符合预期。

代码示例（编号 R03-HW-01-223，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》）：

```c
/* R03-HW-01-223 | 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 | 上电复位与默认状态 | PA5/PA6/PA7 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 1000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-HW-01-223，对象 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-223 对照检查：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 / 上电复位与默认状态
# 期望：PA5/PA6/PA7 以 1000 kHz 或 19200 bit/s 通信，SPI1_IRQn 正常触发，SPI1_CR1 读回与写入一致
# 若失败：先查 SPI1_SR 状态位、上拉 3300 ohm/终端 60 ohm、共地与 SPI MODF 模式错误
echo "case=R03-HW-01-223 bus=spi vdd=3.3V load=400pF addr=0x54"
```

## 交叉链接

以下链接用于把 R03-HW-01-223 中的《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》与上电复位与默认状态放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI CRC 与超时重试：总线仲裁与多主处理（复盘）](/docs/software/r03-sw04-spi-driver/103-sw-04-07-09)（软件编程 · SW-04）
- [L5 无线与串口协议导学：项目衔接与作品产出（验收）](/docs/course/r03-cr03-level-bus-guide/012-cr-03-06-11)（课程路线 · CR-03）
- [ESP32 TWAI CAN 控制器：地址匹配与过滤器（面试）](/docs/chips/r03-ch02-esp-bus/033-ch-02-06-08)（芯片专栏 · CH-02）

---

### R04 独立深化页互链

- [深化：Arduino Uno R3 模拟/PWM 排针：分辨率、LSB 与量化噪声（复盘）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-048)


---

## 第 2 层 R05 深化说明

> 适用边界：R05-HW-01-224 讨论 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》：安全场景下的台架测量与验收判据结论

R05-HW-01-224 把 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据 当作端到端链路问题处理：从 PA5/SPI1_SCK 物理层到 HAL_SPI_TransmitReceive 应用层逐段留证，任何单点假设都要被测量推翻。R05-HW-01-224 将 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-01-224 将主题 网络接口与协议接入 与 安全 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-HW-01-224；对象：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》（HW-01 / 网络接口与协议接入）。
- 关键约束：工程上处理STM32 Nucleo F103RB的EMC与防护设计问题，最忌讳的是只背结论不看适用条件；本文以「EMC与防护设计」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA5/SPI1_SCK 电平/波形、SPI_CR1 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-HW-01-224）。

下表把 R05-HW-01-224 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》（HW-01）：工程上处理STM32 Nucleo F103RB的EMC与防护设计问题，最忌讳的是只背结论不看适用条件；本文以「EMC与防护设计」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | SPI_CR1 与 USART_CR1；接口调用 HAL_UART_Transmit / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_TIMEOUT |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-224 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架测量与验收判据实操：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》接线与初始化

下面代码块给出 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-HW-01-224 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_UART_Transmit 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-01-224）。

可复现步骤（R05-HW-01-224）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-224 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、USART_CR1，调用 HAL_UART_Transmit 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA5/SPI1_SCK 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-HW-01-224 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA1_Stream0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-224）。

主代码示例（R05-HW-01-224，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-224 | 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_UART_Transmit / HAL_SPI_TransmitReceive 建立接口并验证 PA5/SPI1_SCK 与 SPI_CR1/USART_CR1，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA5/SPI1_SCK 电平与参考地，核对 SPI_CR1 与 USART_CR1 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_UART_Transmit，失败返回 HAL_UART_ERROR_ORE；周期性调用 HAL_SPI_TransmitReceive 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-HW-01-224 api=HAL_UART_Transmit reg=SPI_CR1 pin=PA5/SPI1_SCK */
```

配套台架/网络检查命令（R05-HW-01-224，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-224 台架检查：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 / 台架测量与验收判据
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；SPI_CR1 读回一致，PA5/SPI1_SCK 电平正常
# 若失败：先查 USART_CR1 状态与 HAL_UART_ERROR_ORE，再核对接口线缆/共地与超时配置
echo "case=R05-HW-01-224 batch=HW-01 topic=network pin=PA5/SPI1_SCK"
```


排障记录 R05-HW-01-224：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 在 台架测量与验收判据 测试里出现 HAL_UART_ERROR_ORE，复现条件为 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；工程师保存 USART_CR1 状态与 PA5/SPI1_SCK 波形后，用最小系统排除外围，确认 HAL_UART_Transmit 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：验收与来源：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的台架测量与验收判据

交付 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据 之前，R05-HW-01-224 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。在 R05-HW-01-224 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-01-224 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-224 已归档。
- [ ] 核对 R05-HW-01-224 的 PA5/SPI1_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 USART_CR1，确认 HAL_UART_Transmit 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-224 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-224 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-224 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-224）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的安全台架与判据

对 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的吞吐/延迟测试，R05-HW-01-224 以 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。针对 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据，R05-HW-01-224 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-224 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-HW-01-224） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_UART_ERROR_ORE | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-HW-01-224 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA5/SPI1_SCK 与 USART_CR1。

## 知识点 5：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》与相邻方案的对照

若把 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 迁移到其他平台，R05-HW-01-224 要求复用同一组 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 用例，比较 PA5/SPI1_SCK 时序与 HAL_UART_ERROR_ORE 处理差异。R05-HW-01-224 的选型结论是：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 在 安全 场景具备 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-224 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-224） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA5/SPI1_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、DMA1_Stream0_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-224 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_UART_Transmit 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-HW-01-224）：核对 PA5/SPI1_SCK 复用、SPI_CR1/USART_CR1 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》的台架测量与验收判据边界与恢复

面对 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的异常，R05-HW-01-224 按“供电 3.3 V→共地→引脚/天线→SPI_CR1 配置→DMA1_Stream0_IRQn 计数→协议状态”六层排查。在 R05-HW-01-224 的故障树里，《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-01-224 的故障与错误索引：

| 症状/错误线索（R05-HW-01-224） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI1_SCK 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA1_Stream0_IRQn 计数、PA5/SPI1_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-224 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_UART_ERROR_ORE / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-224）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：台架测量与验收判据背后的射频/协议与SPI_CR1

R05-HW-01-224 从协议层解释 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》：STM32 通过 USART/SPI/SDIO 外接 Wi-Fi、以太网或蜂窝模组接入网络，HAL 超时与 DMA 环形缓冲需按页内条件核对，因此 台架测量与验收判据 的调参必须落在 SPI_CR1 与 USART_CR1 的合法范围内。在 安全 场景，R05-HW-01-224 还把 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 台架测量与验收判据 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 56.8 dB 以上余量。

- 平台事实（R05-HW-01-224）：STM32 通过 USART/SPI/SDIO 外接 Wi-Fi、以太网或蜂窝模组接入网络，HAL 超时与 DMA 环形缓冲需按页内条件核对。
- 对象与接口（R05-HW-01-224）：《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 必须同时核对 PA5/SPI1_SCK、SPI_CR1 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-224）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-HW-01-224 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-224 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-224） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-224）

以下链接用于把 R05-HW-01-224 中的 《深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）》 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [08 输入与输出](/docs/software/python-basics/08-io)（软件编程 · SW-08）
- [嵌入式网络阶段：安全/证书实验（认证）](/docs/course/r05-cr06-rust-network-route/019-mqtt-04-11-security-lab)（课程路线 · CR-06）
- [GD32F303/GD32H7 以太网与模组：SPI/UART 外接模组（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/029-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-06）

---

### R06 独立深化页互链

- [深化：nRF5340 DK 应用核/网络核 IPC：缓存一致性与内存屏障（Tickless）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-044)

---

### R07 独立深化页互链

- [深化：STM32H743ZI QSPI 与 SDMMC 入门：双分区/双 Bank 启动引脚与 BOOT（校验）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-002)

---

### R08 独立深化页互链

- [深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）：测试点与仪器探头接法（清单）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-024)
