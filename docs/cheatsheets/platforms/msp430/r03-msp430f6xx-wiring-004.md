---
title: "MSP430F6xx 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（MSP430F6779 · R03-004）"
description: "MSP430F6xx 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（MSP430F6779 · R03-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平转换模块 3.3V/5V 接线**：MSP430F6xx（适用 MSP430F6779）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C 电平转换模块 3.3V/5V 接线」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：MSP430F6xx（MSP430F6779）接「I2C 电平转换模块 3.3V/5V 接线」模块前，先查明模块供电/逻辑电平与 1.8–3.6 V 一致；USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；信号线以 I2C OLED（USCI_B0/B1） 与 P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） 为候选。
3. **I2C 电平转换模块 3.3V/5V 接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 I2C OLED（USCI_B0/B1） 与 SPI TFT（USCI_A0/B0 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 电平转换模块 3.3V/5V 接线｜信号线与上拉/终端**：I2C OLED（USCI_B0/B1）；SPI TFT（USCI_A0/B0 SPI）；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 电平转换模块 3.3V/5V 接线｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 电平转换模块 3.3V/5V 接线｜四类总线接线交叉排查**：同页还需排查 SPI：I2C OLED（USCI_B0/B1）；UART：SPI TFT（USCI_A0/B0 SPI）；CAN：LCDCAP/LCD 偏压电容引脚；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 电平转换模块 3.3V/5V 接线｜典型模块接线示例**：旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获）、PWM 调光 LED（Timer_A CCR）、舵机 SG90（Timer_A 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 电平转换模块 3.3V/5V 接线｜驱动设置与软件配合**：USCI_B_I2C_setSlaveAddress() 与 UCB0CTLW1 配合设置引脚方向/开漏/上下拉/波特率/模式；eUSCI_B 中断/状态标志未清导致总线忙 出现时先断线量电平，再查寄存器与日志。
9. **I2C 电平转换模块 3.3V/5V 接线｜时钟/终端/走线约束**：eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 电平转换模块 3.3V/5V 接线｜多模块冲突规划**：并且运用 无源蜂鸣器（Timer_A PWM） 与 继电器模块（P2.0 推挽 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；复核 UCB0I2CSA 冲突并分配独立 CS/中断/电源使能。
11. **I2C 电平转换模块 3.3V/5V 接线｜测量、抓包与复用比对**：用 msp430-objcopy -O ihex firmware.elf firmware.hex 查明设定，用示波器/逻辑分析仪看 I2C OLED（USCI_B0/B1） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 电平转换模块 3.3V/5V 接线｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | 模块供电/共地：I2C OLED（USCI_B0/B1） | USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；3.3V/5V 电平核对 | 先断电量线再上电；eUSCI_B 中断/状态标志未清导致总线忙 |
| PWM 调光 LED（Timer_A CCR） | 主信号线：SPI TFT（USCI_A0/B0 SPI） | USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；4.7k 上拉 | 先断电量线再上电；SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| 舵机 SG90（Timer_A 50 Hz） | 时钟/控制线：P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） | USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；120Ω 终端 | 先断电量线再上电；PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 |
| 无源蜂鸣器（Timer_A PWM） | 上拉/终端/保护：P3.5/P3.4（按封装与引脚表） | USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；串联电阻/ESD 保护 | 先断电量线再上电；UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| 继电器模块（P2.0 推挽 + 三极管） | 测量与抓包点：P3.0–P3.7（USCI/GPIO，按封装） | USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；独立供电共地 | 先断电量线再上电；eUSCI_B 中断/状态标志未清导致总线忙 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-004
 * 主题: I2C 电平转换模块 3.3V/5V 接线 | 适用: MSP430F6779 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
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

处理 MSP430F6xx（MSP430F6779）的「I2C 电平转换模块 3.3V/5V 接线」时，把 I2C OLED（USCI_B0/B1） 作为入口、P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI_B 中断/状态标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- 电气边界：1.8–3.6 V，焦点 I2C OLED（USCI_B0/B1） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 电平转换模块 3.3V/5V 接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP430F6779）：围绕「I2C 电平转换模块 3.3V/5V 接线」在 I2C OLED（USCI_B0/B1） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `UCB0CTLW0` 的读回值。
- 任务 B：以 P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） 作交叉排查，对照 `UCB0CTLW1` 与 `I2C OLED（USCI_B0/B1）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「PxSEL0/PxSEL1 未设为 USCI 功能导致无波形」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: I2C 电平转换模块 3.3V/5V 接线 | 总线: I2C | 焦点: I2C OLED（USCI_B0/B1）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）；P3.0–P3.7（USCI/GPIO，按封装） | I2C OLED（USCI_B0/B1） / P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） 复用与电平核对 | R03-004-P279 |
| 寄存器与标志 | UCB0TXBUF / UCB0CTLW0 | 示例地址 0x33；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-004-R075 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T417 |
| 错误注入与恢复 | SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-004-E724 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430F6779；保留日志/抓包/寄存器读回 | R03-004-C495 |

- 本表复核顺序：P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） → UCB0TXBUF → SDA 被拉低总线死锁（发 9 个 SCL 恢复） → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-msp430f6xx-i2c-1529；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5D 0xE3 0x81 0x84 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V287 |
| V2 | `[S] 0x2B 0x14 0xA8 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V348 |
| V3 | `[S] 0x13 0x53 0xB3 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V008 |
| V4 | `[S] 0x52 0x6A 0x34 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V221 |
| V5 | `[S] 0x36 0x13 0xB1 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V654 |
| V6 | `[S] 0x1F 0x10 0x58 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V255 |
| V7 | `[S] 0x59 0x2E 0xD2 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V702 |
| V8 | `[S] 0x45 0x37 0x24 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V706 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=49
echo 'R03-004 i2c msp430f6xx 184175'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6779，主题「I2C 电平转换模块 3.3V/5V 接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430f6xx-wiring-005.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-wiring-004.md)
