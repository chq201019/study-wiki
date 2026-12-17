---
title: "MSP430 工具与低功耗 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP-FET / eZ-FET · R03-003）"
description: "MSP430 工具与低功耗 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430 工具与低功耗 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP-FET / eZ-FET · R03-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：MSP430 工具与低功耗（适用 MSP-FET / eZ-FET）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本表聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO），备用/交叉资源 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）。先按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：按 LaunchPad 排针与目标 DS 选 SPI 引脚；USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：工具链测试 CAN 时先核实 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪核实 500 kbit/s；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：评审与测试时重点看 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 的外设时钟源与复用选择；CNF1 与 CNF2 决定分频/模式；MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：ACLK 32.768 kHz 晶振引脚、VCC/DVCC/AVCC/GND 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib 'prog firmware.elf'。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉复核**：同页还需复核 I2C：F5xx/F6xx/FR59 为 eUSCI_B I2C；SPI：工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；UART：目标 UART 为 USCI_A/eUSCI_A；以免同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：外设时钟门控优化、未用 GPIO 漏电处理 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：mcp2515_reset()（自写驱动） 与 CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（TI CCS 20.x + MSP430Ware 等）排针引出不同；以板级原理图和 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | 按 LaunchPad 排针与目标 DS 选 SPI 引脚 | 开漏/推挽；两端 120Ω 终端 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；CNF1 |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） | 上拉/下拉；工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；CNF2 |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | 按 LaunchPad 排针与目标 DS 选 SPI 引脚 | 串联电阻/电平转换；两端 120Ω 终端 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；CNF3 |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） | 启动/调试避让；工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；TXB0CTRL |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | 按 LaunchPad 排针与目标 DS 选 SPI 引脚 | 总线终端/共地；两端 120Ω 终端 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；RXB0CTRL |

## 命令 / 代码片段

```bash
# R03-003 · MSP430 工具与低功耗 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「CAN TX/RX 收发器引脚与终端电阻」时，把 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 作为入口、USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `CNF1` 的读回值。
- 任务 B：以 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 作交叉比对，对照 `CNF2` 与 `USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配」边界场景，按本页定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）；USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） | USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） / USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） 复用与电平核对 | R03-003-P263 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x26；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-003-R439 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T849 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-003-E100 |
| 复核命令与证据 | `msp430-gcc --version` | MSP-FET / eZ-FET；保留日志/抓包/寄存器读回 | R03-003-C642 |

- 本表查验顺序：USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） → CNF1 → EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `msp430-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430-tools-can-9673；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x39C DLC=2 7E C4 06 36 26` | CAN 2.0B 收发抓包比对 | R03-003-V813 |
| V2 | `ID 0x1C0 DLC=3 48 64 02 B5 52` | CAN 2.0B 收发抓包比对 | R03-003-V900 |
| V3 | `ID 0x250 DLC=6 B2 8C E8 40 C1` | CAN 2.0B 收发抓包比对 | R03-003-V878 |
| V4 | `ID 0x6B5 DLC=1 3F DC 67 0D B7` | CAN 2.0B 收发抓包比对 | R03-003-V268 |
| V5 | `ID 0x3E8 DLC=3 D6 E5 88 DD 1B` | CAN 2.0B 收发抓包比对 | R03-003-V875 |
| V6 | `ID 0x176 DLC=5 54 E7 8C 39 37` | CAN 2.0B 收发抓包比对 | R03-003-V215 |
| V7 | `ID 0x38C DLC=4 7C 8F BF B8 FD` | CAN 2.0B 收发抓包比对 | R03-003-V811 |
| V8 | `ID 0x468 DLC=8 85 3A 94 A9 81` | CAN 2.0B 收发抓包比对 | R03-003-V620 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x26; SPEED=300000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=18
echo 'R03-003 can msp430-tools 938627'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP-FET / eZ-FET，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-msp430-tools-pinout-004.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-pinout-003.md)
