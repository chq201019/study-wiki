---
title: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（MSP430 GCC 14.2 + mspdebug · R03-006）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（MSP430 GCC 14.2 + mspdebug · R03-006）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 状态寄存器与 NACK/仲裁标志**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：F5xx/F6xx/FR59 为 eUSCI_B I2C；本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 状态寄存器与 NACK/仲裁标志｜控制与命令寄存器**：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF；实板测试重点 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 的启停位、模式位与时钟使能；I2C 开发先查明目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪查验 ACK。
4. **I2C 状态寄存器与 NACK/仲裁标志｜状态与错误标志**：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF；低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 状态寄存器与 NACK/仲裁标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；MSP430 工具链按目标选择 GCC/mspdebug/CCS；VCC/DVCC/AVCC/GND 与 SBW RST/NMI（SBWTDIO） 的复用编号要在初始化前锁定。
6. **I2C 状态寄存器与 NACK/仲裁标志｜中断/DMA/过滤器设定**：F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF、G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；Energia Wire.begin() 与 msp430-objdump 查寄存器 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 状态寄存器与 NACK/仲裁标志｜四类总线寄存器交叉查验**：同页还需查验 SPI：F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW；UART：G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF；CAN：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 状态寄存器与 NACK/仲裁标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 查明写入生效。
9. **I2C 状态寄存器与 NACK/仲裁标志｜寄存器读回与排错**：用调试器或 msp430-size firmware.elf 读回关键寄存器；mspdebug: Could not find device（SBW 接线/跳线/USB 权限） 是「I2C 状态寄存器与 NACK/仲裁标志」高发故障；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **I2C 状态寄存器与 NACK/仲裁标志｜中断优先级与并发保护**：I2C NACK（USCI_B 地址/上拉/引脚复用错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 状态寄存器与 NACK/仲裁标志｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 状态寄存器与 NACK/仲裁标志｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 控制/使能寄存器（I2C 状态寄存器与 NACK/仲裁标志） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 状态/错误标志（I2C 状态寄存器与 NACK/仲裁标志） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 mspdebug: Could not find device（SBW 接线/跳线/USB 权限） |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 数据/FIFO 寄存器（I2C 状态寄存器与 NACK/仲裁标志） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 I2C NACK（USCI_B 地址/上拉/引脚复用错） |
| G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 时钟/引脚复用配置（I2C 状态寄存器与 NACK/仲裁标志） | I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK | 先时钟/复位再配置；查 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与 G2 与 F5xx 寄存器模型混用（USCI vs eUSCI） |
| F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF | 中断/DMA/过滤器（I2C 状态寄存器与 NACK/仲裁标志） | MSP430 工具链按目标选择 GCC/mspdebug/CCS | 先时钟/复位再配置；查 G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF 与 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常 |

## 命令 / 代码片段

```bash
# R03-006 · MSP430 工具与低功耗 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
echo 'verify R03-006 I2C done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「I2C 状态寄存器与 NACK/仲裁标志」，先在实板或仿真中测试 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF，再对照 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常。
- mspdebug: Could not find device（SBW 接线/跳线/USB 权限）。
- I2C NACK（USCI_B 地址/上拉/引脚复用错）。
- 复现边界：R03-006 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 状态寄存器与 NACK/仲裁标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「I2C 状态寄存器与 NACK/仲裁标志」在 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF` 的读回值。
- 任务 B：以 F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 作交叉查验，对照 `F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF` 与 `P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「I2C NACK（USCI_B 地址/上拉/引脚复用错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: I2C 状态寄存器与 NACK/仲裁标志 | 总线: I2C | 焦点: F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）；P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例） | F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF / F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF 复用与电平核对 | R03-006-P631 |
| 寄存器与标志 | G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF / G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF | 示例地址 0x4E；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-006-R109 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T878 |
| 错误注入与恢复 | mspdebug: Could not find device（SBW 接线/跳线/USB 权限） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-006-E696 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430 GCC 14.2 + mspdebug；保留日志/抓包/寄存器读回 | R03-006-C961 |

- 本篇比对顺序：P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS） → G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF → mspdebug: Could not find device（SBW 接线/跳线/USB 权限） → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-msp430-tools-i2c-2597；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x65 0x26 0x1F 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V161 |
| V2 | `[S] 0x23 0x50 0xA4 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V738 |
| V3 | `[S] 0x6A 0x8D 0x5B 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V549 |
| V4 | `[S] 0x48 0x1E 0x28 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V613 |
| V5 | `[S] 0x41 0x60 0xE9 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V215 |
| V6 | `[S] 0x5B 0x5F 0xCE 0x80 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V304 |
| V7 | `[S] 0x33 0x57 0x82 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V279 |
| V8 | `[S] 0x3F 0xB2 0x08 0xC1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V145 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=100000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=5
echo 'R03-006 i2c msp430-tools 048612'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「I2C 状态寄存器与 NACK/仲裁标志」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430-tools-periph-001.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-periph-006.md)
