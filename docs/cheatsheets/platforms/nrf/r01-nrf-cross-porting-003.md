---
title: "nRF52/53/54 跨系列移植/验证速查表：从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设（nRF52840 vs nRF5340 vs nRF54L15）"
description: "nRF52/53/54 跨系列移植/验证速查表：从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设；适用 nRF52840 vs nRF5340 vs nRF54L15 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52840 vs nRF5340 vs nRF54L15 / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF52/53/54 跨系列移植/验证速查表：从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设（nRF52840 vs nRF5340 vs nRF54L15）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52840 vs nRF5340 vs nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 vs nRF5340 vs nRF54L15（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（nRF52）nRF52 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；目标（nRF5340）nRF5340 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **低功耗与唤醒** — nRF52 侧：nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；nRF5340 侧：nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；从 nRF52 迁到 nRF5340 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
3. **串口与总线引脚**：源（nRF52）nRF52：I2C P0.26/P0.27，SPI P0.23/P0.19，UART P0.06/P0.08；目标（nRF5340）nRF5340：I2C P0.26/P0.27，SPI P1.04/P1.06，UART P0.06/P0.08；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
4. **中断优先级与实时性** — nRF52 侧：nRF52 中断/RTOS：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；nRF5340 侧：nRF5340 中断/RTOS：nRF Connect SDK v3.0.x / Zephyr 4.x；从 nRF52 迁到 nRF5340 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
5. **工具链构建**：源（nRF52）nRF52：`west --version && nrfutil version && arm-none-eabi-gcc --version`；目标（nRF5340）nRF5340：`west --version && nrfutil version && arm-none-eabi-gcc --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
6. **ADC/PWM/定时器精度** — nRF52 侧：nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；nRF5340 侧：nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；从 nRF52 迁到 nRF5340 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
7. **RTC/低功耗时钟**：源（nRF52）nRF52：Cortex-M4F 64 MHz；目标（nRF5340）nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
8. **中断与定时器** — nRF52 侧：nRF52：Cortex-M4F 64 MHz 的中断/定时器体系；nRF5340 侧：nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的中断/定时器体系；从 nRF52 迁到 nRF5340 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
9. **错误码与诊断**：源（nRF52）nRF52 示例：west: error: board 'nrf52840dk' not found / board target 错误；目标（nRF5340）nRF5340 示例：west: error: board 'nrf52840dk' not found / board target 错误；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
10. **外设寄存器模型** — nRF52 侧：源外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；nRF5340 侧：目标外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；从 nRF52 迁到 nRF5340 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
11. **DMA 通道与缓存一致性**：源（nRF52）nRF52 存储/DMA：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；目标（nRF5340）nRF5340 存储/DMA：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
12. **时钟与主频** — nRF52 侧：nRF52：Cortex-M4F 64 MHz；nRF5340 侧：nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz；从 nRF52 迁到 nRF5340 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。

## 对照表

| 迁移项 | 源平台：nRF52 | 目标平台：nRF5340 | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | nRF52 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | nRF5340 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 低功耗与唤醒 | nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置 | nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 串口与总线引脚 | nRF52：I2C P0.26/P0.27，SPI P0.23/P0.19，UART P0.06/P0.08 | nRF5340：I2C P0.26/P0.27，SPI P1.04/P1.06，UART P0.06/P0.08 | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 中断优先级与实时性 | nRF52 中断/RTOS：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x | nRF5340 中断/RTOS：nRF Connect SDK v3.0.x / Zephyr 4.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 工具链构建 | nRF52：'west --version && nrfutil version && arm-none-eabi-gcc --version' | nRF5340：'west --version && nrfutil version && arm-none-eabi-gcc --version' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| ADC/PWM/定时器精度 | nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍 | nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF5340
# 主题：从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设
# 环境检查（nRF Connect SDK v3.0.x / nRF Util 8.x）
west --version && nrfutil version && arm-none-eabi-gcc --version
# 初始化 NCS 工作区（nRF Connect SDK v3.0.x）
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# 构建（board target）（nRF Connect SDK v3.0.x / Zephyr 4.x）
west build -b nrf5340dk/nrf5340/cpuapp --pristine app
# 网络核构建（nRF5340）（nRF Connect SDK v3.0.x）
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
```

## 使用与核验建议

本页聚焦 nRF52/53/54 跨系列的「从 nRF52 迁到 nRF5340：UART/I2C/SPI 外设」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52840 vs nRF5340 vs nRF54L15 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（nRF52）nRF52 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF52 迁到 nRF5340）

- 从 nRF52 迁到 nRF5340 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF52 迁到 nRF5340 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF52 迁到 nRF5340 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF52 迁到 nRF5340 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF52 迁到 nRF5340 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf-cross-porting-001](./r01-nrf-cross-porting-001.md)

---

**上一篇**：[nRF52/53/54 跨系列移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延](./r01-nrf-cross-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列工具链命令速查表：运行/复位/RTT（nRF52840 vs n](./r01-nrf-cross-toolchain-001.md)
