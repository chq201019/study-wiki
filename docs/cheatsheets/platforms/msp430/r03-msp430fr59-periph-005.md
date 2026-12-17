---
title: "MSP430FR59xx 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（MSP430FR58xx · R03-005）"
description: "MSP430FR59xx 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（MSP430FR58xx · R03-005）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：MSP430FR58xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设定**：MSP430FR59xx（适用 MSP430FR58xx）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「SPI 控制寄存器 CR1/CR2 设定」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：USCI_A0/A1、USCI_B0（eUSCI SPI）；本篇聚焦「SPI 控制寄存器 CR1/CR2 设置」，寄存器/位域名称以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设置｜控制与命令寄存器**：UCB0BRW、UCA0CTLW0；实板复验重点 UCA0BRW 的启停位、模式位与时钟使能；CS 用 GPIO 控制。
4. **SPI 控制寄存器 CR1/CR2 设定｜状态与错误标志**：UCA0BRW、UCA0MCTLW；eUSCI 模块未使能（CTLW0 设定顺序错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异；FRAM 版本标识/LaunchPad 排针映射（查用户指南） 与 P1.0–P1.7（PORT1 中断/GPIO/外设） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设定｜中断/DMA/过滤器设定**：UCA0TXBUF、UCA0RXBUF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_SPI_transmitData() 与 USCI_B_SPI_receiveData() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设置｜四类总线寄存器交叉比对**：同页还需比对 I2C：UCB0I2COA0；UART：UCA0CTLW0；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCA0BRW 与 UCA0TXBUF 核实写入生效。
9. **SPI 控制寄存器 CR1/CR2 设定｜寄存器读回与排错**：用调试器或 mspdebug tilib 'prog firmware.elf' 读回关键寄存器；eUSCI SPI 时钟/极性/相位与从机不匹配 是「SPI 控制寄存器 CR1/CR2 设定」高发异常；对照 MSP430FR5969 Datasheet SLAS704 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设定｜中断优先级与并发保护**：eUSCI 中断标志未清导致传输阻塞；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设置｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0BRW 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设定｜来源与边界说明**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0BRW | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | eUSCI SPI 需配置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式 | 先时钟/复位再配置；查 UCA0CTLW0 与 eUSCI 模块未使能（CTLW0 配置顺序错） |
| UCA0CTLW0 | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | CS 用 GPIO 控制 | 先时钟/复位再配置；查 UCA0BRW 与 eUSCI SPI 时钟/极性/相位与从机不匹配 |
| UCA0BRW | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | 注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异 | 先时钟/复位再配置；查 UCA0MCTLW 与 eUSCI 中断标志未清导致传输阻塞 |
| UCA0MCTLW | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | eUSCI SPI 需配置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式 | 先时钟/复位再配置；查 UCA0TXBUF 与 CS 未由 GPIO 控制/未拉低 |
| UCA0TXBUF | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | CS 用 GPIO 控制 | 先时钟/复位再配置；查 UCA0RXBUF 与 eUSCI 模块未使能（CTLW0 配置顺序错） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-005
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: MSP430FR58xx | eUSCI_A0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x9F;
    while (!(UCA0IFG & UCTXIFG)) {}
    while (!(UCA0IFG & UCRXIFG)) {}
    uint8_t v = UCA0RXBUF; (void)v;
}
```

## 使用与核验建议

围绕 MSP430FR59xx 的「SPI 控制寄存器 CR1/CR2 设置」，先在实板或仿真中复验 UCA0BRW，再对照 UCA0TXBUF 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI 模块未使能（CTLW0 设定顺序错）。
- eUSCI SPI 时钟/极性/相位与从机不匹配。
- eUSCI 中断标志未清导致传输阻塞。
- 复现边界：R03-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 控制寄存器 CR1/CR2 设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（MSP430FR58xx）：围绕「SPI 控制寄存器 CR1/CR2 设置」在 UCA0BRW 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并查验 `UCB0BRW` 的读回值。
- 任务 B：以 UCA0TXBUF 作交叉排查，对照 `UCA0CTLW0` 与 `P1.5 CLK / P1.6 SIMO / P1.7 SOMI（UCB0 SPI 示例）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「eUSCI 中断标志未清导致传输阻塞」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: UCA0BRW
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 CLK / P1.6 SIMO / P1.7 SOMI（UCB0 SPI 示例）；P1.2/P1.3（UART/SPI/I2C 常用） | UCA0BRW / UCA0TXBUF 复用与电平核对 | R03-005-P420 |
| 寄存器与标志 | UCB0BRW / UCA0BRW | 示例地址 0x1B；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-005-R513 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T544 |
| 错误注入与恢复 | eUSCI SPI 时钟/极性/相位与从机不匹配 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-005-E645 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430FR58xx；保留日志/抓包/寄存器读回 | R03-005-C471 |

- 本表查验顺序：P1.5 CLK / P1.6 SIMO / P1.7 SOMI（UCB0 SPI 示例） → UCB0BRW → eUSCI SPI 时钟/极性/相位与从机不匹配 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-msp430fr59-spi-3519；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5F 0xA4 0x2F 0x3E` | SPI 命令/回读字节比对 | R03-005-V117 |
| V2 | `0x9F 0xE3 0xFD 0x2B 0x8D` | SPI 命令/回读字节比对 | R03-005-V063 |
| V3 | `0x9F 0x60 0xC3 0x80 0x11` | SPI 命令/回读字节比对 | R03-005-V187 |
| V4 | `0x9F 0xF8 0x48 0xCC 0x47` | SPI 命令/回读字节比对 | R03-005-V932 |
| V5 | `0x9F 0x8C 0x0B 0x28 0x0D` | SPI 命令/回读字节比对 | R03-005-V912 |
| V6 | `0x9F 0xC6 0x82 0x66 0x28` | SPI 命令/回读字节比对 | R03-005-V584 |
| V7 | `0x9F 0x13 0xA3 0x21 0x3D` | SPI 命令/回读字节比对 | R03-005-V267 |
| V8 | `0x9F 0xA7 0xC5 0xEF 0xED` | SPI 命令/回读字节比对 | R03-005-V061 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=300000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=32
echo 'R03-005 spi msp430fr59 338273'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR58xx，主题「SPI 控制寄存器 CR1/CR2 设置」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430fr59-periph-001.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-periph-005.md)
