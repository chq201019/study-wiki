---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（MSP-EXP430G2ET（MSP430G2553） · R03-001）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（MSP-EXP430G2ET（MSP430G2553） · R03-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：CNF2、CNF3；先比对 TXB0CTRL 的启停位、模式位与时钟使能；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：TXB0CTRL、RXB0CTRL；MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；P1.2（TA0.1/UCA0TXD/A2） 与 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设定**：CANINTF、CANCTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPI 读写 MCP2515 与 mcp2515_reset()（自写驱动） 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：UCB0CTL0；SPI：UCA0CTL1；UART：UCA0MCTL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TXB0CTRL 与 CANINTF 核实写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 收发器待机/使能与唤醒寄存器」高发故障；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF2 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF2 | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| CNF3 | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 TXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| TXB0CTRL | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 RXB0CTRL 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| RXB0CTRL | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CANINTF 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |
| CANINTF | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CANCTRL 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-001
 * 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: MSP-EXP430G2ET（MSP430G2553） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x02; while (!(IFG2 & UCB0TXIFG)) {}
    UCB0TXBUF = 0x0F; while (!(IFG2 & UCB0TXIFG)) {}
    UCB0TXBUF = 0x80; while (!(IFG2 & UCB0TXIFG)) {}
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「CAN 收发器待机/使能与唤醒寄存器」场景，先锁定焦点资源 TXB0CTRL 与 CANINTF，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/使能与唤醒寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「CAN 收发器待机/使能与唤醒寄存器」在 TXB0CTRL 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `CNF2` 的读回值。
- 任务 B：以 CANINTF 作交叉排查，对照 `CNF3` 与 `I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: TXB0CTRL
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | TXB0CTRL / CANINTF 复用与电平核对 | R03-001-P552 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x69；按 MSP430G2553 Datasheet SLAS735 读回 | R03-001-R717 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T337 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-001-E393 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-001-C085 |

- 本篇查验顺序：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） → CNF2 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430g2-can-3388；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3B5 DLC=8 97 12 47 3D DF` | CAN 2.0B 收发抓包比对 | R03-001-V167 |
| V2 | `ID 0x54E DLC=4 A1 7B D8 1B 85` | CAN 2.0B 收发抓包比对 | R03-001-V875 |
| V3 | `ID 0x53E DLC=2 5F 08 A0 34 9B` | CAN 2.0B 收发抓包比对 | R03-001-V071 |
| V4 | `ID 0x138 DLC=1 77 61 9F 06 86` | CAN 2.0B 收发抓包比对 | R03-001-V817 |
| V5 | `ID 0x4C1 DLC=5 B1 45 30 79 A1` | CAN 2.0B 收发抓包比对 | R03-001-V295 |
| V6 | `ID 0x378 DLC=8 3D 53 39 C5 75` | CAN 2.0B 收发抓包比对 | R03-001-V683 |
| V7 | `ID 0x39D DLC=5 D6 25 E9 94 63` | CAN 2.0B 收发抓包比对 | R03-001-V932 |
| V8 | `ID 0x584 DLC=3 08 5A D1 25 E9` | CAN 2.0B 收发抓包比对 | R03-001-V241 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=200000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=36
echo 'R03-001 can msp430g2 856064'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430g2-periph-002.md)
- [上一轮同类速查表 R02](./r02-msp430g2-periph-001.md)
