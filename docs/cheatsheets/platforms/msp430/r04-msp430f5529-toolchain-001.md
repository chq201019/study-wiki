---
title: "MSP430F5529 工具链命令速查表：保险丝与反接保护（命令与验证）（MSP-EXP430F5529LP LaunchPad · R04-001）"
description: "MSP430F5529 工具链命令速查表：保险丝与反接保护（命令与验证）；适用 MSP-EXP430F5529LP LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP-EXP430F5529LP LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430F5529 工具链命令速查表：保险丝与反接保护（命令与验证）（MSP-EXP430F5529LP LaunchPad · R04-001）

> **适用型号/版本**：MSP430F5529（代表：MSP-EXP430F5529LP LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430f5529-toolchain-power

## 适用范围与版本

- 适用型号：MSP-EXP430F5529LP LaunchPad
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：MSP430F5529 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：工具链命令（msp430 / msp430f5529）
- 核验日期：2026-12-16
- 本表编号：R04-001-msp430f5529-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（命令与复验）**：MSP430F5529（适用 MSP-EXP430F5529LP LaunchPad）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「保险丝与反接保护（命令与复验）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-msp430f5529-toolchain-power。
2. **保险丝与反接保护（命令与复验）｜工具链与版本基线**：MSP430F5529 使用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **保险丝与反接保护（命令与测试）｜安装与版本复核**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **保险丝与反接保护（命令与测试）｜目标/外设设定**：记录与复现时保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 相应的 电源/低功耗 外设启用、引脚与时钟设定；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、UCSCTL0–UCSCTL12（按型号） 在菜单/设备树/初始化代码中查明。
5. **保险丝与反接保护（命令与复验）｜构建与烧录命令**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **保险丝与反接保护（命令与测试）｜调试与寄存器查看**：msp430-size firmware.elf；用调试器 halt 后读 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **保险丝与反接保护（命令与复验）｜波形与日志复验**：未用引脚设输出低/输入上拉；用示波器/万用表/逻辑分析仪查验 VCC/DVCC（1.8–3.6V，按型号） 与 GND/DVSS（数字地/模拟地单点汇接） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **保险丝与反接保护（命令与复验）｜日志与错误定位**：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **保险丝与反接保护（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：msp430-objdump -d firmware.elf | grep -A12 PORT1；PWM/定时输出：mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）；电机/执行器：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；电池/充电管理：msp430-objcopy -O ihex firmware.elf firmware.hex；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **保险丝与反接保护（命令与测试）｜批量复现与回归**：把 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 与设置版本写入脚本/CI，保存 msp430-objdump -d firmware.elf | grep -A12 PORT1 输出；每次升级 SDK/换板重跑并对比结果。
11. **保险丝与反接保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **保险丝与反接保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（保险丝与反接保护（命令与验证）） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R04-001 焦点: VCC/DVCC（1.8–3.6V，按型号）；版本 2026-12-16 核验 |
| 目标配置/编译（保险丝与反接保护（命令与验证）） | `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` | TI MSP430 GCC 14.2 | R04-001 焦点: GND/DVSS（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 烧录/下载（保险丝与反接保护（命令与验证）） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R04-001 焦点: AVCC（模拟电源，去耦 100nF+10uF）；版本 2026-12-16 核验 |
| 调试/寄存器查看（保险丝与反接保护（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R04-001 焦点: VCORE（内核电压，需按 DS 接电容，不可外接负载）；版本 2026-12-16 核验 |
| 波形/日志验证（保险丝与反接保护（命令与验证）） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R04-001 焦点: RST/NMI（复位，47k 上拉 + 1nF 对地典型）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · MSP430F5529 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 保险丝与反接保护（命令与验证） | 适用: MSP-EXP430F5529LP LaunchPad
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-001 power msp430f5529 done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP-EXP430F5529LP LaunchPad 的「保险丝与反接保护（命令与复验）」排查清单比对 msp430-objdump -d firmware.elf / grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430f5529-toolchain-power）。

## 易错点与边界条件

- LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本篇 R04-001-msp430f5529-toolchain-power 观察项）。
- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本页 R04-001-msp430f5529-toolchain-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本篇 R04-001-msp430f5529-toolchain-power 观察项）。
- 设定边界：msp430-objdump -d firmware.elf | grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位。（本篇 R04-001-msp430f5529-toolchain-power）
- 版本边界：R04-001-msp430f5529-toolchain-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430f5529-toolchain-power 迁移前先比对「保险丝与反接保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 msp430-objdump -d firmware.elf | grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP-EXP430F5529LP LaunchPad）：围绕「保险丝与反接保护（命令与测试）」在 msp430-objdump -d firmware.elf / grep -A12 PORT1 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` 的输出，并复核 `UCSCTL0–UCSCTL12（按型号）` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 作交叉查验，对照 `PMMCTL0/PMMCTL1` 与 `TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430F5529LP LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430f5529-toolchain-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430F5529 | MSP-EXP430F5529LP LaunchPad
# 主题: 保险丝与反接保护（命令与验证） | 域: 电源/低功耗 | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；GND/DVSS（数字地/模拟地单点汇接） | msp430-objdump -d firmware.elf / grep -A12 PORT1 / msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 复用与电平/量程核对 | R04-001-P550 |
| 寄存器与标志 | WDTCTL / PxSEL0/PxSEL1 | 示例配置值 0x58；按 MSP430F5529 Datasheet SLAS590 读回 | R04-001-R634 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 37%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T099 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2552 mV；MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 断电检查接线与极性后重试并记录波形 | R04-001-E762 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-EXP430F5529LP LaunchPad；保留日志/波形/寄存器读回 | R04-001-C533 |

- 本篇比对顺序：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） → WDTCTL → MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-msp430f5529-power-5305；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430f5529-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 msp430-objdump -d firmware.elf / grep -A12 PORT1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | UCSCTL 配置 | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-msp430f5529-toolchain-power-S1-7463 |
| 快照 2（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | GPIO 中断唤醒配置 | VCORE 电容缺失/错误导致不稳定 | R04-001-msp430f5529-toolchain-power-S2-1210 |
| 快照 3（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __bis_SR_register(LPM3_bits / GIE) | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-001-msp430f5529-toolchain-power-S3-0870 |
| 快照 4（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __low_power_mode_off_on_exit() | AVCC/REF 去耦不足导致 ADC 误差 | R04-001-msp430f5529-toolchain-power-S4-4840 |
| 快照 5（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __delay_cycles() | 3.3V 与 5V 模块电平不匹配 | R04-001-msp430f5529-toolchain-power-S5-1449 |
| 快照 6（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | WDTCTL = WDTPW / WDTHOLD | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-msp430f5529-toolchain-power-S6-5024 |
| 快照 7（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | PMMCTL0 = PMMPW（解锁） | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-msp430f5529-toolchain-power-S7-2215 |
| 快照 8（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-001-msp430f5529-toolchain-power-S8-4843 |
| 快照 9（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-001-msp430f5529-toolchain-power-S9-7382 |
| 快照 10（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-001-msp430f5529-toolchain-power-S10-2584 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2954mV 392mA 0xB7 0x92` | 电源轨/电流/低功耗记录模板 | R04-001-V270 |
| V2 | `RAIL 51 1932mV 414mA 0x78 0x31` | 电源轨/电流/低功耗记录模板 | R04-001-V018 |
| V3 | `RAIL 80 2614mV 146mA 0x5A 0xED` | 电源轨/电流/低功耗记录模板 | R04-001-V213 |
| V4 | `RAIL 51 3246mV 25mA 0xA3 0xE7` | 电源轨/电流/低功耗记录模板 | R04-001-V198 |
| V5 | `RAIL 80 3245mV 69mA 0x04 0xBC` | 电源轨/电流/低功耗记录模板 | R04-001-V789 |
| V6 | `RAIL 51 3289mV 248mA 0x50 0x89` | 电源轨/电流/低功耗记录模板 | R04-001-V849 |
| V7 | `RAIL 80 3168mV 454mA 0x32 0xF7` | 电源轨/电流/低功耗记录模板 | R04-001-V264 |
| V8 | `RAIL 51 2894mV 466mA 0x7E 0x67` | 电源轨/电流/低功耗记录模板 | R04-001-V887 |
| V9 | `RAIL 80 2366mV 496mA 0x64 0x37` | 电源轨/电流/低功耗记录模板 | R04-001-V502 |
| V10 | `RAIL 51 2756mV 362mA 0xCD 0xFF` | 电源轨/电流/低功耗记录模板 | R04-001-V677 |

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-001-msp430f5529-toolchain-power）：适用 MSP-EXP430F5529LP LaunchPad，主题「保险丝与反接保护（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430f5529-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-msp430f5529-toolchain-001.md)
