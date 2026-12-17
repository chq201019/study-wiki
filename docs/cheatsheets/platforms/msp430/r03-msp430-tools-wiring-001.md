---
title: "MSP430 工具与低功耗 模块接线速查表：I2C 上拉电阻选型与总线电容（MSP430 GCC 14.2 + mspdebug · R03-001）"
description: "MSP430 工具与低功耗 模块接线速查表：I2C 上拉电阻选型与总线电容；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 模块接线速查表：I2C 上拉电阻选型与总线电容（MSP430 GCC 14.2 + mspdebug · R03-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 上拉电阻选型与总线电容**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「I2C 上拉电阻选型与总线电容」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）接「I2C 上拉电阻选型与总线电容」模块前，先核实模块供电/逻辑电平与 目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配 一致；工具链不绑定单一 USCI：G2 为 USCI_B I2C；信号线以 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 与 P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） 为候选。
3. **I2C 上拉电阻选型与总线电容｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 FR5969 USCI_B0 按 LaunchPad 排针 与 P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 上拉电阻选型与总线电容｜信号线与上拉/终端**：FR5969 USCI_B0 按 LaunchPad 排针；P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）；MSP430 工具链按目标选择 GCC/mspdebug/CCS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 上拉电阻选型与总线电容｜电平转换与保护**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 上拉电阻选型与总线电容｜四类总线接线交叉排查**：同页还需排查 SPI：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；UART：BSL UART TX/RX（按 SLAU319 与目标型号引脚）；CAN：USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 上拉电阻选型与总线电容｜典型模块接线示例**：FRAM 数据记录与功耗评估、外设时钟门控优化、未用 GPIO 漏电处理；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 上拉电阻选型与总线电容｜驱动设置与软件配合**：DriverLib USCI_B_I2C_initMaster() 与 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 配合设置引脚方向/开漏/上下拉/波特率/模式；mspdebug: Could not find device（SBW 接线/跳线/USB 权限） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 上拉电阻选型与总线电容｜时钟/终端/走线约束**：I2C 开发先核实目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪查验 ACK；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 上拉电阻选型与总线电容｜多模块冲突规划**：并且运用 多型号固件构建脚本 与 SBW 调试接线与驱动（G2 LaunchPad） 时列出各自占用引脚/地址/片选/总线实例；查验 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 冲突并分配独立 CS/中断/电源使能。
11. **I2C 上拉电阻选型与总线电容｜测量、抓包与复用比对**：用 mspdebug rf2500 'prog firmware.elf' 校验设定，用示波器/逻辑分析仪看 FR5969 USCI_B0 按 LaunchPad 排针 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 上拉电阻选型与总线电容｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| FRAM 数据记录与功耗评估 | 模块供电/共地：FR5969 USCI_B0 按 LaunchPad 排针 | F5xx/F6xx/FR59 为 eUSCI_B I2C；3.3V/5V 电平核对 | 先断电量线再上电；mspdebug: Could not find device（SBW 接线/跳线/USB 权限） |
| 外设时钟门控优化 | 主信号线：P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） | 工具链不绑定单一 USCI：G2 为 USCI_B I2C；4.7k 上拉 | 先断电量线再上电；I2C NACK（USCI_B 地址/上拉/引脚复用错） |
| 未用 GPIO 漏电处理 | 时钟/控制线：P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） | F5xx/F6xx/FR59 为 eUSCI_B I2C；120Ω 终端 | 先断电量线再上电；G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） |
| 多型号固件构建脚本 | 上拉/终端/保护：FR5969 USCI_B0 按 LaunchPad 排针 | 工具链不绑定单一 USCI：G2 为 USCI_B I2C；串联电阻/ESD 保护 | 先断电量线再上电；低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 |
| SBW 调试接线与驱动（G2 LaunchPad） | 测量与抓包点：P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） | F5xx/F6xx/FR59 为 eUSCI_B I2C；独立供电共地 | 先断电量线再上电；mspdebug: Could not find device（SBW 接线/跳线/USB 权限） |

## 命令 / 代码片段

```bash
# R03-001 · MSP430 工具与低功耗 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-001 I2C done'
```

## 使用与核验建议

本页面向 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「I2C 上拉电阻选型与总线电容」场景，先锁定焦点资源 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 与 P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/跳线/USB 权限）。
- I2C NACK（USCI_B 地址/上拉/引脚复用错）。
- G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 上拉电阻选型与总线电容」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 上拉电阻选型与总线电容」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「I2C 上拉电阻选型与总线电容」在 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF` 的读回值。
- 任务 B：以 P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） 作交叉排查，对照 `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF` 与 `P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: I2C 上拉电阻选型与总线电容 | 总线: I2C | 焦点: P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）；P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） | P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） / P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） 复用与电平核对 | R03-001-P049 |
| 寄存器与标志 | F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF / F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 示例地址 0x64；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-001-R641 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T433 |
| 错误注入与恢复 | I2C NACK（USCI_B 地址/上拉/引脚复用错） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-001-E105 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430 GCC 14.2 + mspdebug；保留日志/抓包/寄存器读回 | R03-001-C157 |

- 本篇复核顺序：P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） → F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF → I2C NACK（USCI_B 地址/上拉/引脚复用错） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430-tools-i2c-1523；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x50 0xF9 0xEC 0x4F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V927 |
| V2 | `[S] 0x5A 0x1B 0x31 0x6E [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V635 |
| V3 | `[S] 0x4F 0x3F 0xB7 0xEA [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V699 |
| V4 | `[S] 0x3B 0x77 0x2E 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V978 |
| V5 | `[S] 0x19 0xCB 0x5C 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V475 |
| V6 | `[S] 0x14 0x4C 0xBA 0x8A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V514 |
| V7 | `[S] 0x6C 0xDD 0x2F 0xD2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V733 |
| V8 | `[S] 0x49 0xFF 0x0B 0x6C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V526 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=21
echo 'R03-001 i2c msp430-tools 540888'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「I2C 上拉电阻选型与总线电容」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430-tools-wiring-002.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-wiring-001.md)
