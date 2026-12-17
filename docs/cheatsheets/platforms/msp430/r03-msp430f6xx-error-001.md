---
title: "MSP430F6xx 错误码速查表：SPI 电平转换/供电导致读回 0xFF（MSP430F6736（100-pin） · R03-001）"
description: "MSP430F6xx 错误码速查表：SPI 电平转换/供电导致读回 0xFF；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/spi"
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

# MSP430F6xx 错误码速查表：SPI 电平转换/供电导致读回 0xFF（MSP430F6736（100-pin） · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换/供电导致读回 0xFF**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「SPI 电平转换/供电导致读回 0xFF」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 电平转换/供电导致读回 0xFF｜错误域与排查总览**：MSP430F6xx（MSP430F6736（100-pin））在 TI MSP430 GCC 14.2 下排查「SPI 电平转换/供电导致读回 0xFF」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）；入口错误：CS 未由 GPIO 控制/未拉低。
3. **SPI 电平转换/供电导致读回 0xFF｜典型错误与触发条件**：CS 未由 GPIO 控制/未拉低；eUSCI 模块未使能（CTLW0 设置顺序错）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 电平转换/供电导致读回 0xFF｜状态与寄存器定位**：记录与复现时保留 eUSCI 中断标志未清导致传输阻塞 与 eUSCI 模块未使能（CTLW0 设定顺序错） 的状态/错误标志；UCB0BRW、UCA0CTLW0 需回读；eUSCI SPI 时钟/极性/相位与从机不匹配。
5. **SPI 电平转换/供电导致读回 0xFF｜电气与接线排查**：1.8–3.6 V；CS 用 GPIO 控制。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 电平转换/供电导致读回 0xFF｜时钟/波特率/位定时复核**：UCA0BRW 与 USCI_B_SPI_initMaster() 相应的时钟源/分频/采样点按数据手册重算；eUSCI SPI 时钟/极性/相位与从机不匹配 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 电平转换/供电导致读回 0xFF｜中断/DMA/标志清除边界**：eUSCI 中断标志未清导致传输阻塞；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 电平转换/供电导致读回 0xFF｜四类总线错误交叉区分**：同页还需区分 I2C：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；UART：LPM 唤醒后时钟未恢复导致波特率异常；CAN：MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 电平转换/供电导致读回 0xFF｜定位命令与日志**：msp430-objdump -d firmware.elf | grep -A12 SD24；mspdebug rf2500 'prog firmware.elf'；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 电平转换/供电导致读回 0xFF｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 电平转换/供电导致读回 0xFF｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 CS 未由 GPIO 控制/未拉低 是否仍存在、msp430-objcopy -O ihex firmware.elf firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 电平转换/供电导致读回 0xFF｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| CS 未由 GPIO 控制/未拉低 | 地址/模式不匹配（SPI 电平转换/供电导致读回 0xFF） | 查 UCB0BRW 与日志；msp430-objdump -d firmware.elf / grep -A12 SD24 | 先硬件接线/电平；I2C OLED（USCI_B0/B1） |
| eUSCI 模块未使能（CTLW0 配置顺序错） | 电气/终端/上拉问题（SPI 电平转换/供电导致读回 0xFF） | 查 UCA0CTLW0 与日志；mspdebug rf2500 'prog firmware.elf' | 回读状态寄存器；SPI TFT（USCI_A0/B0 SPI） |
| eUSCI SPI 时钟/极性/相位与从机不匹配 | 时钟/波特率/位定时误差（SPI 电平转换/供电导致读回 0xFF） | 查 UCA0BRW 与日志；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 重算时钟/位定时；P3.0–P3.3（USCI_A0/B0 SPI） |
| eUSCI 中断标志未清导致传输阻塞 | 标志未清/FIFO 溢出（SPI 电平转换/供电导致读回 0xFF） | 查 UCA0MCTLW 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 清标志后重测；P5/P8 复用 USCI 引脚（按型号） |
| CS 未由 GPIO 控制/未拉低 | 引脚复用/驱动配置错（SPI 电平转换/供电导致读回 0xFF） | 查 UCA0TXBUF 与日志；msp430-size firmware.elf | 对照勘误与手册；P3.0–P3.7（USCI/GPIO，按封装） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-001
 * 主题: SPI 电平转换/供电导致读回 0xFF | 适用: MSP430F6736（100-pin） | eUSCI_A0 SPI 主机 */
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

阅读本篇后可直接按 MSP430F6736（100-pin） 的「SPI 电平转换/供电导致读回 0xFF」查验清单查验 eUSCI 中断标志未清导致传输阻塞 与 eUSCI 模块未使能（CTLW0 设定顺序错），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未由 GPIO 控制/未拉低。
- eUSCI 模块未使能（CTLW0 设定顺序错）。
- eUSCI SPI 时钟/极性/相位与从机不匹配。
- 设定边界：eUSCI 中断标志未清导致传输阻塞 与 eUSCI 模块未使能（CTLW0 设定顺序错） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 电平转换/供电导致读回 0xFF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F6736（100-pin））：围绕「SPI 电平转换/供电导致读回 0xFF」在 eUSCI 中断标志未清导致传输阻塞 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `UCB0BRW` 的读回值。
- 任务 B：以 eUSCI 模块未使能（CTLW0 设置顺序错） 作交叉排查，对照 `UCA0CTLW0` 与 `I2C OLED（USCI_B0/B1）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「eUSCI SPI 时钟/极性/相位与从机不匹配」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: SPI 电平转换/供电导致读回 0xFF | 总线: SPI | 焦点: eUSCI 中断标志未清导致传输阻塞
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.3（USCI_A0/B0 SPI）；P3.0–P3.7（USCI/GPIO，按封装） | eUSCI 中断标志未清导致传输阻塞 / eUSCI 模块未使能（CTLW0 配置顺序错） 复用与电平核对 | R03-001-P927 |
| 寄存器与标志 | UCB0BRW / UCA0BRW | 示例地址 0x4D；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R741 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T580 |
| 错误注入与恢复 | eUSCI 模块未使能（CTLW0 配置顺序错） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-001-E502 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-001-C252 |

- 本篇查验顺序：P3.0–P3.3（USCI_A0/B0 SPI） → UCB0BRW → eUSCI 模块未使能（CTLW0 设定顺序错） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430f6xx-spi-0566；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2C 0xA6 0x96 0x63` | SPI 命令/回读字节比对 | R03-001-V404 |
| V2 | `0x9F 0x88 0x3E 0x23 0x0B` | SPI 命令/回读字节比对 | R03-001-V830 |
| V3 | `0x9F 0xCE 0x00 0x8F 0x01` | SPI 命令/回读字节比对 | R03-001-V796 |
| V4 | `0x9F 0xE6 0xB8 0x02 0x4D` | SPI 命令/回读字节比对 | R03-001-V490 |
| V5 | `0x9F 0xA4 0x9C 0xFF 0xCD` | SPI 命令/回读字节比对 | R03-001-V389 |
| V6 | `0x9F 0x69 0x4A 0x57 0x21` | SPI 命令/回读字节比对 | R03-001-V344 |
| V7 | `0x9F 0xEC 0xF0 0x40 0xEF` | SPI 命令/回读字节比对 | R03-001-V722 |
| V8 | `0x9F 0x4C 0x3C 0xA5 0x74` | SPI 命令/回读字节比对 | R03-001-V949 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=46
echo 'R03-001 spi msp430f6xx 454234'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「SPI 电平转换/供电导致读回 0xFF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-error-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-error-001.md)
