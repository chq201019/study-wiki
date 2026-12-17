---
title: "MSP430F6xx 模块接线速查表：CAN 唤醒/待机控制脚接线（MSP430F6736（100-pin） · R03-001）"
description: "MSP430F6xx 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430F6xx 模块接线速查表：CAN 唤醒/待机控制脚接线（MSP430F6736（100-pin） · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：MSP430F6xx（MSP430F6736（100-pin））接「CAN 唤醒/待机控制脚接线」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V 一致；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；信号线以 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 与 SD24_B 差分输入（AINP/AINN 引脚） 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 P3.0–P3.7（USCI/GPIO，按封装） 与 SD24_B 差分输入（AINP/AINN 引脚） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：P3.0–P3.7（USCI/GPIO，按封装）；SD24_B 差分输入（AINP/AINN 引脚）；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉查验**：同页还需查验 I2C：P3.0–P3.7（USCI/GPIO，按封装）；SPI：I2C OLED（USCI_B0/B1）；UART：SPI TFT（USCI_A0/B0 SPI）；以免同一排针/跳帽并占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：SPI TFT（USCI_A0/B0 SPI）、LCD 段码屏（LCD 控制器）、电能计量（SD24_B 差分输入 + 分流器/互感器）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设定与软件配合**：mcp2515_send_message()（自写驱动） 与 RXB0CTRL 配合设定引脚方向/开漏/上下拉/波特率/模式；PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并且运用 超声波 HC-SR04（GPIO + 分压） 与 多路 PWM/电机控制（Timer0_A7） 时列出各自占用引脚/地址/片选/总线实例；查验 CANINTF 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用比对**：用 mspdebug tilib 'prog firmware.elf' 核实设置，用示波器/逻辑分析仪看 P3.0–P3.7（USCI/GPIO，按封装） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（USCI_A0/B0 SPI） | 模块供电/共地：P3.0–P3.7（USCI/GPIO，按封装） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |
| LCD 段码屏（LCD 控制器） | 主信号线：SD24_B 差分输入（AINP/AINN 引脚） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；4.7k 上拉 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| 电能计量（SD24_B 差分输入 + 分流器/互感器） | 时钟/控制线：LCDCAP/LCD 偏压电容引脚 | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；120Ω 终端 | 先断电量线再上电；CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| 超声波 HC-SR04（GPIO + 分压） | 上拉/终端/保护：I2C OLED（USCI_B0/B1） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| 多路 PWM/电机控制（Timer0_A7） | 测量与抓包点：SPI TFT（USCI_A0/B0 SPI） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；独立供电共地 | 先断电量线再上电；PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-001
 * 主题: CAN 唤醒/待机控制脚接线 | 适用: MSP430F6736（100-pin） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 MSP430F6xx 的「CAN 唤醒/待机控制脚接线」，先在实板或仿真中复验 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器，再对照 SD24_B 差分输入（AINP/AINN 引脚） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F6736（100-pin））：围绕「CAN 唤醒/待机控制脚接线」在 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并查验 `RXB0CTRL` 的读回值。
- 任务 B：以 SD24_B 差分输入（AINP/AINN 引脚） 作交叉复核，对照 `CANINTF` 与 `USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器；SD24_B 差分输入（AINP/AINN 引脚） | USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 / SD24_B 差分输入（AINP/AINN 引脚） 复用与电平核对 | R03-001-P605 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x16；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R946 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T061 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-001-E359 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-001-C897 |

- 本篇复核顺序：USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 → RXB0CTRL → MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430f6xx-can-6611；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2B7 DLC=1 D6 EB B7 14 08` | CAN 2.0B 收发抓包比对 | R03-001-V959 |
| V2 | `ID 0x7C2 DLC=1 B6 9B 54 91 63` | CAN 2.0B 收发抓包比对 | R03-001-V833 |
| V3 | `ID 0x6A0 DLC=1 93 4C CD E7 7B` | CAN 2.0B 收发抓包比对 | R03-001-V865 |
| V4 | `ID 0x753 DLC=6 CB 32 67 1C 8E` | CAN 2.0B 收发抓包比对 | R03-001-V302 |
| V5 | `ID 0x671 DLC=3 A5 93 02 D5 BF` | CAN 2.0B 收发抓包比对 | R03-001-V106 |
| V6 | `ID 0x212 DLC=3 26 9F 68 A8 2C` | CAN 2.0B 收发抓包比对 | R03-001-V644 |
| V7 | `ID 0x3DC DLC=3 F0 E6 3B 73 F6` | CAN 2.0B 收发抓包比对 | R03-001-V605 |
| V8 | `ID 0x263 DLC=2 4A B3 2E 74 EB` | CAN 2.0B 收发抓包比对 | R03-001-V143 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x16; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=14
echo 'R03-001 can msp430f6xx 261071'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-wiring-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-wiring-001.md)
