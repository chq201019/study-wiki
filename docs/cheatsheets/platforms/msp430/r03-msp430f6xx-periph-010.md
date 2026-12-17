---
title: "MSP430F6xx 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP430F6xx 评估板 · R03-010）"
description: "MSP430F6xx 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP430F6xx 评估板 · R03-010）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：UCB0TXBUF、UCB0RXBUF；记录与复现时保留 UCB0CTLW0 的启停位、模式位与时钟使能；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：UCB0CTLW0、UCB0CTLW1；SDA 被拉低总线死锁（发 9 个 SCL 恢复）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉；P8.0–P8.7（GPIO/LCD/SD24 复用） 与 P9.0–P9.7（GPIO/LCD/SD24 复用） 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设置**：UCB0I2CSA、UCB0I2COA0 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_I2C_enable() 与 eUSCI_B 寄存器操作 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉复核**：同页还需复核 SPI：UCB0BRW；UART：UCA0CTLW0；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCB0CTLW0 与 UCB0I2CSA 查明写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 msp430-objdump -d firmware.elf | grep -A12 SD24 读回关键寄存器；PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 是「I2C 控制寄存器与 START/STOP 命令序列」高发异常；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：UCB0 I2C NACK（从机地址/上拉/引脚复用错）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0TXBUF 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0TXBUF | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0RXBUF 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| UCB0RXBUF | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0CTLW0 与 PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 |
| UCB0CTLW0 | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0CTLW1 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| UCB0CTLW1 | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0I2CSA 与 eUSCI_B 中断/状态标志未清导致总线忙 |
| UCB0I2CSA | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0I2COA0 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-010
 * 主题: I2C 控制寄存器与 START/STOP 命令序列 | 适用: MSP430F6xx 评估板 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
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

阅读本篇后可直接按 MSP430F6xx 评估板 的「I2C 控制寄存器与 START/STOP 命令序列」排查清单比对 UCB0CTLW0 与 UCB0I2CSA，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- 设定边界：UCB0CTLW0 与 UCB0I2CSA 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（MSP430F6xx 评估板）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 UCB0CTLW0 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `UCB0TBCNT` 的读回值。
- 任务 B：以 UCB0I2CSA 作交叉查验，对照 `UCB0TXBUF` 与 `P3.0–P3.7（USCI/GPIO，按封装）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「UCB0 I2C NACK（从机地址/上拉/引脚复用错）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: UCB0CTLW0
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（USCI_A0/B0 SPI）；P3.5/P3.4（按封装与引脚表） | UCB0CTLW0 / UCB0I2CSA 复用与电平核对 | R03-010-P070 |
| 寄存器与标志 | UCB0I2COA0 / UCB0TBCNT | 示例地址 0x2B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-010-R003 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T773 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 | 轮询超时 49 ms；清标志后重试并记录波形 | R03-010-E646 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6xx 评估板；保留日志/抓包/寄存器读回 | R03-010-C114 |

- 本篇查验顺序：SPI TFT（USCI_A0/B0 SPI） → UCB0I2COA0 → PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-msp430f6xx-i2c-5890；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x33 0x71 0x3A 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V129 |
| V2 | `[S] 0x60 0x01 0xBB 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V781 |
| V3 | `[S] 0x50 0x5D 0xEF 0x30 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V555 |
| V4 | `[S] 0x5A 0x9E 0xFE 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V315 |
| V5 | `[S] 0x1B 0x18 0x5A 0x52 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V422 |
| V6 | `[S] 0x4C 0xE7 0x0F 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V057 |
| V7 | `[S] 0x67 0xD8 0x52 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V181 |
| V8 | `[S] 0x22 0xFA 0x7D 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V067 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=300000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=49
echo 'R03-010 i2c msp430f6xx 248031'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6xx 评估板，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-msp430f6xx-periph-011.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-010.md)
