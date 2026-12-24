---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx：GPIO 与引脚映射；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设寄存器模型**：源（MSP430G2 LaunchPad）源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430FR59xx）目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
2. **工具链构建** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；MSP430FR59xx 侧：MSP430FR59xx：`msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
3. **安全/量产配置与回归归档**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
4. **启动配置与下载** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；MSP430FR59xx 侧：MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
5. **量产与恢复路径**：源（MSP430G2 LaunchPad）源平台：MSP430G2 LaunchPad；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
6. **DMA 通道与缓存一致性** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 存储/DMA：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；MSP430FR59xx 侧：MSP430FR59xx 存储/DMA：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
7. **ADC/PWM/定时器精度**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
8. **GPIO 与外设 API** — MSP430G2 LaunchPad 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；MSP430FR59xx 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Energia/Arduino 实现；保留统一超时/错误码。
9. **回归验证与验收**：源（MSP430G2 LaunchPad）源平台基线：MSP430G2 LaunchPad；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
10. **串口与总线引脚** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：I2C P1.7（USCI_B0 SDA）/P1.6（USCI_B0 SCL），SPI P1.7（UCB0SIMO）/P1.5（UCB0CLK），UART P1.2（UCA0TXD）/P1.1（UCA0RXD）；MSP430FR59xx 侧：MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD）；从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
11. **中断优先级与实时性**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（MSP430FR59xx）MSP430FR59xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
12. **UART/I2C/SPI 外设参数** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；MSP430FR59xx 侧：MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。

## 对照表

| 迁移项 | 源平台：MSP430G2 LaunchPad | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| 外设寄存器模型 | 源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 工具链构建 | MSP430G2 LaunchPad：'msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf' | MSP430FR59xx：'msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| 安全/量产配置与回归归档 | MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 | MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 启动配置与下载 | MSP430G2 LaunchPad 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 量产与恢复路径 | 源平台：MSP430G2 LaunchPad | 目标平台：MSP430FR59xx | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| DMA 通道与缓存一致性 | MSP430G2 LaunchPad 存储/DMA：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452） | MSP430FR59xx 存储/DMA：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994） | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx：GPIO 与引脚映射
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

用于 MSP430G2 LaunchPad 项目评审时，可按「从 MSP430G2 LaunchPad 迁到 MSP430FR59xx：GPIO 与引脚映射」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP-EXP430G2ET (MSP430G2553) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：**外设寄存器模型**：源（MSP430G2 LaunchPad）源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 /。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430G2 LaunchPad 迁到 MSP430FR59xx）

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430g2-porting-005](./r01-msp430g2-porting-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：P1.5（MSP430G2231 · R0](./r01-msp430g2-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP](./r01-msp430g2-porting-002.md)
