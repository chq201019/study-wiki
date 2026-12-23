---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP430F6736）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：GPIO 与引脚映射；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **回归验证与验收**：源（MSP430F6xx）源平台基线：MSP430F6xx；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
2. **启动配置与下载** — MSP430F6xx 侧：MSP430F6xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；MSP430FR59xx 侧：MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
3. **时钟与主频**：源（MSP430F6xx）MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）；目标（MSP430FR59xx）MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
4. **串口与总线引脚** — MSP430F6xx 侧：MSP430F6xx：I2C P2.1（UCB0SDA）/P2.2（UCB0SCL），SPI P1.0（UCB0SIMO）/P1.2（UCB0CLK），UART P1.4（UCA0TXD）/P1.5（UCA0RXD）；MSP430FR59xx 侧：MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD）；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **中断与定时器**：源（MSP430F6xx）MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） 的中断/定时器体系；目标（MSP430FR59xx）MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
6. **RTC/低功耗时钟** — MSP430F6xx 侧：MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）；MSP430FR59xx 侧：MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
7. **烧录与调试**：源（MSP430F6xx）MSP430F6xx：`msp430-elf-objcopy -O ihex main.elf main.hex`；目标（MSP430FR59xx）MSP430FR59xx：`msp430-elf-objcopy -O ihex main.elf main.hex`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
8. **ADC/PWM/定时器精度** — MSP430F6xx 侧：MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；MSP430FR59xx 侧：MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
9. **外设寄存器模型**：源（MSP430F6xx）源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430FR59xx）目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **中断优先级与实时性** — MSP430F6xx 侧：MSP430F6xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11；MSP430FR59xx 侧：MSP430FR59xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
11. **存储与配置迁移**：源（MSP430F6xx）MSP430F6xx：128–512 KB Flash / 8–32 KB RAM（按型号）；目标（MSP430FR59xx）MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
12. **GPIO 与外设 API** — MSP430F6xx 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；MSP430FR59xx 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Energia/Arduino 实现；保留统一超时/错误码。

## 对照表

| 迁移项 | 源平台：MSP430F6xx | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| 回归验证与验收 | 源平台基线：MSP430F6xx | 目标平台：MSP430FR59xx | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 启动配置与下载 | MSP430F6xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 时钟与主频 | MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） | MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储 | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 串口与总线引脚 | MSP430F6xx：I2C P2.1（UCB0SDA）/P2.2（UCB0SCL），SPI P1.0（UCB0SIMO）/P1.2（UCB0CLK），UART P1.4（UCA0TXD）/P1.5（UCA0RXD） | MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 中断与定时器 | MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） 的中断/定时器体系 | MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| RTC/低功耗时钟 | MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） | MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储 | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430F6xx 迁到 MSP430FR59xx：GPIO 与引脚映射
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

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430F6xx 的「从 MSP430F6xx 迁到 MSP430FR59xx：GPIO 与引脚映射」往往牵涉时钟、复用与电平三处约束，MSP430F6736 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：**回归验证与验收**：源（MSP430F6xx）源平台基线：MSP430F6xx；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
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

**上一篇**：[MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F6638](./r01-msp430f6xx-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59x](./r01-msp430f6xx-porting-002.md)
