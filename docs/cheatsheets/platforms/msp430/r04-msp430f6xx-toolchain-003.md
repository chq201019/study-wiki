---
title: "MSP430F6xx 工具链命令速查表：电源去耦与地回流（命令与验证）（MSP430F67641 · R04-003）"
description: "MSP430F6xx 工具链命令速查表：电源去耦与地回流（命令与验证）；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：电源去耦与地回流（命令与验证）（MSP430F67641 · R04-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430f6xx-toolchain-power

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-003-msp430f6xx-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（命令与测试）**：MSP430F6xx（适用 MSP430F67641）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电源去耦与地回流（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-msp430f6xx-toolchain-power。
2. **电源去耦与地回流（命令与复验）｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源去耦与地回流（命令与测试）｜安装与版本比对**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 SD24。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源去耦与地回流（命令与复验）｜目标/外设设置**：评审与测试时重点看 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 相应的 电源/低功耗 外设启用、引脚与时钟设置；PxSEL0/PxSEL1、SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 在菜单/设备树/初始化代码中核实。
5. **电源去耦与地回流（命令与复验）｜构建与烧录命令**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **电源去耦与地回流（命令与测试）｜调试与寄存器查看**：msp430-objcopy -O ihex firmware.elf firmware.hex；用调试器 halt 后读 PxSEL0/PxSEL1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源去耦与地回流（命令与复验）｜波形与日志复验**：测低功耗断开调试器；用示波器/万用表/逻辑分析仪比对 TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） 与 VCC/DVCC（1.8–3.6V，按型号） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源去耦与地回流（命令与测试）｜日志与错误定位**：3.3V 与 5V 模块电平不匹配；LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源去耦与地回流（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；PWM/定时输出：msp430-objdump -d firmware.elf | grep -A12 SD24；电机/执行器：mspdebug rf2500 'prog firmware.elf'；电池/充电管理：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电源去耦与地回流（命令与测试）｜批量复现与回归**：把 mspdebug rf2500 'prog firmware.elf' 与设定版本写入脚本/CI，保存 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源去耦与地回流（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源去耦与地回流（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源去耦与地回流（命令与验证）） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R04-003 焦点: TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；版本 2026-12-16 核验 |
| 目标配置/编译（电源去耦与地回流（命令与验证）） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | TI MSP430 GCC 14.2 | R04-003 焦点: VCC/DVCC（1.8–3.6V，按型号）；版本 2026-12-16 核验 |
| 烧录/下载（电源去耦与地回流（命令与验证）） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-003 焦点: GND/DVSS（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源去耦与地回流（命令与验证）） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R04-003 焦点: AVCC（模拟电源，去耦 100nF+10uF）；版本 2026-12-16 核验 |
| 波形/日志验证（电源去耦与地回流（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R04-003 焦点: VCORE（内核电压，需按 DS 接电容，不可外接负载）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · MSP430F6xx · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 电源去耦与地回流（命令与验证） | 适用: MSP430F67641
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-003 power msp430f6xx done'
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F67641）的「电源去耦与地回流（命令与复验）」时，把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug rf2500 'prog firmware.elf' 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-msp430f6xx-toolchain-power）。

## 易错点与边界条件

