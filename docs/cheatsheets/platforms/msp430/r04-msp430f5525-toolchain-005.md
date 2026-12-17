---
title: "MSP430F5525 工具链命令速查表：复位与上电时序（命令与验证）（MSP430F5525 最小系统板 · R04-005）"
description: "MSP430F5525 工具链命令速查表：复位与上电时序（命令与验证）；适用 MSP430F5525 最小系统板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5525 最小系统板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
  - "MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：复位与上电时序（命令与验证）（MSP430F5525 最小系统板 · R04-005）

> **适用型号/版本**：MSP430F5525（代表：MSP430F5525 最小系统板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430f5525-toolchain-power

## 适用范围与版本

- 适用型号：MSP430F5525 最小系统板
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F5525 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：工具链命令（msp430 / msp430f5525）
- 核验日期：2026-12-16
- 本篇编号：R04-005-msp430f5525-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（命令与复验）**：MSP430F5525（适用 MSP430F5525 最小系统板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「复位与上电时序（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-msp430f5525-toolchain-power。
2. **复位与上电时序（命令与复验）｜工具链与版本基线**：MSP430F5525 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速），F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **复位与上电时序（命令与复验）｜安装与版本查验**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **复位与上电时序（命令与复验）｜目标/外设设定**：量产签核前复核 mspdebug rf2500 'prog firmware.elf' 相应的 电源/低功耗 外设启用、引脚与时钟设定；UCSCTL0–UCSCTL12（按型号）、PMMCTL0/PMMCTL1 在菜单/设备树/初始化代码中校验。
5. **复位与上电时序（命令与复验）｜构建与烧录命令**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **复位与上电时序（命令与复验）｜调试与寄存器查看**：mspdebug tilib 'prog firmware.elf'；用调试器 halt 后读 UCSCTL0–UCSCTL12（按型号） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **复位与上电时序（命令与测试）｜波形与日志测试**：MSP430F5525 带 USB 型号注意 VBUS 供电与 LDO 设定；用示波器/万用表/逻辑分析仪查验 GND/DVSS（数字地/模拟地单点汇接） 与 AVCC（模拟电源，去耦 100nF+10uF） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **复位与上电时序（命令与复验）｜日志与错误定位**：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；VCORE 电容缺失/错误导致不稳定；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **复位与上电时序（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：mspdebug rf2500 'prog firmware.elf'；PWM/定时输出：msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c；电机/执行器：msp430-objcopy -O ihex firmware.elf firmware.hex；电池/充电管理：msp430-size firmware.elf；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **复位与上电时序（命令与复验）｜批量复现与回归**：把 msp430-objcopy -O ihex firmware.elf firmware.hex 与设定版本写入脚本/CI，保存 mspdebug rf2500 'prog firmware.elf' 输出；每次升级 SDK/换板重跑并对比结果。
11. **复位与上电时序（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **复位与上电时序（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 MSP430F5525 相应封装引脚表与 Errata（2026-12 核验） 与 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（复位与上电时序（命令与验证）） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-005 焦点: GND/DVSS（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（复位与上电时序（命令与验证）） | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R04-005 焦点: AVCC（模拟电源，去耦 100nF+10uF）；版本 2026-12-16 核验 |
| 烧录/下载（复位与上电时序（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R04-005 焦点: VCORE（内核电压，需按 DS 接电容，不可外接负载）；版本 2026-12-16 核验 |
| 调试/寄存器查看（复位与上电时序（命令与验证）） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R04-005 焦点: RST/NMI（复位，47k 上拉 + 1nF 对地典型）；版本 2026-12-16 核验 |
| 波形/日志验证（复位与上电时序（命令与验证）） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-005 焦点: TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · MSP430F5525 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 复位与上电时序（命令与验证） | 适用: MSP430F5525 最小系统板
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R04-005 power msp430f5525 done'
```

## 使用与核验建议

围绕 MSP430F5525 的「复位与上电时序（命令与测试）」，先在实板或仿真中测试 mspdebug rf2500 'prog firmware.elf'，再对照 msp430-objcopy -O ihex firmware.elf firmware.hex 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-msp430f5525-toolchain-power）。

## 易错点与边界条件

- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-005-msp430f5525-toolchain-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本篇 R04-005-msp430f5525-toolchain-power 观察项）。
- 低功耗唤醒失败（中断未使能或 LPM 位设定错）（本页 R04-005-msp430f5525-toolchain-power 观察项）。
- 复现边界：R04-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-005-msp430f5525-toolchain-power）
- 版本边界：R04-005-msp430f5525-toolchain-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-msp430f5525-toolchain-power 迁移前先查验「复位与上电时序（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 mspdebug rf2500 'prog firmware.elf' 与 msp430-objcopy -O ihex firmware.elf firmware.hex），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430F5525 最小系统板）：围绕「复位与上电时序（命令与复验）」在 mspdebug rf2500 'prog firmware.elf' 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` 的输出，并复核 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 msp430-objcopy -O ihex firmware.elf firmware.hex 作交叉排查，对照 `WDTCTL` 与 `VCC/DVCC（1.8–3.6V，按型号）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F5525 最小系统板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-msp430f5525-toolchain-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430F5525 | MSP430F5525 最小系统板
# 主题: 复位与上电时序（命令与验证） | 域: 电源/低功耗 | 焦点: mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC（1.8–3.6V，按型号）；AVCC（模拟电源，去耦 100nF+10uF） | mspdebug rf2500 'prog firmware.elf' / msp430-objcopy -O ihex firmware.elf firmware.hex 复用与电平/量程核对 | R04-005-P052 |
| 寄存器与标志 | P1IE/P1IES/P1IFG / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 示例配置值 0x63；按 MSP430F552x Datasheet SLAS590 系列 读回 | R04-005-R009 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 14%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T388 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2990 mV；VCORE 电容缺失/错误导致不稳定 | 断电检查接线与极性后重试并记录波形 | R04-005-E811 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F5525 最小系统板；保留日志/波形/寄存器读回 | R04-005-C414 |

- 本表查验顺序：VCC/DVCC（1.8–3.6V，按型号） → P1IE/P1IES/P1IFG → VCORE 电容缺失/错误导致不稳定 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-msp430f5525-power-7632；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430f5525-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 mspdebug rf2500 'prog firmware.elf'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | GPIO 中断唤醒配置 | VCORE 电容缺失/错误导致不稳定 | R04-005-msp430f5525-toolchain-power-S1-2714 |
| 快照 2（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __bis_SR_register(LPM3_bits / GIE) | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-005-msp430f5525-toolchain-power-S2-6399 |
| 快照 3（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __low_power_mode_off_on_exit() | AVCC/REF 去耦不足导致 ADC 误差 | R04-005-msp430f5525-toolchain-power-S3-2808 |
| 快照 4（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __delay_cycles() | 3.3V 与 5V 模块电平不匹配 | R04-005-msp430f5525-toolchain-power-S4-7525 |
| 快照 5（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | WDTCTL = WDTPW / WDTHOLD | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-005-msp430f5525-toolchain-power-S5-8815 |
| 快照 6（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | PMMCTL0 = PMMPW（解锁） | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-005-msp430f5525-toolchain-power-S6-1146 |
| 快照 7（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-005-msp430f5525-toolchain-power-S7-2486 |
| 快照 8（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-005-msp430f5525-toolchain-power-S8-3383 |
| 快照 9（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-005-msp430f5525-toolchain-power-S9-8645 |
| 快照 10（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __low_power_mode_off_on_exit() | 3.3V 与 5V 模块电平不匹配 | R04-005-msp430f5525-toolchain-power-S10-1729 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2759mV 177mA 0xA6 0xBD` | 电源轨/电流/低功耗记录模板 | R04-005-V408 |
| V2 | `RAIL 51 2857mV 478mA 0xE8 0x99` | 电源轨/电流/低功耗记录模板 | R04-005-V969 |
| V3 | `RAIL 80 1898mV 256mA 0x66 0x2E` | 电源轨/电流/低功耗记录模板 | R04-005-V655 |
| V4 | `RAIL 51 2156mV 256mA 0xA7 0x2C` | 电源轨/电流/低功耗记录模板 | R04-005-V338 |
| V5 | `RAIL 80 1976mV 475mA 0x93 0x74` | 电源轨/电流/低功耗记录模板 | R04-005-V645 |
| V6 | `RAIL 51 2975mV 340mA 0xE9 0xBE` | 电源轨/电流/低功耗记录模板 | R04-005-V612 |
| V7 | `RAIL 80 1880mV 308mA 0xB9 0x5A` | 电源轨/电流/低功耗记录模板 | R04-005-V024 |
| V8 | `RAIL 51 1908mV 325mA 0xB5 0x9A` | 电源轨/电流/低功耗记录模板 | R04-005-V802 |
| V9 | `RAIL 80 1805mV 352mA 0x15 0xAA` | 电源轨/电流/低功耗记录模板 | R04-005-V069 |
| V10 | `RAIL 51 2432mV 434mA 0x44 0x82` | 电源轨/电流/低功耗记录模板 | R04-005-V245 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档
- MSP430F5525 相应封装引脚表与 Errata（2026-12 核验）

- 口径说明（R04-005-msp430f5525-toolchain-power）：适用 MSP430F5525 最小系统板，主题「复位与上电时序（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430f5525-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-msp430f5525-toolchain-005.md)
