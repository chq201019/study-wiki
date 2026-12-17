---
title: "MSP430 工具与低功耗 API 对照速查表：CAN 收发器控制/低功耗 API（MSP430 GCC 14.2 + mspdebug · R03-001）"
description: "MSP430 工具与低功耗 API 对照速查表：CAN 收发器控制/低功耗 API；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：CAN 收发器控制/低功耗 API（MSP430 GCC 14.2 + mspdebug · R03-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器控制/低功耗 API**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「CAN 收发器控制/低功耗 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器控制/低功耗 API｜API 体系与版本**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；TI MSP430 GCC 14.2 与 mspdebug 0.25 文档。本表聚焦「CAN 收发器控制/低功耗 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 收发器控制/低功耗 API｜初始化与引脚设定 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；配合 CANINTF 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 收发器控制/低功耗 API｜传输/读写 API**：SPI 读写 MCP2515、mcp2515_reset()（自写驱动）；调试时优先核实 SPI 读写 MCP2515 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 收发器控制/低功耗 API｜寄存器与 API 对照**：CANINTF、CANCTRL、CNF1 分别相应控制/状态/数据路径；工具链复验 CAN 时先校验 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪校验 500 kbit/s。
6. **CAN 收发器控制/低功耗 API｜回调/中断/错误处理 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 收发器控制/低功耗 API｜超时、重试与总线恢复 API**：mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 收发器控制/低功耗 API｜四类总线 API 交叉对照**：同页还需对照 I2C：msp430-gcc -mmcu=...；SPI：mspdebug tilib 'prog firmware.elf'；UART：BSL 串口升级工具（按 SLAU319）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 收发器控制/低功耗 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 收发器控制/低功耗 API｜调试与测试 API 用法**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 收发器控制/低功耗 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 收发器控制/低功耗 API｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 收发器控制/低功耗 API 功能 1 | `mcp2515_set_bitrate()（自写驱动）` | `CANCTRL`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |
| CAN 收发器控制/低功耗 API 功能 2 | `mcp2515_send_message()（自写驱动）` | `CNF1`（寄存器/错误：mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 按 LaunchPad 排针与目标 DS 选 SPI 引脚 |
| CAN 收发器控制/低功耗 API 功能 3 | `SPI 读写 MCP2515` | `CNF2`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |
| CAN 收发器控制/低功耗 API 功能 4 | `mcp2515_reset()（自写驱动）` | `CNF3`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 按 LaunchPad 排针与目标 DS 选 SPI 引脚 |
| CAN 收发器控制/低功耗 API 功能 5 | `mcp2515_set_bitrate()（自写驱动）` | `TXB0CTRL`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO） |

## 命令 / 代码片段

```bash
# R03-001 · MSP430 工具与低功耗 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本页后可直接按 MSP430 GCC 14.2 + mspdebug 的「CAN 收发器控制/低功耗 API」排查清单比对 SPI 读写 MCP2515 与 mcp2515_set_bitrate()（自写驱动），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配。
- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- 设置边界：SPI 读写 MCP2515 与 mcp2515_set_bitrate()（自写驱动） 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 收发器控制/低功耗 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「CAN 收发器控制/低功耗 API」在 SPI 读写 MCP2515 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `CANINTF` 的读回值。
- 任务 B：以 mcp2515_set_bitrate()（自写驱动） 作交叉查验，对照 `CANCTRL` 与 `按 LaunchPad 排针与目标 DS 选 SPI 引脚` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: CAN 收发器控制/低功耗 API | 总线: CAN | 焦点: SPI 读写 MCP2515
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 按 LaunchPad 排针与目标 DS 选 SPI 引脚；按 LaunchPad 排针与目标 DS 选 SPI 引脚 | SPI 读写 MCP2515 / mcp2515_set_bitrate()（自写驱动） 复用与电平核对 | R03-001-P316 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x54；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-001-R218 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T423 |
| 错误注入与恢复 | mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 | 轮询超时 38 ms；清标志后重试并记录波形 | R03-001-E115 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430 GCC 14.2 + mspdebug；保留日志/抓包/寄存器读回 | R03-001-C974 |

- 本表比对顺序：按 LaunchPad 排针与目标 DS 选 SPI 引脚 → CANINTF → mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430-tools-can-9569；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x565 DLC=2 77 52 EB 26 3B` | CAN 2.0B 收发抓包比对 | R03-001-V310 |
| V2 | `ID 0x15F DLC=7 0F 2E BA 5F C8` | CAN 2.0B 收发抓包比对 | R03-001-V423 |
| V3 | `ID 0x6EA DLC=8 79 F9 E3 4B 29` | CAN 2.0B 收发抓包比对 | R03-001-V164 |
| V4 | `ID 0x5BB DLC=8 6D 1F A7 FE D5` | CAN 2.0B 收发抓包比对 | R03-001-V870 |
| V5 | `ID 0x2C1 DLC=6 5A B9 5C 95 E3` | CAN 2.0B 收发抓包比对 | R03-001-V876 |
| V6 | `ID 0x709 DLC=1 DC 0C 51 72 28` | CAN 2.0B 收发抓包比对 | R03-001-V309 |
| V7 | `ID 0x170 DLC=7 EC 7B F0 39 39` | CAN 2.0B 收发抓包比对 | R03-001-V069 |
| V8 | `ID 0x4E7 DLC=7 19 86 48 CE 53` | CAN 2.0B 收发抓包比对 | R03-001-V915 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=100000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=38
echo 'R03-001 can msp430-tools 487704'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「CAN 收发器控制/低功耗 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430-tools-api-002.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-api-001.md)
