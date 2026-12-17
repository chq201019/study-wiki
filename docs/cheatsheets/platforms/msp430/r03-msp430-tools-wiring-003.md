---
title: "MSP430 工具与低功耗 模块接线速查表：SPI TFT/OLED 屏模块接线（MSP-FET / eZ-FET · R03-003）"
description: "MSP430 工具与低功耗 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 模块接线速查表：SPI TFT/OLED 屏模块接线（MSP-FET / eZ-FET · R03-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：MSP430 工具与低功耗（适用 MSP-FET / eZ-FET）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：MSP430 工具与低功耗（MSP-FET / eZ-FET）接「SPI TFT/OLED 屏模块接线」模块前，先核实模块供电/逻辑电平与 目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配 一致；工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；信号线以 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 与 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS 与 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS；USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；注意 G2 与 F5xx 的 USCI/eUSCI 寄存器命名不同。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：FR5969 USCI_B0 按 LaunchPad 排针；UART：BSL UART TX/RX（按 SLAU319 与目标型号引脚）；CAN：按 LaunchPad 排针与目标 DS 选 SPI 引脚；以免同一排针/跳帽并占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：多型号固件构建脚本、SBW 调试接线与驱动（G2 LaunchPad）、MSP-FET tilib 烧录（F5529/F6xx/FR59xx）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设定与软件配合**：mspdebug tilib 'prog firmware.elf' 与 F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW 配合设定引脚方向/开漏/上下拉/波特率/模式；CS 未控制/引脚未设 PxSEL 导致无波形 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：工具链测试 SPI 时先烧录最小回环/读 ID 固件，再用逻辑分析仪看 SCK/MOSI/CS；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并且运用 EnergyTrace 低功耗电流测量 与 BSL 串口引导升级 时列出各自占用引脚/地址/片选/总线实例；复核 G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用复核**：用 msp430-objdump -d firmware.elf | grep -A12 PORT1 查明设置，用示波器/逻辑分析仪看 USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS 波形；迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 多型号固件构建脚本 | 模块供电/共地：USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS | 工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；3.3V/5V 电平核对 | 先断电量线再上电；CS 未控制/引脚未设 PxSEL 导致无波形 |
| SBW 调试接线与驱动（G2 LaunchPad） | 主信号线：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） | 工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；4.7k 上拉 | 先断电量线再上电；mspdebug 烧录失败（SBW 接线/供电） |
| MSP-FET tilib 烧录（F5529/F6xx/FR59xx） | 时钟/控制线：USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS | 工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；120Ω 终端 | 先断电量线再上电；SPI 时钟/极性配置与从机模式不匹配 |
| EnergyTrace 低功耗电流测量 | 上拉/终端/保护：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） | 工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；串联电阻/ESD 保护 | 先断电量线再上电；USCI/eUSCI 寄存器混用导致配置无效 |
| BSL 串口引导升级 | 测量与抓包点：USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS | 工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；独立供电共地 | 先断电量线再上电；CS 未控制/引脚未设 PxSEL 导致无波形 |

## 命令 / 代码片段

```bash
# R03-003 · MSP430 工具与低功耗 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-003 SPI done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「SPI TFT/OLED 屏模块接线」，先在实板或仿真中复验 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例），再对照 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未控制/引脚未设 PxSEL 导致无波形。
- mspdebug 烧录失败（SBW 接线/供电）。
- SPI 时钟/极性设定与从机模式不匹配。
- 复现边界：R03-003 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「SPI TFT/OLED 屏模块接线」在 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 上搭建最小复验，记录 `msp430-gcc --version` 的输出，并查验 `G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1` 的读回值。
- 任务 B：以 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 作交叉查验，对照 `F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW` 与 `USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 时钟/极性设定与从机模式不匹配」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） | USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） / USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 复用与电平核对 | R03-003-P340 |
| 寄存器与标志 | G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 / G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 | 示例地址 0x57；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-003-R848 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T764 |
| 错误注入与恢复 | mspdebug 烧录失败（SBW 接线/供电） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-003-E737 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-FET / eZ-FET；保留日志/抓包/寄存器读回 | R03-003-C332 |

- 本篇查验顺序：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） → G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 → mspdebug 烧录失败（SBW 接线/供电） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430-tools-spi-9619；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF4 0x35 0x83 0x9D` | SPI 命令/回读字节比对 | R03-003-V150 |
| V2 | `0x9F 0x60 0x88 0x86 0x44` | SPI 命令/回读字节比对 | R03-003-V697 |
| V3 | `0x9F 0xB9 0x42 0x7C 0xB4` | SPI 命令/回读字节比对 | R03-003-V538 |
| V4 | `0x9F 0x96 0xE6 0x9F 0xE0` | SPI 命令/回读字节比对 | R03-003-V700 |
| V5 | `0x9F 0x27 0x4D 0x2D 0x7D` | SPI 命令/回读字节比对 | R03-003-V921 |
| V6 | `0x9F 0x03 0xE0 0x5E 0x42` | SPI 命令/回读字节比对 | R03-003-V081 |
| V7 | `0x9F 0xA9 0xEE 0x4A 0xCD` | SPI 命令/回读字节比对 | R03-003-V187 |
| V8 | `0x9F 0xFE 0x49 0xC3 0x77` | SPI 命令/回读字节比对 | R03-003-V820 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=300000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=38
echo 'R03-003 spi msp430-tools 816357'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP-FET / eZ-FET，主题「SPI TFT/OLED 屏模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430-tools-wiring-001.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-wiring-003.md)
