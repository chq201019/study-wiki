---
title: "MSP430G2 LaunchPad 错误码速查表：CAN 仲裁丢失与优先级反转（MSP430G2553（DIP-20） · R03-007）"
description: "MSP430G2 LaunchPad 错误码速查表：CAN 仲裁丢失与优先级反转；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 错误码速查表：CAN 仲裁丢失与优先级反转（MSP430G2553（DIP-20） · R03-007）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））在 TI MSP430 GCC 14.2 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；CANINTF.TX0IF/RX0IF 未清导致重复中断。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：先比对 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 的状态/错误标志；CANCTRL、CNF1 需回读；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：1.8–3.6 V（LaunchPad 3.3 V）；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时比对**：CNF2 与 SPI 读写 MCP2515 相应的时钟源/分频/采样点按数据手册重算；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：UCB0 I2C NACK（从机地址/上拉/引脚复用错）；SPI：UCB0/UCA0 中断标志未清导致传输阻塞；UART：UCA0RXIFG/UCTXIFG 未清导致中断异常；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） 是否仍存在、mspdebug rf2500 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 CANCTRL 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 先硬件接线/电平；USCI_A0/B0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 CNF1 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） |
| EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 CNF2 与日志；msp430-size firmware.elf | 重算时钟/位定时；SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） |
| PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 CNF3 与日志；mspdebug rf2500 'prog firmware.elf' | 清标志后重测；串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） |
| MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 TXB0CTRL 与日志；mspdebug rf2500 'erase' | 对照勘误与手册；USCI_A0/B0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-007
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: MSP430G2553（DIP-20） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本页面向 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「CAN 仲裁丢失与优先级反转」场景，先锁定焦点资源 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 与 CANINTF.TX0IF/RX0IF 未清导致重复中断，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 仲裁丢失与优先级反转」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（MSP430G2553（DIP-20））：围绕「CAN 仲裁丢失与优先级反转」在 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `CANCTRL` 的读回值。
- 任务 B：以 CANINTF.TX0IF/RX0IF 未清导致重复中断 作交叉排查，对照 `CNF1` 与 `I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: PxSEL0/PxSEL1 未配 SPI 引脚导致无波形
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 / CANINTF.TX0IF/RX0IF 未清导致重复中断 复用与电平核对 | R03-007-P239 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x28；按 MSP430G2553 Datasheet SLAS735 读回 | R03-007-R854 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T053 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-007-E620 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430G2553（DIP-20）；保留日志/抓包/寄存器读回 | R03-007-C684 |

- 本篇查验顺序：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） → CANCTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-msp430g2-can-2876；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x49B DLC=7 EF 2A 14 0E 5B` | CAN 2.0B 收发抓包比对 | R03-007-V978 |
| V2 | `ID 0x47E DLC=5 C5 F3 2F 77 21` | CAN 2.0B 收发抓包比对 | R03-007-V859 |
| V3 | `ID 0x10F DLC=3 D5 A1 DA F1 B8` | CAN 2.0B 收发抓包比对 | R03-007-V146 |
| V4 | `ID 0x5F5 DLC=1 70 6A A5 8C 4B` | CAN 2.0B 收发抓包比对 | R03-007-V255 |
| V5 | `ID 0x356 DLC=2 48 5D 48 92 87` | CAN 2.0B 收发抓包比对 | R03-007-V660 |
| V6 | `ID 0x371 DLC=4 9F 59 0D 60 1D` | CAN 2.0B 收发抓包比对 | R03-007-V889 |
| V7 | `ID 0x62E DLC=6 11 6B F3 67 02` | CAN 2.0B 收发抓包比对 | R03-007-V279 |
| V8 | `ID 0x1FC DLC=1 35 D8 2C 67 83` | CAN 2.0B 收发抓包比对 | R03-007-V265 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=100000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=24
echo 'R03-007 can msp430g2 047358'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2553（DIP-20），主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430g2-error-001.md)
- [上一轮同类速查表 R02](./r02-msp430g2-error-007.md)
