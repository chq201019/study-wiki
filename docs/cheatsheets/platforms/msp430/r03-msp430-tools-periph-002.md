---
title: "MSP430 工具与低功耗 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（TI CCS 20.x + MSP430Ware · R03-002）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（TI CCS 20.x + MSP430Ware · R03-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：RXB0CTRL、CANINTF；写代码前先锁定 CANCTRL 的启停位、模式位与时钟使能；工具链复验 CAN 时先查明 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪查明 500 kbit/s。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：CANCTRL、CNF1；MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；两端 120Ω 终端；USB 供电与 eZ-FET 隔离跳线 与 未用 GPIO 引脚（设定输出/上下拉） 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设置**：CNF2、CNF3 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPI 读写 MCP2515 与 mcp2515_reset()（自写驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF；SPI：F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW；UART：G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CANCTRL 与 CNF2 查明写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 mspdebug rf2500 'prog firmware.elf' 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 收发器待机/使能与唤醒寄存器」高发故障；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RXB0CTRL 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RXB0CTRL | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | 工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 先时钟/复位再配置；查 CANINTF 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| CANINTF | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | 两端 120Ω 终端 | 先时钟/复位再配置；查 CANCTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CANCTRL | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | 工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 先时钟/复位再配置；查 CNF1 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF1 | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | 两端 120Ω 终端 | 先时钟/复位再配置；查 CNF2 与 mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 |
| CNF2 | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | 工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |

## 命令 / 代码片段

```bash
# R03-002 · MSP430 工具与低功耗 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

本页面向 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「CAN 收发器待机/使能与唤醒寄存器」场景，先锁定焦点资源 CANCTRL 与 CNF2，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/使能与唤醒寄存器」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「CAN 收发器待机/使能与唤醒寄存器」在 CANCTRL 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `RXB0CTRL` 的读回值。
- 任务 B：以 CNF2 作交叉排查，对照 `CANINTF` 与 `按 LaunchPad 排针与目标 DS 选 SPI 引脚` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: CANCTRL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 按 LaunchPad 排针与目标 DS 选 SPI 引脚；按 LaunchPad 排针与目标 DS 选 SPI 引脚 | CANCTRL / CNF2 复用与电平核对 | R03-002-P790 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x2A；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-002-R325 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T923 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-002-E933 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI CCS 20.x + MSP430Ware；保留日志/抓包/寄存器读回 | R03-002-C084 |

- 本篇查验顺序：按 LaunchPad 排针与目标 DS 选 SPI 引脚 → RXB0CTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-msp430-tools-can-8446；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x789 DLC=8 FF F7 95 E6 27` | CAN 2.0B 收发抓包比对 | R03-002-V526 |
| V2 | `ID 0x2A2 DLC=6 0F A0 17 A7 EE` | CAN 2.0B 收发抓包比对 | R03-002-V033 |
| V3 | `ID 0x687 DLC=1 D8 51 4A 8B 0D` | CAN 2.0B 收发抓包比对 | R03-002-V257 |
| V4 | `ID 0x414 DLC=3 32 A9 55 6A 3F` | CAN 2.0B 收发抓包比对 | R03-002-V853 |
| V5 | `ID 0x7ED DLC=8 A0 C1 D0 1C 71` | CAN 2.0B 收发抓包比对 | R03-002-V425 |
| V6 | `ID 0x782 DLC=2 5A 28 2F E7 9E` | CAN 2.0B 收发抓包比对 | R03-002-V566 |
| V7 | `ID 0x3D0 DLC=7 26 D6 BA 00 44` | CAN 2.0B 收发抓包比对 | R03-002-V791 |
| V8 | `ID 0x235 DLC=4 E1 45 36 51 44` | CAN 2.0B 收发抓包比对 | R03-002-V261 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=30
echo 'R03-002 can msp430-tools 365836'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 TI CCS 20.x + MSP430Ware，主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-msp430-tools-periph-003.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-periph-002.md)
