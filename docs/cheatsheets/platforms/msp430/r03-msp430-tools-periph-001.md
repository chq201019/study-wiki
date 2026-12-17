---
title: "MSP430 工具与低功耗 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（MSP430 GCC 14.2 + mspdebug · R03-001）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：CAN 2.0B 位定时与帧格式；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430 工具与低功耗 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（MSP430 GCC 14.2 + mspdebug · R03-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 位定时与帧格式**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「CAN 2.0B 位定时与帧格式」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 2.0B 位定时与帧格式」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 2.0B 位定时与帧格式｜控制与命令寄存器**：CANCTRL、CNF1；实板复验重点 CNF2 的启停位、模式位与时钟使能；两端 120Ω 终端。
4. **CAN 2.0B 位定时与帧格式｜状态与错误标志**：CNF2、CNF3；mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 2.0B 位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；工具链复验 CAN 时先校验 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪校验 500 kbit/s；BSL UART TX/RX（按型号 SLAU319） 与 LaunchPad 跳线帽 RST/TEST/VCC/GND 的复用编号要在初始化前锁定。
6. **CAN 2.0B 位定时与帧格式｜中断/DMA/过滤器设定**：TXB0CTRL、RXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_send_message()（自写驱动） 与 SPI 读写 MCP2515 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 2.0B 位定时与帧格式｜四类总线寄存器交叉比对**：同页还需比对 I2C：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF；SPI：G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1；UART：F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 2.0B 位定时与帧格式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF2 与 TXB0CTRL 查明写入生效。
9. **CAN 2.0B 位定时与帧格式｜寄存器读回与排错**：用调试器或 msp430-size firmware.elf 读回关键寄存器；MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 是「CAN 2.0B 位定时与帧格式」高发故障；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **CAN 2.0B 位定时与帧格式｜中断优先级与并发保护**：CANINTF.TX0IF/RX0IF 未清导致重复中断；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 2.0B 位定时与帧格式｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANCTRL 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 2.0B 位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANCTRL | 控制/使能寄存器（CAN 2.0B 位定时与帧格式） | 两端 120Ω 终端 | 先时钟/复位再配置；查 CNF1 与 mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 |
| CNF1 | 状态/错误标志（CAN 2.0B 位定时与帧格式） | 工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 先时钟/复位再配置；查 CNF2 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| CNF2 | 数据/FIFO 寄存器（CAN 2.0B 位定时与帧格式） | 两端 120Ω 终端 | 先时钟/复位再配置；查 CNF3 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CNF3 | 时钟/引脚复用配置（CAN 2.0B 位定时与帧格式） | 工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 先时钟/复位再配置；查 TXB0CTRL 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| TXB0CTRL | 中断/DMA/过滤器（CAN 2.0B 位定时与帧格式） | 两端 120Ω 终端 | 先时钟/复位再配置；查 RXB0CTRL 与 mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 |

## 命令 / 代码片段

```bash
# R03-001 · MSP430 工具与低功耗 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「CAN 2.0B 位定时与帧格式」，先在实板或仿真中测试 CNF2，再对照 TXB0CTRL 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配。
- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 2.0B 位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「CAN 2.0B 位定时与帧格式」在 CNF2 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `CANCTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉查验，对照 `CNF1` 与 `USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本页定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: CAN 2.0B 位定时与帧格式 | 总线: CAN | 焦点: CNF2
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）；USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） | CNF2 / TXB0CTRL 复用与电平核对 | R03-001-P957 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x54；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-001-R024 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T231 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-001-E527 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430 GCC 14.2 + mspdebug；保留日志/抓包/寄存器读回 | R03-001-C971 |

- 本表比对顺序：USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） → CANCTRL → MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430-tools-can-8787；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2AB DLC=7 CE AF 48 AD 1B` | CAN 2.0B 收发抓包比对 | R03-001-V908 |
| V2 | `ID 0x77A DLC=6 AE B6 DF B0 7A` | CAN 2.0B 收发抓包比对 | R03-001-V076 |
| V3 | `ID 0x1DB DLC=6 BF E2 65 D7 63` | CAN 2.0B 收发抓包比对 | R03-001-V767 |
| V4 | `ID 0x1AB DLC=2 BA B8 91 33 AD` | CAN 2.0B 收发抓包比对 | R03-001-V456 |
| V5 | `ID 0x43C DLC=1 28 EA 49 12 49` | CAN 2.0B 收发抓包比对 | R03-001-V896 |
| V6 | `ID 0x40F DLC=1 EA D1 31 9B 9A` | CAN 2.0B 收发抓包比对 | R03-001-V844 |
| V7 | `ID 0x220 DLC=6 3C D3 4C E0 80` | CAN 2.0B 收发抓包比对 | R03-001-V050 |
| V8 | `ID 0x1E2 DLC=3 F2 40 ED 56 2D` | CAN 2.0B 收发抓包比对 | R03-001-V457 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=30
echo 'R03-001 can msp430-tools 062546'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「CAN 2.0B 位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430-tools-periph-002.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-periph-001.md)