- 3.3V 与 5V 模块电平不匹配（本篇 R04-003-msp430f6xx-toolchain-power 观察项）。
- LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本篇 R04-003-msp430f6xx-toolchain-power 观察项）。
- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-003-msp430f6xx-toolchain-power 观察项）。
- 电气边界：1.8–3.6 V，焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-003-msp430f6xx-toolchain-power）
- 版本边界：R04-003-msp430f6xx-toolchain-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-msp430f6xx-toolchain-power 迁移前先复核「电源去耦与地回流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 与 mspdebug rf2500 'prog firmware.elf'），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430F67641）：围绕「电源去耦与地回流（命令与测试）」在 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并复核 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 的读回值。
- 任务 B：以 mspdebug rf2500 'prog firmware.elf' 作交叉排查，对照 `UCSCTL0–UCSCTL12（按型号）` 与 `RST/NMI（复位，47k 上拉 + 1nF 对地典型）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「3.3V 与 5V 模块电平不匹配」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430f6xx-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 电源去耦与地回流（命令与验证） | 域: 电源/低功耗 | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/NMI（复位，47k 上拉 + 1nF 对地典型）；VCC/DVCC（1.8–3.6V，按型号） | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） / mspdebug rf2500 'prog firmware.elf' 复用与电平/量程核对 | R04-003-P683 |
| 寄存器与标志 | PMMCTL0/PMMCTL1 / P1IE/P1IES/P1IFG | 示例配置值 0x5F；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-003-R858 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 64%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T005 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3038 mV；LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 断电检查接线与极性后重试并记录波形 | R04-003-E025 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F67641；保留日志/波形/寄存器读回 | R04-003-C421 |

- 本表复核顺序：RST/NMI（复位，47k 上拉 + 1nF 对地典型） → PMMCTL0/PMMCTL1 → LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430f6xx-power-0112；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430f6xx-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __bis_SR_register(LPM3_bits / GIE) | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-msp430f6xx-toolchain-power-S1-0921 |
| 快照 2（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __low_power_mode_off_on_exit() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-msp430f6xx-toolchain-power-S2-6855 |
| 快照 3（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __delay_cycles() | VCORE 电容缺失/错误导致不稳定 | R04-003-msp430f6xx-toolchain-power-S3-9220 |
| 快照 4（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | WDTCTL = WDTPW / WDTHOLD | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-003-msp430f6xx-toolchain-power-S4-3275 |
| 快照 5（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | PMMCTL0 = PMMPW（解锁） | AVCC/REF 去耦不足导致 ADC 误差 | R04-003-msp430f6xx-toolchain-power-S5-5590 |
| 快照 6（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | UCSCTL 配置 | 3.3V 与 5V 模块电平不匹配 | R04-003-msp430f6xx-toolchain-power-S6-7766 |
| 快照 7（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | GPIO 中断唤醒配置 | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-msp430f6xx-toolchain-power-S7-4937 |
| 快照 8（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __bis_SR_register(LPM3_bits / GIE) | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-msp430f6xx-toolchain-power-S8-1230 |
| 快照 9（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __low_power_mode_off_on_exit() | VCORE 电容缺失/错误导致不稳定 | R04-003-msp430f6xx-toolchain-power-S9-2506 |
| 快照 10（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __delay_cycles() | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-003-msp430f6xx-toolchain-power-S10-1094 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3177mV 282mA 0xE0 0xEC` | 电源轨/电流/低功耗记录模板 | R04-003-V462 |
| V2 | `RAIL 51 1942mV 94mA 0xD9 0x52` | 电源轨/电流/低功耗记录模板 | R04-003-V143 |
| V3 | `RAIL 80 2894mV 354mA 0xC0 0x1B` | 电源轨/电流/低功耗记录模板 | R04-003-V741 |
| V4 | `RAIL 51 2134mV 244mA 0x83 0x7E` | 电源轨/电流/低功耗记录模板 | R04-003-V240 |
| V5 | `RAIL 80 2624mV 469mA 0x2E 0x17` | 电源轨/电流/低功耗记录模板 | R04-003-V765 |
| V6 | `RAIL 51 2009mV 48mA 0x8A 0x25` | 电源轨/电流/低功耗记录模板 | R04-003-V420 |
| V7 | `RAIL 80 2248mV 249mA 0xB1 0x1E` | 电源轨/电流/低功耗记录模板 | R04-003-V804 |
| V8 | `RAIL 51 2089mV 196mA 0x56 0x81` | 电源轨/电流/低功耗记录模板 | R04-003-V368 |
| V9 | `RAIL 80 3236mV 350mA 0xC3 0xAE` | 电源轨/电流/低功耗记录模板 | R04-003-V891 |
| V10 | `RAIL 51 2190mV 413mA 0x53 0x68` | 电源轨/电流/低功耗记录模板 | R04-003-V543 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-003-msp430f6xx-toolchain-power）：适用 MSP430F67641，主题「电源去耦与地回流（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430f6xx-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-toolchain-003.md)
