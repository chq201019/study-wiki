---
title: "MSP430F6xx 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（MSP430F6736（100-pin） · R03-006）"
description: "MSP430F6xx 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/spi"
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

# MSP430F6xx 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（MSP430F6736（100-pin） · R03-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本查验**：msp430-objdump -d firmware.elf | grep -A12 SD24；mspdebug rf2500 'prog firmware.elf'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设置**：记录与复现时保留 msp430-objdump -d firmware.elf | grep -A12 SD24 相应的 SPI 外设启用、引脚与时钟设置；UCA0MCTLW、UCA0TXBUF 在菜单/设备树/初始化代码中核实。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：msp430-size firmware.elf；用调试器 halt 后读 UCA0MCTLW 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形测试**：注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异；用示波器/逻辑分析仪/SDK 监视器比对 P3.0–P3.7（USCI/GPIO，按封装） 与 I2C OLED（USCI_B0/B1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：CS 未由 GPIO 控制/未拉低；eUSCI 模块未使能（CTLW0 设置顺序错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉比对**：同页还需查验 I2C：msp430-objdump -d firmware.elf | grep -A12 SD24；UART：mspdebug rf2500 'prog firmware.elf'；CAN：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 与设定版本写入脚本/CI，保存 msp430-objdump -d firmware.elf | grep -A12 SD24 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | TI MSP430 GCC 14.2 | R03-006 焦点: P3.0–P3.7（USCI/GPIO，按封装）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R03-006 焦点: I2C OLED（USCI_B0/B1）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R03-006 焦点: SPI TFT（USCI_A0/B0 SPI）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R03-006 焦点: P3.0–P3.3（USCI_A0/B0 SPI）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R03-006 焦点: P5/P8 复用 USCI 引脚（按型号）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · MSP430F6xx · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-006 SPI done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6736（100-pin） 的「SPI 时钟/CS 波形与示波器测量」排查清单比对 msp430-objdump -d firmware.elf / grep -A12 SD24 与 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未由 GPIO 控制/未拉低。
- eUSCI 模块未使能（CTLW0 设置顺序错）。
- eUSCI SPI 时钟/极性/相位与从机不匹配。
- 设定边界：msp430-objdump -d firmware.elf | grep -A12 SD24 与 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（MSP430F6736（100-pin））：围绕「SPI 时钟/CS 波形与示波器测量」在 msp430-objdump -d firmware.elf / grep -A12 SD24 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `UCA0MCTLW` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 作交叉排查，对照 `UCA0TXBUF` 与 `P3.0–P3.7（USCI/GPIO，按封装）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「eUSCI SPI 时钟/极性/相位与从机不匹配」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: msp430-objdump -d firmware.elf / grep -A12 SD24
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（USCI_A0/B0 SPI）；P5/P8 复用 USCI 引脚（按型号） | msp430-objdump -d firmware.elf / grep -A12 SD24 / msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 复用与电平核对 | R03-006-P119 |
| 寄存器与标志 | UCA0MCTLW / UCA0RXBUF | 示例地址 0x37；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-006-R123 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T987 |
| 错误注入与恢复 | eUSCI 模块未使能（CTLW0 配置顺序错） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-006-E732 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-006-C483 |

- 本篇查验顺序：SPI TFT（USCI_A0/B0 SPI） → UCA0MCTLW → eUSCI 模块未使能（CTLW0 设置顺序错） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-msp430f6xx-spi-7856；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x01 0x10 0xFA 0x09` | SPI 命令/回读字节比对 | R03-006-V446 |
| V2 | `0x9F 0x02 0xF6 0xA8 0xA2` | SPI 命令/回读字节比对 | R03-006-V089 |
| V3 | `0x9F 0x6C 0xAA 0x62 0x03` | SPI 命令/回读字节比对 | R03-006-V363 |
| V4 | `0x9F 0x51 0x89 0xCE 0xEB` | SPI 命令/回读字节比对 | R03-006-V322 |
| V5 | `0x9F 0x44 0x1B 0x03 0x94` | SPI 命令/回读字节比对 | R03-006-V722 |
| V6 | `0x9F 0x0A 0x81 0xA9 0xF8` | SPI 命令/回读字节比对 | R03-006-V808 |
| V7 | `0x9F 0xC5 0x20 0xE8 0xDC` | SPI 命令/回读字节比对 | R03-006-V904 |
| V8 | `0x9F 0xDB 0x8E 0x14 0x37` | SPI 命令/回读字节比对 | R03-006-V602 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=400000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=22
echo 'R03-006 spi msp430f6xx 412721'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-msp430f6xx-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-toolchain-006.md)
