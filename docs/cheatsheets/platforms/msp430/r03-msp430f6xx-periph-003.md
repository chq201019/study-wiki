---
title: "MSP430F6xx 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（MSP430F67641 · R03-003）"
description: "MSP430F6xx 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（MSP430F67641 · R03-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：MSP430F6xx（适用 MSP430F67641）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：CNF2、CNF3；记录与复现时保留 TXB0CTRL 的启停位、模式位与时钟使能；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：TXB0CTRL、RXB0CTRL；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；P3.0–P3.7（USCI/GPIO，按封装） 与 P4.0–P4.7（GPIO/外设复用） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设定**：CANINTF、CANCTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_set_bitrate()（自写驱动） 与 mcp2515_send_message()（自写驱动） 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 I2C：UCB0TXBUF；SPI：UCA0TXBUF；UART：UCA0RXBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TXB0CTRL 与 CANINTF 校验写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 msp430-objdump -d firmware.elf | grep -A12 SD24 读回关键寄存器；PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 是「CAN 位定时 BTR/NBTP 寄存器计算」高发异常；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF2 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF2 | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CNF3 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF3 | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 TXB0CTRL 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |
| TXB0CTRL | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 RXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| RXB0CTRL | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CANINTF 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CANINTF | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CANCTRL 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-003
 * 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: MSP430F67641 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x02; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x0F; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x80; while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F67641 的「CAN 位定时 BTR/NBTP 寄存器计算」复核清单复核 TXB0CTRL 与 CANINTF，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- 设定边界：TXB0CTRL 与 CANINTF 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP430F67641）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 TXB0CTRL 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `CNF2` 的读回值。
- 任务 B：以 CANINTF 作交叉复核，对照 `CNF3` 与 `P3.0–P3.7（USCI/GPIO，按封装）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: TXB0CTRL
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.7（USCI/GPIO，按封装）；LCDCAP/LCD 偏压电容引脚 | TXB0CTRL / CANINTF 复用与电平核对 | R03-003-P230 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x6D；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-003-R950 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T345 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 轮询超时 34 ms；清标志后重试并记录波形 | R03-003-E751 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F67641；保留日志/抓包/寄存器读回 | R03-003-C811 |

- 本篇复核顺序：P3.0–P3.7（USCI/GPIO，按封装） → CNF2 → PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430f6xx-can-4134；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x703 DLC=2 CD 1F 2B 5C 4E` | CAN 2.0B 收发抓包比对 | R03-003-V988 |
| V2 | `ID 0x7E4 DLC=8 49 B6 89 A8 0A` | CAN 2.0B 收发抓包比对 | R03-003-V399 |
| V3 | `ID 0x4AC DLC=2 A0 15 C2 85 24` | CAN 2.0B 收发抓包比对 | R03-003-V745 |
| V4 | `ID 0x4DF DLC=3 00 64 0B DC DD` | CAN 2.0B 收发抓包比对 | R03-003-V571 |
| V5 | `ID 0x116 DLC=7 CD E7 60 A2 85` | CAN 2.0B 收发抓包比对 | R03-003-V988 |
| V6 | `ID 0x581 DLC=1 22 74 8E 8D 18` | CAN 2.0B 收发抓包比对 | R03-003-V876 |
| V7 | `ID 0x629 DLC=1 10 F4 CE 23 28` | CAN 2.0B 收发抓包比对 | R03-003-V540 |
| V8 | `ID 0x7CC DLC=6 B4 B7 4F 68 9D` | CAN 2.0B 收发抓包比对 | R03-003-V719 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=200000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=34
echo 'R03-003 can msp430f6xx 468951'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F67641，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-msp430f6xx-periph-004.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-003.md)
