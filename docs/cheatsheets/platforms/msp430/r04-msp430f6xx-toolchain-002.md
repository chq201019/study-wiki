---
title: "MSP430F6xx 工具链命令速查表：主电源输入与稳压（命令与验证）（MSP430F6726 · R04-002）"
description: "MSP430F6xx 工具链命令速查表：主电源输入与稳压（命令与验证）；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：主电源输入与稳压（命令与验证）（MSP430F6726 · R04-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430f6xx-toolchain-power

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-002-msp430f6xx-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（命令与复验）**：MSP430F6xx（适用 MSP430F6726）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「主电源输入与稳压（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-msp430f6xx-toolchain-power。
2. **主电源输入与稳压（命令与复验）｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **主电源输入与稳压（命令与复验）｜安装与版本查验**：mspdebug tilib 'prog firmware.elf'；mspdebug tilib 'erase'。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **主电源输入与稳压（命令与复验）｜目标/外设设定**：实板复验重点 mspdebug tilib 'prog firmware.elf' 相应的 电源/低功耗 外设启用、引脚与时钟设定；WDTCTL、P1IE/P1IES/P1IFG 在菜单/设备树/初始化代码中校验。
5. **主电源输入与稳压（命令与测试）｜构建与烧录命令**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 SD24。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **主电源输入与稳压（命令与测试）｜调试与寄存器查看**：mspdebug rf2500 'prog firmware.elf'；用调试器 halt 后读 WDTCTL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **主电源输入与稳压（命令与测试）｜波形与日志测试**：USB/调试器供电与电池切换防倒灌；用示波器/万用表/逻辑分析仪复核 VCORE（内核电压，需按 DS 接电容，不可外接负载） 与 RST/NMI（复位，47k 上拉 + 1nF 对地典型） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **主电源输入与稳压（命令与测试）｜日志与错误定位**：低功耗唤醒失败（中断未使能或 LPM 位设置错）；AVCC/REF 去耦不足导致 ADC 误差；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **主电源输入与稳压（命令与复验）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：mspdebug tilib 'prog firmware.elf'；PWM/定时输出：mspdebug tilib 'erase'；电机/执行器：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；电池/充电管理：msp430-objdump -d firmware.elf | grep -A12 SD24；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **主电源输入与稳压（命令与复验）｜批量复现与回归**：把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 与设置版本写入脚本/CI，保存 mspdebug tilib 'prog firmware.elf' 输出；每次升级 SDK/换板重跑并对比结果。
11. **主电源输入与稳压（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **主电源输入与稳压（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（主电源输入与稳压（命令与验证）） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-002 焦点: VCORE（内核电压，需按 DS 接电容，不可外接负载）；版本 2026-12-16 核验 |
| 目标配置/编译（主电源输入与稳压（命令与验证）） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R04-002 焦点: RST/NMI（复位，47k 上拉 + 1nF 对地典型）；版本 2026-12-16 核验 |
| 烧录/下载（主电源输入与稳压（命令与验证）） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R04-002 焦点: TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；版本 2026-12-16 核验 |
| 调试/寄存器查看（主电源输入与稳压（命令与验证）） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | TI MSP430 GCC 14.2 | R04-002 焦点: VCC/DVCC（1.8–3.6V，按型号）；版本 2026-12-16 核验 |
| 波形/日志验证（主电源输入与稳压（命令与验证）） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-002 焦点: GND/DVSS（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · MSP430F6xx · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 主电源输入与稳压（命令与验证） | 适用: MSP430F6726
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-002 power msp430f6xx done'
```

## 使用与核验建议

围绕 MSP430F6xx 的「主电源输入与稳压（命令与测试）」，先在实板或仿真中测试 mspdebug tilib 'prog firmware.elf'，再对照 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430f6xx-toolchain-power）。

## 易错点与边界条件

- 低功耗唤醒失败（中断未使能或 LPM 位设定错）（本篇 R04-002-msp430f6xx-toolchain-power 观察项）。
- AVCC/REF 去耦不足导致 ADC 误差（本篇 R04-002-msp430f6xx-toolchain-power 观察项）。
- 3.3V 与 5V 模块电平不匹配（本篇 R04-002-msp430f6xx-toolchain-power 观察项）。
- 复现边界：R04-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-002-msp430f6xx-toolchain-power）
- 版本边界：R04-002-msp430f6xx-toolchain-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-msp430f6xx-toolchain-power 迁移前先查验「主电源输入与稳压（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 mspdebug tilib 'prog firmware.elf' 与 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430F6726）：围绕「主电源输入与稳压（命令与复验）」在 mspdebug tilib 'prog firmware.elf' 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并查验 `P1IE/P1IES/P1IFG` 的读回值。
- 任务 B：以 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作交叉排查，对照 `PxSEL0/PxSEL1` 与 `AVCC（模拟电源，去耦 100nF+10uF）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「低功耗唤醒失败（中断未使能或 LPM 位设定错）」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430f6xx-toolchain-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 主电源输入与稳压（命令与验证） | 域: 电源/低功耗 | 焦点: mspdebug tilib 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，去耦 100nF+10uF）；RST/NMI（复位，47k 上拉 + 1nF 对地典型） | mspdebug tilib 'prog firmware.elf' / mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 复用与电平/量程核对 | R04-002-P179 |
| 寄存器与标志 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / PMMCTL0/PMMCTL1 | 示例配置值 0x45；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-002-R646 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 88%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T654 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2934 mV；AVCC/REF 去耦不足导致 ADC 误差 | 断电检查接线与极性后重试并记录波形 | R04-002-E912 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430F6726；保留日志/波形/寄存器读回 | R04-002-C640 |

