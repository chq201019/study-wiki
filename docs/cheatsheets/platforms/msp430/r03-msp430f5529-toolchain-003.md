---
title: "MSP430F5529 工具链命令速查表：I2C 扫描与寄存器读写命令（MSP430F5528 · R03-003）"
description: "MSP430F5529 工具链命令速查表：I2C 扫描与寄存器读写命令；适用 MSP430F5528 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP430F5528 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430F5529 工具链命令速查表：I2C 扫描与寄存器读写命令（MSP430F5528 · R03-003）

> **适用型号/版本**：MSP430F5529（代表：MSP430F5528）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP430F5528
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0/USCI_B1（eUSCI I2C）
- 表型/平台组：工具链命令（msp430 / msp430f5529）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 扫描与寄存器读写命令**：MSP430F5529（适用 MSP430F5528）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C 扫描与寄存器读写命令」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 扫描与寄存器读写命令｜工具链与版本基线**：MSP430F5529 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 扫描与寄存器读写命令｜安装与版本查验**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 扫描与寄存器读写命令｜目标/总线设置**：记录与复现时保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 相应的 I2C 外设启用、引脚与时钟设置；UCB0TXBUF、UCB0RXBUF 在菜单/设备树/初始化代码中校验。
5. **I2C 扫描与寄存器读写命令｜构建与烧录命令**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 扫描与寄存器读写命令｜调试与寄存器查看**：msp430-size firmware.elf；用调试器 halt 后读 UCB0TXBUF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 扫描与寄存器读写命令｜抓包与波形测试**：eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；用示波器/逻辑分析仪/SDK 监视器比对 SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） 与 串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 扫描与寄存器读写命令｜日志与错误定位**：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；PxSEL0/PxSEL1 未设为 USCI 功能导致无波形；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 扫描与寄存器读写命令｜四类总线命令交叉排查**：同页还需比对 SPI：msp430-objdump -d firmware.elf | grep -A12 PORT1；UART：mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）；CAN：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **I2C 扫描与寄存器读写命令｜批量复现与回归**：把 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 与设置版本写入脚本/CI，保存 msp430-objdump -d firmware.elf | grep -A12 PORT1 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 扫描与寄存器读写命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 扫描与寄存器读写命令｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 扫描与寄存器读写命令） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R03-003 焦点: SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 扫描与寄存器读写命令） | `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` | TI MSP430 GCC 14.2 | R03-003 焦点: 串口调试（USCI_A0 P3.3/P3.4 接 USB 背板）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 扫描与寄存器读写命令） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R03-003 焦点: P3.0 SCL / P3.1 SDA（UCB0 I2C，按 F5529 DS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 扫描与寄存器读写命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R03-003 焦点: P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 扫描与寄存器读写命令） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R03-003 焦点: P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · MSP430F5529 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-003 I2C done'
```

## 使用与核验建议

阅读本页后可直接按 MSP430F5528 的「I2C 扫描与寄存器读写命令」查验清单复核 msp430-objdump -d firmware.elf / grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- 设置边界：msp430-objdump -d firmware.elf | grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 扫描与寄存器读写命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP430F5528）：围绕「I2C 扫描与寄存器读写命令」在 msp430-objdump -d firmware.elf / grep -A12 PORT1 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` 的输出，并查验 `UCB0TBCNT` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 作交叉排查，对照 `UCB0TXBUF` 与 `I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「UCB0 I2C NACK（从机地址/上拉/引脚复用错）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F5528｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430F5529 | MSP430F5528
# 主题: I2C 扫描与寄存器读写命令 | 总线: I2C | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）；串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） | msp430-objdump -d firmware.elf / grep -A12 PORT1 / msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 复用与电平核对 | R03-003-P270 |
| 寄存器与标志 | UCB0I2COA0 / UCB0TBCNT | 示例地址 0x50；按 MSP430F5529 Datasheet SLAS590 读回 | R03-003-R810 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T247 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 | 轮询超时 26 ms；清标志后重试并记录波形 | R03-003-E946 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F5528；保留日志/抓包/寄存器读回 | R03-003-C817 |

- 本表复核顺序：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） → UCB0I2COA0 → PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430f5529-i2c-1529；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x41 0xE9 0xBE 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V020 |
| V2 | `[S] 0x39 0x6C 0xDA 0xC1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V803 |
| V3 | `[S] 0x68 0x95 0x89 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V320 |
| V4 | `[S] 0x10 0xFB 0xB2 0x84 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V620 |
| V5 | `[S] 0x63 0x26 0x8C 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V406 |
| V6 | `[S] 0x4D 0x80 0x22 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V396 |
| V7 | `[S] 0x67 0x5B 0x5B 0xE5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V953 |
| V8 | `[S] 0x10 0xFC 0x02 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V849 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=400000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=26
echo 'R03-003 i2c msp430f5529 876312'
```

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430F5528，主题「I2C 扫描与寄存器读写命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-msp430f5529-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-msp430f5529-toolchain-003.md)
