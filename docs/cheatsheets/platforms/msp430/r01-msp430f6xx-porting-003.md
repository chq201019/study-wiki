---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430F6638）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6638 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（MSP430F6xx）MSP430F6xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430FR59xx）MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **回归验证与验收** — MSP430F6xx 侧：源平台基线：MSP430F6xx；MSP430FR59xx 侧：目标平台：MSP430FR59xx；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
3. **量产与恢复路径**：源（MSP430F6xx）源平台：MSP430F6xx；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
4. **串口与总线引脚** — MSP430F6xx 侧：MSP430F6xx：I2C P2.1（UCB0SDA）/P2.2（UCB0SCL），SPI P1.0（UCB0SIMO）/P1.2（UCB0CLK），UART P1.4（UCA0TXD）/P1.5（UCA0RXD）；MSP430FR59xx 侧：MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD）；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **中断与定时器**：源（MSP430F6xx）MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） 的中断/定时器体系；目标（MSP430FR59xx）MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
6. **错误码与诊断** — MSP430F6xx 侧：MSP430F6xx 示例：mspdebug: could not open device / no FET / Failed to connect to target；MSP430FR59xx 侧：MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
7. **工具链构建**：源（MSP430F6xx）MSP430F6xx：`msp430-elf-gcc -mmcu=msp430f6736 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；目标（MSP430FR59xx）MSP430FR59xx：`msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
8. **低功耗与唤醒** — MSP430F6xx 侧：MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册），按 SDK 低功耗模式配置；MSP430FR59xx 侧：MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除，按 SDK 低功耗模式配置；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
9. **电气与逻辑电平**：源（MSP430F6xx）MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
10. **GPIO 上电默认态与输出驱动** — MSP430F6xx 侧：MSP430F6xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；输出能力见数据手册；MSP430FR59xx 侧：MSP430FR59xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；输出能力见数据手册；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
11. **ADC/PWM/定时器精度**：源（MSP430F6xx）MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
12. **GPIO 与外设 API** — MSP430F6xx 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；MSP430FR59xx 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Energia/Arduino 实现；保留统一超时/错误码。

## 对照表

| 迁移项 | 源平台：MSP430F6xx | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | MSP430F6xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 回归验证与验收 | 源平台基线：MSP430F6xx | 目标平台：MSP430FR59xx | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 量产与恢复路径 | 源平台：MSP430F6xx | 目标平台：MSP430FR59xx | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| 串口与总线引脚 | MSP430F6xx：I2C P2.1（UCB0SDA）/P2.2（UCB0SCL），SPI P1.0（UCB0SIMO）/P1.2（UCB0CLK），UART P1.4（UCA0TXD）/P1.5（UCA0RXD） | MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 中断与定时器 | MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） 的中断/定时器体系 | MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 错误码与诊断 | MSP430F6xx 示例：mspdebug: could not open device / no FET / Failed to connect to target | MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设
# GCC 编译（MSP430-GCC 9.3.1.11）
msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 生成 HEX（MSP430-GCC 9.3.1.11）
msp430-elf-objcopy -O ihex main.elf main.hex
# 查看大小（MSP430-GCC 9.3.1.11）
msp430-elf-size -A main.elf
# mspdebug 烧录（mspdebug 0.25 / TI MSP430 USB 驱动）
mspdebug tilib "prog main.hex"
```

## 使用与核验建议

把本表当作 MSP430F6xx 的「从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设」检查单：硬件上先查 MSP430F6638 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（MSP430F6xx）MSP430F6xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430F6xx 迁到 MSP430FR59xx）

- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430f6xx-porting-005](./r01-msp430f6xx-porting-005.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59x](./r01-msp430f6xx-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP4](./r01-msp430f6xx-porting-004.md)
