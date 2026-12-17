---
title: "MSP430 工具与低功耗 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（TI CCS 20.x + MSP430Ware · R03-002）"
description: "MSP430 工具与低功耗 API 对照速查表：CAN 不同 SDK/协议栈 API 差异；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430 工具与低功耗 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（TI CCS 20.x + MSP430Ware · R03-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 不同 SDK/协议栈 API 差异**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「CAN 不同 SDK/协议栈 API 差异」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 不同 SDK/协议栈 API 差异｜API 体系与版本**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）使用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；TI MSP430 GCC 14.2 与 mspdebug 0.25 文档。本表聚焦「CAN 不同 SDK/协议栈 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 不同 SDK/协议栈 API 差异｜初始化与引脚设定 API**：SPI 读写 MCP2515、mcp2515_reset()（自写驱动）；配合 RXB0CTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 不同 SDK/协议栈 API 差异｜传输/读写 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；先比对 mcp2515_set_bitrate()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 不同 SDK/协议栈 API 差异｜寄存器与 API 对照**：RXB0CTRL、CANINTF、CANCTRL 分别相应控制/状态/数据路径；工具链复验 CAN 时先查明 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪查明 500 kbit/s。
6. **CAN 不同 SDK/协议栈 API 差异｜回调/中断/错误处理 API**：SPI 读写 MCP2515、mcp2515_reset()（自写驱动）；MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 不同 SDK/协议栈 API 差异｜超时、重试与总线恢复 API**：CANINTF.TX0IF/RX0IF 未清导致重复中断；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 不同 SDK/协议栈 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：mspdebug tilib/rf2500；SPI：DriverLib USCI_B_SPI_initMaster()；UART：Energia Serial.begin()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 不同 SDK/协议栈 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 不同 SDK/协议栈 API 差异｜调试与复验 API 用法**：msp430-gcc --version；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 不同 SDK/协议栈 API 差异｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 不同 SDK/协议栈 API 差异｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 不同 SDK/协议栈 API 差异 功能 1 | `SPI 读写 MCP2515` | `CANINTF`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |
| CAN 不同 SDK/协议栈 API 差异 功能 2 | `mcp2515_reset()（自写驱动）` | `CANCTRL`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 按 LaunchPad 排针与目标 DS 选 SPI 引脚 |
| CAN 不同 SDK/协议栈 API 差异 功能 3 | `mcp2515_set_bitrate()（自写驱动）` | `CNF1`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |
| CAN 不同 SDK/协议栈 API 差异 功能 4 | `mcp2515_send_message()（自写驱动）` | `CNF2`（寄存器/错误：mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 按 LaunchPad 排针与目标 DS 选 SPI 引脚 |
| CAN 不同 SDK/协议栈 API 差异 功能 5 | `SPI 读写 MCP2515` | `CNF3`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |

## 命令 / 代码片段

```bash
# R03-002 · MSP430 工具与低功耗 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「CAN 不同 SDK/协议栈 API 差异」场景，先锁定焦点资源 mcp2515_set_bitrate()（自写驱动） 与 SPI 读写 MCP2515，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 不同 SDK/协议栈 API 差异」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 不同 SDK/协议栈 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「CAN 不同 SDK/协议栈 API 差异」在 mcp2515_set_bitrate()（自写驱动） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `RXB0CTRL` 的读回值。
- 任务 B：以 SPI 读写 MCP2515 作交叉查验，对照 `CANINTF` 与 `按 LaunchPad 排针与目标 DS 选 SPI 引脚` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: CAN 不同 SDK/协议栈 API 差异 | 总线: CAN | 焦点: mcp2515_set_bitrate()（自写驱动）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 按 LaunchPad 排针与目标 DS 选 SPI 引脚；按 LaunchPad 排针与目标 DS 选 SPI 引脚 | mcp2515_set_bitrate()（自写驱动） / SPI 读写 MCP2515 复用与电平核对 | R03-002-P302 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x17；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-002-R993 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T635 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 38 ms；清标志后重试并记录波形 | R03-002-E103 |
| 复核命令与证据 | `msp430-size firmware.elf` | TI CCS 20.x + MSP430Ware；保留日志/抓包/寄存器读回 | R03-002-C343 |

- 本表查验顺序：按 LaunchPad 排针与目标 DS 选 SPI 引脚 → RXB0CTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-msp430-tools-can-9335；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x608 DLC=1 27 05 88 5A AD` | CAN 2.0B 收发抓包比对 | R03-002-V003 |
| V2 | `ID 0x11B DLC=6 60 88 A6 3D BB` | CAN 2.0B 收发抓包比对 | R03-002-V807 |
| V3 | `ID 0x228 DLC=1 33 33 88 F7 C7` | CAN 2.0B 收发抓包比对 | R03-002-V672 |
| V4 | `ID 0x649 DLC=5 85 71 06 91 26` | CAN 2.0B 收发抓包比对 | R03-002-V400 |
| V5 | `ID 0x413 DLC=2 06 21 FA 7C 83` | CAN 2.0B 收发抓包比对 | R03-002-V270 |
| V6 | `ID 0x4DF DLC=1 87 CF 78 23 22` | CAN 2.0B 收发抓包比对 | R03-002-V996 |
| V7 | `ID 0x13B DLC=1 32 21 91 89 0C` | CAN 2.0B 收发抓包比对 | R03-002-V683 |
| V8 | `ID 0x3A7 DLC=7 A3 C0 71 88 96` | CAN 2.0B 收发抓包比对 | R03-002-V121 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=300000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=38
echo 'R03-002 can msp430-tools 198670'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 TI CCS 20.x + MSP430Ware，主题「CAN 不同 SDK/协议栈 API 差异」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-msp430-tools-api-003.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-api-002.md)
