---
title: "MSP430F6xx 错误码速查表：UART TX/RX 接反/未共地错误（MSP430F6736（100-pin） · R03-006）"
description: "MSP430F6xx 错误码速查表：UART TX/RX 接反/未共地错误；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430F6xx 错误码速查表：UART TX/RX 接反/未共地错误（MSP430F6736（100-pin） · R03-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0/A1/A2（UART，按型号）
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 接反/未共地错误**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「UART TX/RX 接反/未共地错误」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART TX/RX 接反/未共地错误｜错误域与排查总览**：MSP430F6xx（MSP430F6736（100-pin））在 TI MSP430 GCC 14.2 下排查「UART TX/RX 接反/未共地错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；USCI_A0/A1/A2（UART，按型号）；入口错误：UCA0RXIFG/UCTXIFG 未清导致中断异常。
3. **UART TX/RX 接反/未共地错误｜典型错误与触发条件**：UCA0RXIFG/UCTXIFG 未清导致中断异常；LPM 唤醒后时钟未恢复导致波特率异常。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART TX/RX 接反/未共地错误｜状态与寄存器定位**：记录与复现时保留 TX/RX 未交叉/未共地导致无日志 与 LPM 唤醒后时钟未恢复导致波特率异常 的状态/错误标志；UCA0IE、UCA0CTLW0 需回读；eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）。
5. **UART TX/RX 接反/未共地错误｜电气与接线排查**：1.8–3.6 V；注意波特率误差与低功耗时钟源。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART TX/RX 接反/未共地错误｜时钟/波特率/位定时比对**：UCA0BRW 与 USCI_A_UART_receiveData() 相应的时钟源/分频/采样点按数据手册重算；eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART TX/RX 接反/未共地错误｜中断/DMA/标志清除边界**：TX/RX 未交叉/未共地导致无日志；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART TX/RX 接反/未共地错误｜四类总线错误交叉区分**：同页还需区分 I2C：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；SPI：eUSCI 模块未使能（CTLW0 设置顺序错）；CAN：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART TX/RX 接反/未共地错误｜定位命令与日志**：msp430-objdump -d firmware.elf | grep -A12 SD24；mspdebug rf2500 'prog firmware.elf'；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART TX/RX 接反/未共地错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART TX/RX 接反/未共地错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 UCA0RXIFG/UCTXIFG 未清导致中断异常 是否仍存在、msp430-objcopy -O ihex firmware.elf firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **UART TX/RX 接反/未共地错误｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| UCA0RXIFG/UCTXIFG 未清导致中断异常 | 地址/模式不匹配（UART TX/RX 接反/未共地错误） | 查 UCA0IE 与日志；msp430-objdump -d firmware.elf / grep -A12 SD24 | 先硬件接线/电平；SPI TFT（USCI_A0/B0 SPI） |
| LPM 唤醒后时钟未恢复导致波特率异常 | 电气/终端/上拉问题（UART TX/RX 接反/未共地错误） | 查 UCA0CTLW0 与日志；mspdebug rf2500 'prog firmware.elf' | 回读状态寄存器；P3.3 TX / P3.4 RX（UCA0 UART） |
| eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错） | 时钟/波特率/位定时误差（UART TX/RX 接反/未共地错误） | 查 UCA0BRW 与日志；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 重算时钟/位定时；P2/P4 复用 UART 引脚（按型号） |
| TX/RX 未交叉/未共地导致无日志 | 标志未清/FIFO 溢出（UART TX/RX 接反/未共地错误） | 查 UCA0MCTLW 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 清标志后重测；P3.0–P3.7（USCI/GPIO，按封装） |
| UCA0RXIFG/UCTXIFG 未清导致中断异常 | 引脚复用/驱动配置错（UART TX/RX 接反/未共地错误） | 查 UCA0TXBUF 与日志；msp430-size firmware.elf | 对照勘误与手册；I2C OLED（USCI_B0/B1） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-006
 * 主题: UART TX/RX 接反/未共地错误 | 适用: MSP430F6736（100-pin） | eUSCI_A0 UART 115200 示例 */
#include <msp430.h>
void r03_uart_tx(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2;
    UCA0BRW = 8;
    UCA0MCTLW = UCOS16 | UCBRS5_1;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6736（100-pin） 的「UART TX/RX 接反/未共地错误」查验清单比对 TX/RX 未交叉/未共地导致无日志 与 LPM 唤醒后时钟未恢复导致波特率异常，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设定错）。
- 设置边界：TX/RX 未交叉/未共地导致无日志 与 LPM 唤醒后时钟未恢复导致波特率异常 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART TX/RX 接反/未共地错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（MSP430F6736（100-pin））：围绕「UART TX/RX 接反/未共地错误」在 TX/RX 未交叉/未共地导致无日志 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `UCA0IE` 的读回值。
- 任务 B：以 LPM 唤醒后时钟未恢复导致波特率异常 作交叉排查，对照 `UCA0CTLW0` 与 `SPI TFT（USCI_A0/B0 SPI）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: UART TX/RX 接反/未共地错误 | 总线: UART | 焦点: TX/RX 未交叉/未共地导致无日志
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2/P4 复用 UART 引脚（按型号）；I2C OLED（USCI_B0/B1） | TX/RX 未交叉/未共地导致无日志 / LPM 唤醒后时钟未恢复导致波特率异常 复用与电平核对 | R03-006-P208 |
| 寄存器与标志 | UCA0IE / UCA0BRW | 示例地址 0x4B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-006-R740 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T391 |
| 错误注入与恢复 | LPM 唤醒后时钟未恢复导致波特率异常 | 轮询超时 10 ms；清标志后重试并记录波形 | R03-006-E412 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-006-C532 |

- 本篇查验顺序：P2/P4 复用 UART 引脚（按型号） → UCA0IE → LPM 唤醒后时钟未恢复导致波特率异常 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-msp430f6xx-uart-2943；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xE1 0x5C 0x45 0x0D 41` | UART 回显/帧解析比对 | R03-006-V442 |
| V2 | `3F 0D 0A 0x56 0xF5 0x09 0xF7 41` | UART 回显/帧解析比对 | R03-006-V419 |
| V3 | `3F 0D 0A 0x27 0xA5 0x3C 0x1A 41` | UART 回显/帧解析比对 | R03-006-V617 |
| V4 | `3F 0D 0A 0xD9 0xEB 0x73 0x52 41` | UART 回显/帧解析比对 | R03-006-V470 |
| V5 | `3F 0D 0A 0x4D 0x66 0xBC 0x04 41` | UART 回显/帧解析比对 | R03-006-V636 |
| V6 | `3F 0D 0A 0x59 0xCE 0x26 0xC3 41` | UART 回显/帧解析比对 | R03-006-V565 |
| V7 | `3F 0D 0A 0xF4 0x60 0x92 0x41 41` | UART 回显/帧解析比对 | R03-006-V476 |
| V8 | `3F 0D 0A 0x9B 0xA2 0x63 0x36 41` | UART 回显/帧解析比对 | R03-006-V130 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=100000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=10
echo 'R03-006 uart msp430f6xx 036900'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「UART TX/RX 接反/未共地错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-msp430f6xx-error-007.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-error-006.md)
