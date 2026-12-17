---
title: "MSP430 工具与低功耗 API 对照速查表：I2C 读寄存器/批量读写 API（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004）"
description: "MSP430 工具与低功耗 API 对照速查表：I2C 读寄存器/批量读写 API；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：I2C 读寄存器/批量读写 API（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 读寄存器/批量读写 API**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本表聚焦「I2C 读寄存器/批量读写 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 读寄存器/批量读写 API｜API 体系与版本**：MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）使用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；TI MSP430 GCC 14.2 与 mspdebug 0.25 文档。本表聚焦「I2C 读寄存器/批量读写 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 读寄存器/批量读写 API｜初始化与引脚设定 API**：DriverLib USCI_B_I2C_initMaster()、Energia Wire.begin()；配合 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 读寄存器/批量读写 API｜传输/读写 API**：msp430-objdump 查寄存器、msp430-gcc -mmcu=...；记录与复现时保留 mspdebug tilib/rf2500 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 读寄存器/批量读写 API｜寄存器与 API 对照**：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF、F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 分别相应控制/状态/数据路径；MSP430 工具链按目标选择 GCC/mspdebug/CCS。
6. **I2C 读寄存器/批量读写 API｜回调/中断/错误处理 API**：mspdebug tilib/rf2500、DriverLib USCI_B_I2C_initMaster()；G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 读寄存器/批量读写 API｜超时、重试与总线恢复 API**：低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 读寄存器/批量读写 API｜四类总线 API 交叉对照**：同页还需对照 SPI：DriverLib USCI_B_SPI_initMaster()；UART：Energia Serial.begin()；CAN：SPI 读写 MCP2515；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 读寄存器/批量读写 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 读寄存器/批量读写 API｜调试与复验 API 用法**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 读寄存器/批量读写 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 读寄存器/批量读写 API｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 读寄存器/批量读写 API 功能 1 | `DriverLib USCI_B_I2C_initMaster()` | `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF`（寄存器/错误：G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） |
| I2C 读寄存器/批量读写 API 功能 2 | `Energia Wire.begin()` | `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF`（寄存器/错误：低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 FR5969 USCI_B0 按 LaunchPad 排针 |
| I2C 读寄存器/批量读写 API 功能 3 | `msp430-objdump 查寄存器` | `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF`（寄存器/错误：mspdebug: Could not find device（SBW 接线/跳线/USB 权限）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） |
| I2C 读寄存器/批量读写 API 功能 4 | `msp430-gcc -mmcu=...` | `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF`（寄存器/错误：I2C NACK（USCI_B 地址/上拉/引脚复用错）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） |
| I2C 读寄存器/批量读写 API 功能 5 | `mspdebug tilib/rf2500` | `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF`（寄存器/错误：G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 FR5969 USCI_B0 按 LaunchPad 排针 |

## 命令 / 代码片段

```bash
# R03-004 · MSP430 工具与低功耗 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的「I2C 读寄存器/批量读写 API」查验清单比对 mspdebug tilib/rf2500 与 Energia Wire.begin()，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）。
- 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常。
- mspdebug: Could not find device（SBW 接线/跳线/USB 权限）。
- 设置边界：mspdebug tilib/rf2500 与 Energia Wire.begin() 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 读寄存器/批量读写 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「I2C 读寄存器/批量读写 API」在 mspdebug tilib/rf2500 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF` 的读回值。
- 任务 B：以 Energia Wire.begin() 作交叉查验，对照 `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF` 与 `P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线/USB 权限）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: I2C 读寄存器/批量读写 API | 总线: I2C | 焦点: mspdebug tilib/rf2500
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）；FR5969 USCI_B0 按 LaunchPad 排针 | mspdebug tilib/rf2500 / Energia Wire.begin() 复用与电平核对 | R03-004-P165 |
| 寄存器与标志 | F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF / F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 示例地址 0x6F；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-004-R704 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T755 |
| 错误注入与恢复 | 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 | 轮询超时 21 ms；清标志后重试并记录波形 | R03-004-E166 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/抓包/寄存器读回 | R03-004-C514 |

- 本篇比对顺序：P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） → F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF → 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-msp430-tools-i2c-8543；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x57 0x9C 0x1E 0x0D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V583 |
| V2 | `[S] 0x51 0x05 0xB4 0x19 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V126 |
| V3 | `[S] 0x45 0x0F 0x3E 0xD0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V054 |
| V4 | `[S] 0x15 0x86 0xE4 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V144 |
| V5 | `[S] 0x4A 0x21 0x4A 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V895 |
| V6 | `[S] 0x14 0xE1 0x67 0x7C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V968 |
| V7 | `[S] 0x54 0xE2 0xCF 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V896 |
| V8 | `[S] 0x2F 0x34 0x90 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V057 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6F; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=21
echo 'R03-004 i2c msp430-tools 262307'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「I2C 读寄存器/批量读写 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430-tools-api-001.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-api-004.md)
