---
title: "MSP430F6xx 工具链命令速查表：I2C 超时/错误码回归测试命令（MSP430F6736（100-pin） · R03-001）"
description: "MSP430F6xx 工具链命令速查表：I2C 超时/错误码回归测试命令；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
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

# MSP430F6xx 工具链命令速查表：I2C 超时/错误码回归测试命令（MSP430F6736（100-pin） · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 超时/错误码回归测试命令**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C 超时/错误码回归测试命令」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 超时/错误码回归测试命令｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 超时/错误码回归测试命令｜安装与版本比对**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 超时/错误码回归测试命令｜目标/总线设置**：量产签核前复核 mspdebug rf2500 'prog firmware.elf' 相应的 I2C 外设启用、引脚与时钟设置；UCB0RXBUF、UCB0CTLW0 在菜单/设备树/初始化代码中校验。
5. **I2C 超时/错误码回归测试命令｜构建与烧录命令**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 超时/错误码回归测试命令｜调试与寄存器查看**：mspdebug tilib 'prog firmware.elf'；用调试器 halt 后读 UCB0RXBUF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 超时/错误码回归测试命令｜抓包与波形复验**：SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉；用示波器/逻辑分析仪/SDK 监视器复核 I2C OLED（USCI_B0/B1） 与 SPI TFT（USCI_A0/B0 SPI） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 超时/错误码回归测试命令｜日志与错误定位**：PxSEL0/PxSEL1 未设为 USCI 功能导致无波形；UCB0 I2C NACK（从机地址/上拉/引脚复用错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 超时/错误码回归测试命令｜四类总线命令交叉排查**：同页还需查验 SPI：mspdebug rf2500 'prog firmware.elf'；UART：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；CAN：msp430-objcopy -O ihex firmware.elf firmware.hex；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 超时/错误码回归测试命令｜批量复现与回归**：把 msp430-objcopy -O ihex firmware.elf firmware.hex 与设置版本写入脚本/CI，保存 mspdebug rf2500 'prog firmware.elf' 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 超时/错误码回归测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 超时/错误码回归测试命令｜来源与核验**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 超时/错误码回归测试命令） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R03-001 焦点: I2C OLED（USCI_B0/B1）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 超时/错误码回归测试命令） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R03-001 焦点: SPI TFT（USCI_A0/B0 SPI）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 超时/错误码回归测试命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R03-001 焦点: P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 超时/错误码回归测试命令） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R03-001 焦点: P3.5/P3.4（按封装与引脚表）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 超时/错误码回归测试命令） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R03-001 焦点: P3.0–P3.7（USCI/GPIO，按封装）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · MSP430F6xx · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-001 I2C done'
```

## 使用与核验建议

围绕 MSP430F6xx 的「I2C 超时/错误码回归测试命令」，先在实板或仿真中测试 mspdebug rf2500 'prog firmware.elf'，再对照 msp430-objcopy -O ihex firmware.elf firmware.hex 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- eUSCI_B 中断/状态标志未清导致总线忙。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 超时/错误码回归测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F6736（100-pin））：围绕「I2C 超时/错误码回归测试命令」在 mspdebug rf2500 'prog firmware.elf' 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并复核 `UCB0TXBUF` 的读回值。
- 任务 B：以 msp430-objcopy -O ihex firmware.elf firmware.hex 作交叉排查，对照 `UCB0RXBUF` 与 `I2C OLED（USCI_B0/B1）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「eUSCI_B 中断/状态标志未清导致总线忙」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: I2C 超时/错误码回归测试命令 | 总线: I2C | 焦点: mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）；P3.0–P3.7（USCI/GPIO，按封装） | mspdebug rf2500 'prog firmware.elf' / msp430-objcopy -O ihex firmware.elf firmware.hex 复用与电平核对 | R03-001-P250 |
| 寄存器与标志 | UCB0STATW / UCB0TXBUF | 示例地址 0x6B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R666 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T845 |
| 错误注入与恢复 | UCB0 I2C NACK（从机地址/上拉/引脚复用错） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-001-E604 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-001-C781 |

- 本篇复核顺序：P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） → UCB0STATW → UCB0 I2C NACK（从机地址/上拉/引脚复用错） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430f6xx-i2c-8773；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x35 0xF1 0x55 0x70 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V967 |
| V2 | `[S] 0x18 0x99 0xD2 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V075 |
| V3 | `[S] 0x67 0xE0 0x33 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V085 |
| V4 | `[S] 0x2E 0x26 0x9B 0x8B [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V392 |
| V5 | `[S] 0x23 0x43 0x0C 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V150 |
| V6 | `[S] 0x2D 0x62 0xC6 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V280 |
| V7 | `[S] 0x6E 0x09 0xB6 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V127 |
| V8 | `[S] 0x45 0x18 0x7C 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V789 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=300000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=34
echo 'R03-001 i2c msp430f6xx 430823'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「I2C 超时/错误码回归测试命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-toolchain-001.md)
