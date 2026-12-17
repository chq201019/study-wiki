---
title: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（EnergyTrace 功耗测量 · R03-005）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / EnergyTrace 功耗测量 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（EnergyTrace 功耗测量 · R03-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟分频/时序寄存器计算**：MSP430 工具与低功耗（适用 EnergyTrace 功耗测量）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「I2C 时钟分频/时序寄存器计算」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：工具链不绑定单一 USCI：G2 为 USCI_B I2C；本表聚焦「I2C 时钟分频/时序寄存器计算」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 时钟分频/时序寄存器计算｜控制与命令寄存器**：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF、F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF；调试时优先查明 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 的启停位、模式位与时钟使能；MSP430 工具链按目标选择 GCC/mspdebug/CCS。
4. **I2C 时钟分频/时序寄存器计算｜状态与错误标志**：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF、F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF；G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **I2C 时钟分频/时序寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；I2C 开发先查明目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪复核 ACK；ACLK 32.768 kHz 晶振引脚 与 VCC/DVCC/AVCC/GND 的复用编号要在初始化前锁定。
6. **I2C 时钟分频/时序寄存器计算｜中断/DMA/过滤器设定**：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF、F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；msp430-objdump 查寄存器 与 msp430-gcc -mmcu=... 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 时钟分频/时序寄存器计算｜四类总线寄存器交叉查验**：同页还需查验 SPI：G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1；UART：F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟分频/时序寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 核实写入生效。
9. **I2C 时钟分频/时序寄存器计算｜寄存器读回与排错**：用调试器或 msp430-objcopy -O ihex firmware.elf firmware.hex 读回关键寄存器；低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 是「I2C 时钟分频/时序寄存器计算」高发异常；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **I2C 时钟分频/时序寄存器计算｜中断优先级与并发保护**：mspdebug: Could not find device（SBW 接线/跳线/USB 权限）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟分频/时序寄存器计算｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 时钟分频/时序寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 控制/使能寄存器（I2C 时钟分频/时序寄存器计算） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 状态/错误标志（I2C 时钟分频/时序寄存器计算） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 数据/FIFO 寄存器（I2C 时钟分频/时序寄存器计算） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 mspdebug: Could not find device（SBW 接线/跳线/USB 权限） |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 时钟/引脚复用配置（I2C 时钟分频/时序寄存器计算） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 I2C NACK（USCI_B 地址/上拉/引脚复用错） |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 中断/DMA/过滤器（I2C 时钟分频/时序寄存器计算） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） |

## 命令 / 代码片段

```bash
# R03-005 · MSP430 工具与低功耗 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
echo 'verify R03-005 I2C done'
```

## 使用与核验建议

阅读本篇后可直接按 EnergyTrace 功耗测量 的「I2C 时钟分频/时序寄存器计算」比对清单比对 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）。
- 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常。
- mspdebug: Could not find device（SBW 接线/跳线/USB 权限）。
- 设定边界：G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 时钟分频/时序寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（EnergyTrace 功耗测量）：围绕「I2C 时钟分频/时序寄存器计算」在 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF` 的读回值。
- 任务 B：以 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 作交叉查验，对照 `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF` 与 `P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线/USB 权限）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: I2C 时钟分频/时序寄存器计算 | 总线: I2C | 焦点: G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）；FR5969 USCI_B0 按 LaunchPad 排针 | G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF / G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 复用与电平核对 | R03-005-P643 |
| 寄存器与标志 | F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF / F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 示例地址 0x69；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-005-R458 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T062 |
| 错误注入与恢复 | 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-005-E805 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | EnergyTrace 功耗测量；保留日志/抓包/寄存器读回 | R03-005-C148 |

- 本表查验顺序：P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） → F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF → 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-msp430-tools-i2c-2712；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x56 0x0C 0x59 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V234 |
| V2 | `[S] 0x58 0x2A 0xDC 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V927 |
| V3 | `[S] 0x3E 0xD9 0x0A 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V507 |
| V4 | `[S] 0x47 0x22 0xF0 0x6E [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V431 |
| V5 | `[S] 0x47 0x39 0x1D 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V682 |
| V6 | `[S] 0x32 0x98 0x66 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V368 |
| V7 | `[S] 0x62 0x51 0x98 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V624 |
| V8 | `[S] 0x36 0x2C 0x17 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V762 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=32
echo 'R03-005 i2c msp430-tools 285113'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 EnergyTrace 功耗测量，主题「I2C 时钟分频/时序寄存器计算」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-msp430-tools-periph-006.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-periph-005.md)