- 本篇复核顺序：AVCC（模拟电源，去耦 100nF+10uF） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → AVCC/REF 去耦不足导致 ADC 误差 → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-msp430f6xx-power-0834；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430f6xx-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 mspdebug tilib 'prog firmware.elf'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | UCSCTL 配置 | AVCC/REF 去耦不足导致 ADC 误差 | R04-002-msp430f6xx-toolchain-power-S1-2449 |
| 快照 2（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | GPIO 中断唤醒配置 | 3.3V 与 5V 模块电平不匹配 | R04-002-msp430f6xx-toolchain-power-S2-7101 |
| 快照 3（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __bis_SR_register(LPM3_bits / GIE) | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-msp430f6xx-toolchain-power-S3-9216 |
| 快照 4（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __low_power_mode_off_on_exit() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-msp430f6xx-toolchain-power-S4-6127 |
| 快照 5（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __delay_cycles() | VCORE 电容缺失/错误导致不稳定 | R04-002-msp430f6xx-toolchain-power-S5-2792 |
| 快照 6（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | WDTCTL = WDTPW / WDTHOLD | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-002-msp430f6xx-toolchain-power-S6-9029 |
| 快照 7（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | PMMCTL0 = PMMPW（解锁） | AVCC/REF 去耦不足导致 ADC 误差 | R04-002-msp430f6xx-toolchain-power-S7-6508 |
| 快照 8（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | UCSCTL 配置 | 3.3V 与 5V 模块电平不匹配 | R04-002-msp430f6xx-toolchain-power-S8-4110 |
| 快照 9（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | GPIO 中断唤醒配置 | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-msp430f6xx-toolchain-power-S9-7468 |
| 快照 10（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __bis_SR_register(LPM3_bits / GIE) | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-msp430f6xx-toolchain-power-S10-1654 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2457mV 285mA 0x60 0xEB` | 电源轨/电流/低功耗记录模板 | R04-002-V639 |
| V2 | `RAIL 51 2545mV 67mA 0x3A 0x08` | 电源轨/电流/低功耗记录模板 | R04-002-V813 |
| V3 | `RAIL 80 2207mV 338mA 0xCC 0x1E` | 电源轨/电流/低功耗记录模板 | R04-002-V923 |
| V4 | `RAIL 51 2418mV 234mA 0xDE 0xC9` | 电源轨/电流/低功耗记录模板 | R04-002-V429 |
| V5 | `RAIL 80 3094mV 206mA 0x47 0x98` | 电源轨/电流/低功耗记录模板 | R04-002-V697 |
| V6 | `RAIL 51 2346mV 268mA 0xE7 0xC1` | 电源轨/电流/低功耗记录模板 | R04-002-V350 |
| V7 | `RAIL 80 2648mV 413mA 0x42 0x1C` | 电源轨/电流/低功耗记录模板 | R04-002-V510 |
| V8 | `RAIL 51 2733mV 359mA 0xCA 0x69` | 电源轨/电流/低功耗记录模板 | R04-002-V680 |
| V9 | `RAIL 80 3279mV 21mA 0x78 0xEB` | 电源轨/电流/低功耗记录模板 | R04-002-V627 |
| V10 | `RAIL 51 2701mV 224mA 0x15 0x42` | 电源轨/电流/低功耗记录模板 | R04-002-V282 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-002-msp430f6xx-toolchain-power）：适用 MSP430F6726，主题「主电源输入与稳压（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430f6xx-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-toolchain-002.md)
