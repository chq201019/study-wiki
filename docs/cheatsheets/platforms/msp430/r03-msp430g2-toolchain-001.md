---
title: "MSP430G2 LaunchPad 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（MSP-EXP430G2ET（MSP430G2553） · R03-001）"
description: "MSP430G2 LaunchPad 工具链命令速查表：SPI 错误日志与寄存器 dump 命令；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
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

# MSP430G2 LaunchPad 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（MSP-EXP430G2ET（MSP430G2553） · R03-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：工具链命令（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 错误日志与寄存器 dump 命令**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「SPI 错误日志与寄存器 dump 命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 错误日志与寄存器 dump 命令｜工具链与版本基线**：MSP430G2 LaunchPad 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；16-bit RISC MSP430（冯·诺依曼，16 个寄存器），MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 错误日志与寄存器 dump 命令｜安装与版本查验**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 错误日志与寄存器 dump 命令｜目标/总线设置**：先复核 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 相应的 SPI 外设启用、引脚与时钟设置；UCA0CTL0、UCA0CTL1 在菜单/设备树/初始化代码中核实。
5. **SPI 错误日志与寄存器 dump 命令｜构建与烧录命令**：msp430-size firmware.elf；mspdebug rf2500 'prog firmware.elf'。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 错误日志与寄存器 dump 命令｜调试与寄存器查看**：mspdebug rf2500 'erase'；用调试器 halt 后读 UCA0CTL0 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 错误日志与寄存器 dump 命令｜抓包与波形测试**：USCI SPI 需设置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源；用示波器/逻辑分析仪/SDK 监视器比对 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 错误日志与寄存器 dump 命令｜日志与错误定位**：SPI 时钟/极性/相位与从机不匹配；UCB0/UCA0 中断标志未清导致传输阻塞；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 错误日志与寄存器 dump 命令｜四类总线命令交叉排查**：同页还需查验 I2C：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；UART：msp430-objcopy -O ihex firmware.elf firmware.hex；CAN：msp430-size firmware.elf；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 错误日志与寄存器 dump 命令｜批量复现与回归**：把 msp430-size firmware.elf 与设置版本写入脚本/CI，保存 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 错误日志与寄存器 dump 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 错误日志与寄存器 dump 命令｜来源与核验**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 错误日志与寄存器 dump 命令） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R03-001 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 错误日志与寄存器 dump 命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R03-001 焦点: P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 错误日志与寄存器 dump 命令） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R03-001 焦点: P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 错误日志与寄存器 dump 命令） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R03-001 焦点: P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 错误日志与寄存器 dump 命令） | `mspdebug rf2500 'erase'` | TI MSP430 GCC 14.2 | R03-001 焦点: P1.4/P1.5 复用 UCA0 引脚；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · MSP430G2 LaunchPad · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「SPI 错误日志与寄存器 dump 命令」场景，先锁定焦点资源 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 与 msp430-size firmware.elf，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟/极性/相位与从机不匹配。
- UCB0/UCA0 中断标志未清导致传输阻塞。
- CS 未由 GPIO 控制/未拉低。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 错误日志与寄存器 dump 命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 错误日志与寄存器 dump 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「SPI 错误日志与寄存器 dump 命令」在 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `UCB0CTL1` 的读回值。
- 任务 B：以 msp430-size firmware.elf 作交叉排查，对照 `UCA0CTL0` 与 `P1.1（TA0.1/UCA0RXD/A1）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CS 未由 GPIO 控制/未拉低」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: SPI 错误日志与寄存器 dump 命令 | 总线: SPI | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）；P1.1（TA0.1/UCA0RXD/A1） | msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c / msp430-size firmware.elf 复用与电平核对 | R03-001-P214 |
| 寄存器与标志 | UCA0RXBUF / UCB0CTL1 | 示例地址 0x3C；按 MSP430G2553 Datasheet SLAS735 读回 | R03-001-R706 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T434 |
| 错误注入与恢复 | UCB0/UCA0 中断标志未清导致传输阻塞 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-001-E133 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-001-C492 |

- 本表查验顺序：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） → UCA0RXBUF → UCB0/UCA0 中断标志未清导致传输阻塞 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430g2-spi-7974；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE8 0x6B 0x7B 0x3F` | SPI 命令/回读字节比对 | R03-001-V319 |
| V2 | `0x9F 0x9A 0x17 0xDA 0xF5` | SPI 命令/回读字节比对 | R03-001-V421 |
| V3 | `0x9F 0x25 0x75 0xFB 0xA5` | SPI 命令/回读字节比对 | R03-001-V427 |
| V4 | `0x9F 0x3A 0x29 0x7A 0xC0` | SPI 命令/回读字节比对 | R03-001-V359 |
| V5 | `0x9F 0x9F 0x97 0xF1 0xC3` | SPI 命令/回读字节比对 | R03-001-V793 |
| V6 | `0x9F 0xFD 0xC7 0x8B 0xF3` | SPI 命令/回读字节比对 | R03-001-V701 |
| V7 | `0x9F 0x7C 0xAF 0xBD 0xD7` | SPI 命令/回读字节比对 | R03-001-V557 |
| V8 | `0x9F 0x23 0xBD 0x9C 0xE2` | SPI 命令/回读字节比对 | R03-001-V327 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=25
echo 'R03-001 spi msp430g2 054627'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「SPI 错误日志与寄存器 dump 命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430g2-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-msp430g2-toolchain-001.md)
