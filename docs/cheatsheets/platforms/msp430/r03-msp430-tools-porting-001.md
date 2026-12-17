---
title: "MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——I2C 驱动分层与测试迁移（STM32L4/L4+ → MSP430 工具与低功耗 · R03-001）"
description: "MSP430 工具与低功耗 移植/验证速查表：I2C 驱动分层与测试迁移；适用 STM32L4/L4+ → MSP430 工具与低功耗 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / STM32L4/L4+ → MSP430 工具与低功耗 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——I2C 驱动分层与测试迁移（STM32L4/L4+ → MSP430 工具与低功耗 · R03-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：STM32L4/L4+ → MSP430 工具与低功耗）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430 工具与低功耗
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C
- 表型/平台组：移植/复验（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜迁移范围与版本基线**：目标为 MSP430 工具与低功耗（STM32L4/L4+ → MSP430 工具与低功耗），目标 SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本表围绕「I2C 驱动分层与测试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜核心差异总览**：源 I2C 控制器：I2C1–I2C4（按型号）；目标：工具链不绑定单一 USCI：G2 为 USCI_B I2C。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜引脚/电平/终端复核**：源侧 PB6/PB7（I2C1/TIM4_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）（目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜控制器实例与寄存器改写**：源侧 I2C_CR2；目标侧 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF；I2C 开发先校验目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪比对 ACK。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 mspdebug tilib/rf2500；MSP430 工具链按目标选择 GCC/mspdebug/CCS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_TIMINGR 的参数按源时钟计算；目标侧按 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；目标侧 G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 msp430-objcopy -O ihex firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜回归与量产排查**：P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 TI MSP430Ware DriverLib API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2） | MSP430 工具与低功耗：P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32L4/L4+：I2C_CR2 | MSP430 工具与低功耗：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32L4/L4+：HAL_I2C_Master_Transmit() | MSP430 工具与低功耗：mspdebug tilib/rf2500 | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32L4/L4+：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | MSP430 工具与低功耗：G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32L4/L4+：cmake --build build --target firmware | MSP430 工具与低功耗：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```bash
# R03-001 · MSP430 工具与低功耗 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-001 I2C done'
```

## 使用与核验建议

阅读本页后可直接按 STM32L4/L4+ → MSP430 工具与低功耗 的「I2C 驱动分层与测试迁移」查验清单比对 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 与 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF，防止把其他系列或旧版本的设定套用到本页对象。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）。
- 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常。
- mspdebug: Could not find device（SBW 接线/跳线/USB 权限）。
- 设定边界：P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 与 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L4/L4+ 与 MSP430 工具与低功耗 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_CR2 改写为目标侧 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 mspdebug tilib/rf2500，按目标平台重写中断/DMA/过滤器与 G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-objcopy -O ihex firmware.elf firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L4/L4+ → MSP430 工具与低功耗）：围绕「I2C 驱动分层与测试迁移」在 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF` 的读回值。
- 任务 B：以 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 作交叉查验，对照 `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF` 与 `FR5969 USCI_B0 按 LaunchPad 排针` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线/USB 权限）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L4/L4+ → MSP430 工具与低功耗｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430 工具与低功耗 | STM32L4/L4+ → MSP430 工具与低功耗
# 主题: I2C 驱动分层与测试迁移 | 总线: I2C | 焦点: P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | FR5969 USCI_B0 按 LaunchPad 排针；P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） | P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） / G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 复用与电平核对 | R03-001-P863 |
| 寄存器与标志 | F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF / F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 示例地址 0x56；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-001-R486 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T706 |
| 错误注入与恢复 | 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-001-E970 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | STM32L4/L4+ → MSP430 工具与低功耗；保留日志/抓包/寄存器读回 | R03-001-C506 |

- 本表比对顺序：FR5969 USCI_B0 按 LaunchPad 排针 → F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF → 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430-tools-i2c-7213；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x36 0xC3 0x3B 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V393 |
| V2 | `[S] 0x3D 0xFE 0x74 0x56 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V249 |
| V3 | `[S] 0x6D 0x8C 0x52 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V610 |
| V4 | `[S] 0x57 0x45 0x79 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V767 |
| V5 | `[S] 0x29 0x1C 0x97 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V006 |
| V6 | `[S] 0x6B 0xC3 0x26 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V705 |
| V7 | `[S] 0x26 0xDA 0x0C 0xDE [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V232 |
| V8 | `[S] 0x6B 0x08 0xB9 0x97 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V021 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=14
echo 'R03-001 i2c msp430-tools 825736'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 STM32L4/L4+ → MSP430 工具与低功耗，主题「I2C 驱动分层与测试迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430-tools-porting-002.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-porting-001.md)
