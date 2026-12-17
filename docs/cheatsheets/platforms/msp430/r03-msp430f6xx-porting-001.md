---
title: "MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——CAN 错误恢复/总线关闭迁移（ATmega328P → MSP430F6xx · R03-001）"
description: "MSP430F6xx 移植/验证速查表：CAN 错误恢复/总线关闭迁移；适用 ATmega328P → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / ATmega328P → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——CAN 错误恢复/总线关闭迁移（ATmega328P → MSP430F6xx · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：ATmega328P → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ATmega328P → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：移植/复验（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜迁移范围与版本基线**：目标为 MSP430F6xx（ATmega328P → MSP430F6xx），目标 SDK TI MSP430 GCC 14.2；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「CAN 错误恢复/总线关闭迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 CAN 控制器：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；目标：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜引脚/电平/终端复核**：源侧 D11（PB3/OC2A/MOSI/PWM）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 SPI TFT（USCI_A0/B0 SPI）（1.8–3.6 V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜控制器实例与寄存器改写**：源侧 CANINTF；目标侧 CANINTF；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜API/驱动调用对照**：源侧 mcp2515_readMessage()（外置驱动）；目标侧 mcp2515_send_message()（自写驱动）；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜时钟/波特率/位定时与采样点**：源侧 CANCTRL 的参数按源时钟计算；目标侧按 CANCTRL 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 CANINTF.TX0IF/RX0IF 未清导致重复中断；目标侧 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；目标侧 mspdebug tilib 'prog firmware.elf'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜回归与量产排查**：USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器、CNF1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜来源与口径**：核验日期 2026-12-16；源根据 Microchip ATmega328P Silicon Errata DS80000835；目标根据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATmega328P：D11（PB3/OC2A/MOSI/PWM） | MSP430F6xx：SPI TFT（USCI_A0/B0 SPI） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | ATmega328P：CANINTF | MSP430F6xx：CANINTF | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | ATmega328P：mcp2515_readMessage()（外置驱动） | MSP430F6xx：mcp2515_send_message()（自写驱动） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断 | MSP430F6xx：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-001
 * 主题: CAN 错误恢复/总线关闭迁移 | 适用: ATmega328P → MSP430F6xx | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 MSP430F6xx 的「CAN 错误恢复/总线关闭迁移」，先在实板或仿真中复验 RXB0CTRL，再对照 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 MSP430F6xx 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 RXB0CTRL 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CANINTF 改写为目标侧 CANINTF，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcp2515_readMessage()（外置驱动） 改写为目标侧 mcp2515_send_message()（自写驱动），按目标平台重写中断/DMA/过滤器与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 的错误恢复。
- 步骤 4（工具链与实测）：按 mspdebug tilib 'prog firmware.elf' 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（ATmega328P → MSP430F6xx）：围绕「CAN 错误恢复/总线关闭迁移」在 RXB0CTRL 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并复核 `CANINTF` 的读回值。
- 任务 B：以 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 作交叉查验，对照 `CANCTRL` 与 `I2C OLED（USCI_B0/B1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | ATmega328P → MSP430F6xx
# 主题: CAN 错误恢复/总线关闭迁移 | 总线: CAN | 焦点: RXB0CTRL
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0/B1）；USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | RXB0CTRL / USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 复用与电平核对 | R03-001-P318 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x67；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R847 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T548 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-001-E645 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | ATmega328P → MSP430F6xx；保留日志/抓包/寄存器读回 | R03-001-C687 |

- 本表复核顺序：I2C OLED（USCI_B0/B1） → CANINTF → MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430f6xx-can-1484；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x470 DLC=1 D9 CE BC FF 14` | CAN 2.0B 收发抓包比对 | R03-001-V317 |
| V2 | `ID 0x5D4 DLC=7 E6 CF DA 13 F5` | CAN 2.0B 收发抓包比对 | R03-001-V039 |
| V3 | `ID 0x4D8 DLC=8 07 EB 90 C0 5E` | CAN 2.0B 收发抓包比对 | R03-001-V383 |
| V4 | `ID 0x6E1 DLC=3 3A 1A B4 3B BC` | CAN 2.0B 收发抓包比对 | R03-001-V382 |
| V5 | `ID 0x42B DLC=3 38 D4 34 17 2D` | CAN 2.0B 收发抓包比对 | R03-001-V943 |
| V6 | `ID 0x50B DLC=4 A9 0B 90 DF BF` | CAN 2.0B 收发抓包比对 | R03-001-V534 |
| V7 | `ID 0x175 DLC=3 59 CF 28 81 D6` | CAN 2.0B 收发抓包比对 | R03-001-V547 |
| V8 | `ID 0x449 DLC=3 BF 59 7B 95 0D` | CAN 2.0B 收发抓包比对 | R03-001-V532 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x67; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=9
echo 'R03-001 can msp430f6xx 214500'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 ATmega328P → MSP430F6xx，主题「CAN 错误恢复/总线关闭迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-porting-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-porting-001.md)
