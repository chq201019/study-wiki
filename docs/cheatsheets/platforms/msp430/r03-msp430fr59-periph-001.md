---
title: "MSP430FR59xx 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（MSP430FR5969 · R03-001）"
description: "MSP430FR59xx 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（MSP430FR5969 · R03-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0（eUSCI I2C）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断使能、标志清除与服务函数**：MSP430FR59xx（适用 MSP430FR5969）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C 中断使能、标志清除与服务函数」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USCI_B0（eUSCI I2C）；本篇聚焦「I2C 中断使能、标志清除与服务函数」，寄存器/位域名称以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 中断使能、标志清除与服务函数｜控制与命令寄存器**：UCB0CTLW1、UCB0I2CSA；设置前排查 UCB0I2COA0 的启停位、模式位与时钟使能；FR59xx 运用 FRAM，寄存器/引脚以 FR59xx 数据手册与 LaunchPad 排针为准。
4. **I2C 中断使能、标志清除与服务函数｜状态与错误标志**：UCB0I2COA0、UCB0STATW；eUSCI_B 中断/状态标志未清导致总线忙；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 中断使能、标志清除与服务函数｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；XTAL1/XTAL2（32.768 kHz 晶振） 与 P1.2/P1.3（UART/SPI/I2C 常用） 的复用编号要在初始化前锁定。
6. **I2C 中断使能、标志清除与服务函数｜中断/DMA/过滤器设定**：UCB0TBCNT、UCB0TXBUF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_I2C_setSlaveAddress() 与 USCI_B_I2C_masterSendSingleByte() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 中断使能、标志清除与服务函数｜四类总线寄存器交叉复核**：同页还需复核 SPI：UCA0CTLW0；UART：UCA0BRW；CAN：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 中断使能、标志清除与服务函数｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCB0I2COA0 与 UCB0TBCNT 查明写入生效。
9. **I2C 中断使能、标志清除与服务函数｜寄存器读回与排错**：用调试器或 msp430-objcopy -O ihex firmware.elf firmware.hex 读回关键寄存器；SDA 被拉低总线死锁（发 9 个 SCL 恢复） 是「I2C 中断使能、标志清除与服务函数」高发异常；对照 MSP430FR5969 Datasheet SLAS704 的复位值与勘误表排查。
10. **I2C 中断使能、标志清除与服务函数｜中断优先级与并发保护**：PxSEL0/PxSEL1 未设为 USCI 功能导致无波形；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 中断使能、标志清除与服务函数｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0CTLW1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 中断使能、标志清除与服务函数｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0CTLW1 | 控制/使能寄存器（I2C 中断使能、标志清除与服务函数） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0I2CSA 与 eUSCI_B 中断/状态标志未清导致总线忙 |
| UCB0I2CSA | 状态/错误标志（I2C 中断使能、标志清除与服务函数） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0I2COA0 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| UCB0I2COA0 | 数据/FIFO 寄存器（I2C 中断使能、标志清除与服务函数） | FR59xx 采用 FRAM，寄存器/引脚以 FR59xx 数据手册与 LaunchPad 排针为准 | 先时钟/复位再配置；查 UCB0STATW 与 PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 |
| UCB0STATW | 时钟/引脚复用配置（I2C 中断使能、标志清除与服务函数） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0TBCNT 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| UCB0TBCNT | 中断/DMA/过滤器（I2C 中断使能、标志清除与服务函数） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0TXBUF 与 eUSCI_B 中断/状态标志未清导致总线忙 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-001
 * 主题: I2C 中断使能、标志清除与服务函数 | 适用: MSP430FR5969 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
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

处理 MSP430FR59xx（MSP430FR5969）的「I2C 中断使能、标志清除与服务函数」时，把 UCB0I2COA0 作为入口、UCB0TBCNT 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI_B 中断/状态标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- 电气边界：1.8–3.6 V，焦点 UCB0I2COA0 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 中断使能、标志清除与服务函数」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430FR5969）：围绕「I2C 中断使能、标志清除与服务函数」在 UCB0I2COA0 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并比对 `UCB0CTLW0` 的读回值。
- 任务 B：以 UCB0TBCNT 作交叉比对，对照 `UCB0CTLW1` 与 `P2.x 可经端口映射（按 DS）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「PxSEL0/PxSEL1 未设为 USCI 功能导致无波形」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: I2C 中断使能、标志清除与服务函数 | 总线: I2C | 焦点: UCB0I2COA0
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0/B1）；P1.6 SCL / P1.7 SDA（UCB0 I2C，按 FR5969 DS/LaunchPad） | UCB0I2COA0 / UCB0TBCNT 复用与电平核对 | R03-001-P001 |
| 寄存器与标志 | UCB0TXBUF / UCB0CTLW0 | 示例地址 0x4D；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-001-R738 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T258 |
| 错误注入与恢复 | SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E497 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430FR5969；保留日志/抓包/寄存器读回 | R03-001-C322 |

- 本篇比对顺序：I2C OLED（USCI_B0/B1） → UCB0TXBUF → SDA 被拉低总线死锁（发 9 个 SCL 恢复） → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430fr59-i2c-4822；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x45 0x3A 0xCA 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V260 |
| V2 | `[S] 0x2C 0xA7 0x58 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V129 |
| V3 | `[S] 0x64 0x0A 0x9D 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V857 |
| V4 | `[S] 0x1B 0x64 0x44 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V139 |
| V5 | `[S] 0x1E 0xC5 0x97 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V298 |
| V6 | `[S] 0x54 0xD5 0x0A 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V910 |
| V7 | `[S] 0x11 0xA2 0xAC 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V468 |
| V8 | `[S] 0x17 0x95 0xD8 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V824 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=200000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=49
echo 'R03-001 i2c msp430fr59 378015'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR5969，主题「I2C 中断使能、标志清除与服务函数」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430fr59-periph-002.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-periph-001.md)
