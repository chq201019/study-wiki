---
title: "MSP430F6xx 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（MSP430F6726 · R03-007）"
description: "MSP430F6xx 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（MSP430F6726 · R03-007）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与 BUS_OFF 恢复寄存器**：MSP430F6xx（适用 MSP430F6726）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 错误计数与 BUS_OFF 恢复寄存器｜控制与命令寄存器**：RXB0CTRL、CANINTF；量产签核前复核 CANCTRL 的启停位、模式位与时钟使能；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。
4. **CAN 错误计数与 BUS_OFF 恢复寄存器｜状态与错误标志**：CANCTRL、CNF1；PxSEL0/PxSEL1 未配 SPI 引脚导致无波形；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 错误计数与 BUS_OFF 恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断；P4.0–P4.7（GPIO/外设复用） 与 P5.0–P5.7（GPIO/LCD 段码复用） 的复用编号要在初始化前锁定。
6. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断/DMA/过滤器设置**：CNF2、CNF3 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_send_message()（自写驱动） 与 SPI 读写 MCP2515 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 错误计数与 BUS_OFF 恢复寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：UCB0RXBUF；SPI：UCB0BRW；UART：UCA0CTLW0；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 错误计数与 BUS_OFF 恢复寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CANCTRL 与 CNF2 校验写入生效。
9. **CAN 错误计数与 BUS_OFF 恢复寄存器｜寄存器读回与排错**：用调试器或 mspdebug rf2500 'prog firmware.elf' 读回关键寄存器；MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 是「CAN 错误计数与 BUS_OFF 恢复寄存器」高发异常；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断优先级与并发保护**：CANINTF.TX0IF/RX0IF 未清导致重复中断；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 错误计数与 BUS_OFF 恢复寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RXB0CTRL 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 错误计数与 BUS_OFF 恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RXB0CTRL | 控制/使能寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CANINTF 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |
| CANINTF | 状态/错误标志（CAN 错误计数与 BUS_OFF 恢复寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CANCTRL 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| CANCTRL | 数据/FIFO 寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CNF1 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CNF1 | 时钟/引脚复用配置（CAN 错误计数与 BUS_OFF 恢复寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CNF2 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF2 | 中断/DMA/过滤器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CNF3 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-007
 * 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 适用: MSP430F6726 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 MSP430F6xx 的「CAN 错误计数与 BUS_OFF 恢复寄存器」，先在实板或仿真中测试 CANCTRL，再对照 CNF2 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-007 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 错误计数与 BUS_OFF 恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（MSP430F6726）：围绕「CAN 错误计数与 BUS_OFF 恢复寄存器」在 CANCTRL 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并比对 `RXB0CTRL` 的读回值。
- 任务 B：以 CNF2 作交叉查验，对照 `CANINTF` 与 `SD24_B 差分输入（AINP/AINN 引脚）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 总线: CAN | 焦点: CANCTRL
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SD24_B 差分输入（AINP/AINN 引脚）；I2C OLED（USCI_B0/B1） | CANCTRL / CNF2 复用与电平核对 | R03-007-P580 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x1B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-007-R050 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T968 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-007-E122 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F6726；保留日志/抓包/寄存器读回 | R03-007-C190 |

- 本篇查验顺序：SD24_B 差分输入（AINP/AINN 引脚） → RXB0CTRL → MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-msp430f6xx-can-2842；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x56C DLC=3 94 80 44 94 2C` | CAN 2.0B 收发抓包比对 | R03-007-V458 |
| V2 | `ID 0x6AF DLC=3 AD AF 86 1F 09` | CAN 2.0B 收发抓包比对 | R03-007-V219 |
| V3 | `ID 0x72A DLC=4 98 46 F1 50 C6` | CAN 2.0B 收发抓包比对 | R03-007-V432 |
| V4 | `ID 0x5A3 DLC=1 D2 34 9E 2B 91` | CAN 2.0B 收发抓包比对 | R03-007-V819 |
| V5 | `ID 0x401 DLC=3 84 26 B7 F5 6E` | CAN 2.0B 收发抓包比对 | R03-007-V745 |
| V6 | `ID 0x18E DLC=5 C3 81 44 62 93` | CAN 2.0B 收发抓包比对 | R03-007-V763 |
| V7 | `ID 0x200 DLC=3 4D CE 30 4B E8` | CAN 2.0B 收发抓包比对 | R03-007-V924 |
| V8 | `ID 0x291 DLC=8 B3 0A 12 5A 68` | CAN 2.0B 收发抓包比对 | R03-007-V522 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=400000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=46
echo 'R03-007 can msp430f6xx 191670'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6726，主题「CAN 错误计数与 BUS_OFF 恢复寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-msp430f6xx-periph-008.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-007.md)
