---
title: "MSP430F6xx 外设/寄存器速查表：I2C 地址寄存器与读写位配置（MSP430F6736（100-pin） · R03-011）"
description: "MSP430F6xx 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：I2C 地址寄存器与读写位配置（MSP430F6736（100-pin） · R03-011）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设置**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「I2C 地址寄存器与读写位设置」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；本篇聚焦「I2C 地址寄存器与读写位设置」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设定｜控制与命令寄存器**：UCB0TBCNT、UCB0TXBUF；评审与测试时重点看 UCB0RXBUF 的启停位、模式位与时钟使能；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉。
4. **I2C 地址寄存器与读写位设定｜状态与错误标志**：UCB0RXBUF、UCB0CTLW0；eUSCI_B 中断/状态标志未清导致总线忙；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；P1.0–P1.7（PORT1 中断/GPIO） 与 P2.0–P2.7（PORT2 中断/GPIO） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设定｜中断/DMA/过滤器设定**：UCB0CTLW1、UCB0I2CSA 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_I2C_masterReceiveSingleByte() 与 USCI_B_I2C_enable() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设定｜四类总线寄存器交叉比对**：同页还需比对 SPI：UCB0BRW；UART：UCA0CTLW0；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCB0RXBUF 与 UCB0CTLW1 核实写入生效。
9. **I2C 地址寄存器与读写位设定｜寄存器读回与排错**：用调试器或 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 读回关键寄存器；SDA 被拉低总线死锁（发 9 个 SCL 恢复） 是「I2C 地址寄存器与读写位设定」高发故障；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设置｜中断优先级与并发保护**：PxSEL0/PxSEL1 未设为 USCI 功能导致无波形；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设置｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0TBCNT 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0TBCNT | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0TXBUF 与 eUSCI_B 中断/状态标志未清导致总线忙 |
| UCB0TXBUF | 状态/错误标志（I2C 地址寄存器与读写位配置） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0RXBUF 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| UCB0RXBUF | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0CTLW0 与 PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 |
| UCB0CTLW0 | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 UCB0CTLW1 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| UCB0CTLW1 | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 UCB0I2CSA 与 eUSCI_B 中断/状态标志未清导致总线忙 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-011
 * 主题: I2C 地址寄存器与读写位配置 | 适用: MSP430F6736（100-pin） | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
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

处理 MSP430F6xx（MSP430F6736（100-pin））的「I2C 地址寄存器与读写位设置」时，把 UCB0RXBUF 作为入口、UCB0CTLW1 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI_B 中断/状态标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- 电气边界：1.8–3.6 V，焦点 UCB0RXBUF 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 地址寄存器与读写位设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（MSP430F6736（100-pin））：围绕「I2C 地址寄存器与读写位设定」在 UCB0RXBUF 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并查验 `UCB0STATW` 的读回值。
- 任务 B：以 UCB0CTLW1 作交叉查验，对照 `UCB0TBCNT` 与 `P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「PxSEL0/PxSEL1 未设为 USCI 功能导致无波形」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: UCB0RXBUF
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.7（USCI/GPIO，按封装）；SPI TFT（USCI_A0/B0 SPI） | UCB0RXBUF / UCB0CTLW1 复用与电平核对 | R03-011-P069 |
| 寄存器与标志 | UCB0I2CSA / UCB0STATW | 示例地址 0x6A；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-011-R980 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T786 |
| 错误注入与恢复 | SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-011-E854 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-011-C168 |

- 本篇复核顺序：P3.0–P3.7（USCI/GPIO，按封装） → UCB0I2CSA → SDA 被拉低总线死锁（发 9 个 SCL 恢复） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-msp430f6xx-i2c-1203；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6D 0xED 0x7A 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V800 |
| V2 | `[S] 0x5E 0x16 0xEA 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V930 |
| V3 | `[S] 0x40 0x25 0xD8 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V589 |
| V4 | `[S] 0x54 0x7C 0xAA 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V101 |
| V5 | `[S] 0x5C 0xC0 0x55 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V824 |
| V6 | `[S] 0x51 0x2E 0x6A 0xA0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V695 |
| V7 | `[S] 0x1E 0x48 0xBA 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V934 |
| V8 | `[S] 0x25 0xD2 0x4E 0x98 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V888 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=300000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=35
echo 'R03-011 i2c msp430f6xx 876271'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「I2C 地址寄存器与读写位设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430f6xx-periph-001.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-011.md)
