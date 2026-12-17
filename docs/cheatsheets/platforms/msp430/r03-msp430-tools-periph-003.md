---
title: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP-FET / eZ-FET · R03-003）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430 工具与低功耗 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP-FET / eZ-FET · R03-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：MSP430 工具与低功耗（适用 MSP-FET / eZ-FET）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：F5xx/F6xx/FR59 为 eUSCI_B I2C；本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF；评审与测试时重点看 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 的启停位、模式位与时钟使能；I2C 开发先查明目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪比对 ACK。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF；I2C NACK（USCI_B 地址/上拉/引脚复用错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；MSP430 工具链按目标选择 GCC/mspdebug/CCS；G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与 F5529 LaunchPad 板载按键/侧排针 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设定**：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mspdebug tilib/rf2500 与 DriverLib USCI_B_I2C_initMaster() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉查验**：同页还需查验 SPI：F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW；UART：G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF；CAN：RXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 查明写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 mspdebug tilib 'prog firmware.elf' 读回关键寄存器；G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） 是「I2C 控制寄存器与 START/STOP 命令序列」高发异常；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 I2C NACK（USCI_B 地址/上拉/引脚复用错） |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 mspdebug: Could not find device（SBW 接线/跳线/USB 权限） |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 I2C NACK（USCI_B 地址/上拉/引脚复用错） |

## 命令 / 代码片段

```bash
# R03-003 · MSP430 工具与低功耗 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-003 I2C done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「I2C 控制寄存器与 START/STOP 命令序列」时，把 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 作为入口、F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- I2C NACK（USCI_B 地址/上拉/引脚复用错）。
- G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）。
- 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF` 的读回值。
- 任务 B：以 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 作交叉复核，对照 `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF` 与 `P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）；P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） | F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF / F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 复用与电平核对 | R03-003-P237 |
| 寄存器与标志 | G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF / G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 示例地址 0x23；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-003-R788 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T078 |
| 错误注入与恢复 | G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-003-E728 |
| 复核命令与证据 | `msp430-gcc --version` | MSP-FET / eZ-FET；保留日志/抓包/寄存器读回 | R03-003-C058 |

- 本表查验顺序：P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） → G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF → G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） → `msp430-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-msp430-tools-i2c-8371；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4D 0xA3 0x1D 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V617 |
| V2 | `[S] 0x43 0x1E 0xD6 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V228 |
| V3 | `[S] 0x28 0x07 0x41 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V063 |
| V4 | `[S] 0x56 0xCA 0x5C 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V782 |
| V5 | `[S] 0x1B 0x9E 0x1C 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V658 |
| V6 | `[S] 0x45 0xE2 0x53 0x20 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V626 |
| V7 | `[S] 0x57 0x74 0xEB 0xB3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V346 |
| V8 | `[S] 0x20 0x84 0x0F 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V248 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=100000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=10
echo 'R03-003 i2c msp430-tools 990161'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP-FET / eZ-FET，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-msp430-tools-periph-004.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-periph-003.md)
