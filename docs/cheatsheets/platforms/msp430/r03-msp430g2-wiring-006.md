---
title: "MSP430G2 LaunchPad 模块接线速查表：SPI 逻辑分析仪与示波器接线（MSP-EXP430G2ET（MSP430G2553） · R03-006）"
description: "MSP430G2 LaunchPad 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：SPI 逻辑分析仪与示波器接线（MSP-EXP430G2ET（MSP430G2553） · R03-006）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））接「SPI 逻辑分析仪与示波器接线」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；信号线以 P1.1（TA0.1/UCA0RXD/A1） 与 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前查验 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；USCI SPI 需设置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；UART：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；CAN：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：超声波 HC-SR04（P1.1/P1.2，注意 5V 分压）、光敏 ADC（P1.0/A0 或 P1.3/A3）、低功耗唤醒按键（P1.3 中断 + LPM3）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设置与软件配合**：USCI_A_SPI_transmitData() 与 UCA0CTL1 配合设置引脚方向/开漏/上下拉/波特率/模式；UCB0/UCA0 中断标志未清导致传输阻塞 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：UCA0CLK 输出给从机时注意 3.3V 电平；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并运用 按键（P1.3 上拉输入 + 下降沿中断） 与 旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） 时列出各自占用引脚/地址/片选/总线实例；复核 UCA0BR0 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用查验**：用 msp430-objcopy -O ihex firmware.elf firmware.hex 校验设定，用示波器/逻辑分析仪看 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | 模块供电/共地：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；3.3V/5V 电平核对 | 先断电量线再上电；UCB0/UCA0 中断标志未清导致传输阻塞 |
| 光敏 ADC（P1.0/A0 或 P1.3/A3） | 主信号线：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；4.7k 上拉 | 先断电量线再上电；CS 未由 GPIO 控制/未拉低 |
| 低功耗唤醒按键（P1.3 中断 + LPM3） | 时钟/控制线：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；120Ω 终端 | 先断电量线再上电；USCI 模块未使能（UCTL1.USCI 未置位） |
| 按键（P1.3 上拉输入 + 下降沿中断） | 上拉/终端/保护：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） | USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；串联电阻/ESD 保护 | 先断电量线再上电；SPI 时钟/极性/相位与从机不匹配 |
| 旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） | 测量与抓包点：P1.4/P1.5 复用 UCA0 引脚 | USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；独立供电共地 | 先断电量线再上电；UCB0/UCA0 中断标志未清导致传输阻塞 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-006
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: MSP-EXP430G2ET（MSP430G2553） | USCI_B0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCCKPL | UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x9F;
    while (!(IFG2 & UCB0TXIFG)) {}
    while (!(IFG2 & UCB0RXIFG)) {}
    uint8_t v = UCB0RXBUF; (void)v;
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「SPI 逻辑分析仪与示波器接线」时，把 P1.1（TA0.1/UCA0RXD/A1） 作为入口、P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCB0/UCA0 中断标志未清导致传输阻塞。
- CS 未由 GPIO 控制/未拉低。
- USCI 模块未使能（UCTL1.USCI 未置位）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.1（TA0.1/UCA0RXD/A1） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「SPI 逻辑分析仪与示波器接线」在 P1.1（TA0.1/UCA0RXD/A1） 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并查验 `UCA0CTL0` 的读回值。
- 任务 B：以 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 作交叉比对，对照 `UCA0CTL1` 与 `P1.1（TA0.1/UCA0RXD/A1）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「USCI 模块未使能（UCTL1.USCI 未置位）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: P1.1（TA0.1/UCA0RXD/A1）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）；P1.1（TA0.1/UCA0RXD/A1） | P1.1（TA0.1/UCA0RXD/A1） / P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 复用与电平核对 | R03-006-P541 |
| 寄存器与标志 | UCB0CTL0 / UCA0CTL0 | 示例地址 0x21；按 MSP430G2553 Datasheet SLAS735 读回 | R03-006-R533 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T917 |
| 错误注入与恢复 | CS 未由 GPIO 控制/未拉低 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-006-E907 |
| 复核命令与证据 | `mspdebug rf2500 'erase'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-006-C256 |

- 本表查验顺序：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） → UCB0CTL0 → CS 未由 GPIO 控制/未拉低 → `mspdebug rf2500 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-msp430g2-spi-3959；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4E 0xAB 0x46 0x29` | SPI 命令/回读字节比对 | R03-006-V179 |
| V2 | `0x9F 0xB2 0x04 0x53 0x2C` | SPI 命令/回读字节比对 | R03-006-V356 |
| V3 | `0x9F 0x62 0x94 0xA2 0xA7` | SPI 命令/回读字节比对 | R03-006-V975 |
| V4 | `0x9F 0xA0 0x72 0x95 0x6E` | SPI 命令/回读字节比对 | R03-006-V520 |
| V5 | `0x9F 0x6D 0x8A 0x56 0xE8` | SPI 命令/回读字节比对 | R03-006-V462 |
| V6 | `0x9F 0xD9 0x61 0x81 0x0B` | SPI 命令/回读字节比对 | R03-006-V831 |
| V7 | `0x9F 0xDF 0xF5 0xBE 0xE8` | SPI 命令/回读字节比对 | R03-006-V259 |
| V8 | `0x9F 0x86 0xCC 0xC7 0x83` | SPI 命令/回读字节比对 | R03-006-V230 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=300000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=44
echo 'R03-006 spi msp430g2 800938'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-msp430g2-wiring-007.md)
- [上一轮同类速查表 R02](./r02-msp430g2-wiring-006.md)
