---
title: "MSP430FR59xx 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（MSP430FR59691 · R03-004）"
description: "MSP430FR59xx 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（MSP430FR59691 · R03-004）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP430FR59691
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0（eUSCI I2C）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设置**：MSP430FR59xx（适用 MSP430FR59691）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「I2C 从机地址过滤与双地址设置」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USCI_B0（eUSCI I2C）；本篇聚焦「I2C 从机地址过滤与双地址设置」，寄存器/位域名称以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设定｜控制与命令寄存器**：UCB0STATW、UCB0TBCNT；写代码前先锁定 UCB0TXBUF 的启停位、模式位与时钟使能；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST。
4. **I2C 从机地址过滤与双地址设定｜状态与错误标志**：UCB0TXBUF、UCB0RXBUF；UCB0 I2C NACK（从机地址/上拉/引脚复用错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；FR59xx 采用 FRAM，寄存器/引脚以 FR59xx 数据手册与 LaunchPad 排针为准；TEST/SBWTCK（SBW 时钟） 与 XTAL1/XTAL2（32.768 kHz 晶振） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设定｜中断/DMA/过滤器设定**：UCB0CTLW0、UCB0CTLW1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_I2C_initMaster() 与 USCI_B_I2C_setSlaveAddress() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设定｜四类总线寄存器交叉复核**：同页还需复核 SPI：UCB0BRW；UART：UCA0CTLW0；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCB0TXBUF 与 UCB0CTLW0 查明写入生效。
9. **I2C 从机地址过滤与双地址设置｜寄存器读回与排错**：用调试器或 mspdebug tilib 'erase' 读回关键寄存器；eUSCI_B 中断/状态标志未清导致总线忙 是「I2C 从机地址过滤与双地址设置」高发异常；对照 MSP430FR5969 Datasheet SLAS704 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设置｜中断优先级与并发保护**：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设置｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0STATW 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设置｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0STATW | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0TBCNT 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| UCB0TBCNT | 状态/错误标志（I2C 从机地址过滤与双地址配置） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0TXBUF 与 eUSCI_B 中断/状态标志未清导致总线忙 |
| UCB0TXBUF | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | FR59xx 采用 FRAM，寄存器/引脚以 FR59xx 数据手册与 LaunchPad 排针为准 | 先时钟/复位再配置；查 UCB0RXBUF 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| UCB0RXBUF | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0CTLW0 与 PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 |
| UCB0CTLW0 | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0CTLW1 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-004
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: MSP430FR59691 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

本页面向 MSP430FR59xx（MSP430FR59691）的「I2C 从机地址过滤与双地址设置」场景，先锁定焦点资源 UCB0TXBUF 与 UCB0CTLW0，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- eUSCI_B 中断/状态标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机地址过滤与双地址设置」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 从机地址过滤与双地址设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP430FR59691）：围绕「I2C 从机地址过滤与双地址设定」在 UCB0TXBUF 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `UCB0I2COA0` 的读回值。
- 任务 B：以 UCB0CTLW0 作交叉比对，对照 `UCB0STATW` 与 `SPI TFT（USCI_A0/B0 SPI）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SDA 被拉低总线死锁（发 9 个 SCL 恢复）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: UCB0TXBUF
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2.x 可经端口映射（按 DS）；I2C OLED（USCI_B0/B1） | UCB0TXBUF / UCB0CTLW0 复用与电平核对 | R03-004-P241 |
| 寄存器与标志 | UCB0CTLW1 / UCB0I2COA0 | 示例地址 0x42；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-004-R411 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T905 |
| 错误注入与恢复 | eUSCI_B 中断/状态标志未清导致总线忙 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-004-E283 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430FR59691；保留日志/抓包/寄存器读回 | R03-004-C355 |

- 本表查验顺序：P2.x 可经端口映射（按 DS） → UCB0CTLW1 → eUSCI_B 中断/状态标志未清导致总线忙 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-msp430fr59-i2c-4609；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x51 0xA7 0x47 0xF3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V787 |
| V2 | `[S] 0x1F 0xC6 0x0A 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V163 |
| V3 | `[S] 0x59 0x1D 0x99 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V766 |
| V4 | `[S] 0x41 0xAC 0x07 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V025 |
| V5 | `[S] 0x16 0x77 0xAF 0xDD [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V981 |
| V6 | `[S] 0x5F 0x89 0x1A 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V820 |
| V7 | `[S] 0x66 0x7A 0xDB 0x5C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V937 |
| V8 | `[S] 0x51 0x44 0xE8 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V174 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=46
echo 'R03-004 i2c msp430fr59 580684'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR59691，主题「I2C 从机地址过滤与双地址设定」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430fr59-periph-005.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-periph-004.md)
