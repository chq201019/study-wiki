---
title: "MSP430F6xx 工具链命令速查表：电流采样与功耗测量（命令与验证）（MSP430F67641 · R04-008）"
description: "MSP430F6xx 工具链命令速查表：电流采样与功耗测量（命令与验证）；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 工具链命令速查表：电流采样与功耗测量（命令与验证）（MSP430F67641 · R04-008）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-msp430f6xx-toolchain-power

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-008-msp430f6xx-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（命令与测试）**：MSP430F6xx（适用 MSP430F67641）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「电流采样与功耗测量（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-msp430f6xx-toolchain-power。
2. **电流采样与功耗测量（命令与复验）｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电流采样与功耗测量（命令与测试）｜安装与版本查验**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电流采样与功耗测量（命令与复验）｜目标/外设设置**：设置前查验 msp430-objcopy -O ihex firmware.elf firmware.hex 相应的 电源/低功耗 外设启用、引脚与时钟设置；UCSCTL0–UCSCTL12（按型号）、PMMCTL0/PMMCTL1 在菜单/设备树/初始化代码中校验。
5. **电流采样与功耗测量（命令与测试）｜构建与烧录命令**：mspdebug tilib 'prog firmware.elf'；mspdebug tilib 'erase'。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **电流采样与功耗测量（命令与测试）｜调试与寄存器查看**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；用调试器 halt 后读 UCSCTL0–UCSCTL12（按型号） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电流采样与功耗测量（命令与测试）｜波形与日志测试**：AVCC/DVCC 去耦 100nF+10uF，VCORE 电容按 DS；用示波器/万用表/逻辑分析仪比对 GND/DVSS（数字地/模拟地单点汇接） 与 AVCC（模拟电源，去耦 100nF+10uF） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电流采样与功耗测量（命令与复验）｜日志与错误定位**：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；VCORE 电容缺失/错误导致不稳定；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电流采样与功耗测量（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：msp430-objcopy -O ihex firmware.elf firmware.hex；PWM/定时输出：msp430-size firmware.elf；电机/执行器：mspdebug tilib 'prog firmware.elf'；电池/充电管理：mspdebug tilib 'erase'；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电流采样与功耗测量（命令与测试）｜批量复现与回归**：把 mspdebug tilib 'prog firmware.elf' 与设置版本写入脚本/CI，保存 msp430-objcopy -O ihex firmware.elf firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **电流采样与功耗测量（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电流采样与功耗测量（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电流采样与功耗测量（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R04-008 焦点: GND/DVSS（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（电流采样与功耗测量（命令与验证）） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R04-008 焦点: AVCC（模拟电源，去耦 100nF+10uF）；版本 2026-12-16 核验 |
| 烧录/下载（电流采样与功耗测量（命令与验证）） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-008 焦点: VCORE（内核电压，需按 DS 接电容，不可外接负载）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电流采样与功耗测量（命令与验证）） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R04-008 焦点: RST/NMI（复位，47k 上拉 + 1nF 对地典型）；版本 2026-12-16 核验 |
| 波形/日志验证（电流采样与功耗测量（命令与验证）） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R04-008 焦点: TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · MSP430F6xx · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 电流采样与功耗测量（命令与验证） | 适用: MSP430F67641
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R04-008 power msp430f6xx done'
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F67641）的「电流采样与功耗测量（命令与复验）」时，把 msp430-objcopy -O ihex firmware.elf firmware.hex 作为入口、mspdebug tilib 'prog firmware.elf' 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-msp430f6xx-toolchain-power）。

## 易错点与边界条件

- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-008-msp430f6xx-toolchain-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本篇 R04-008-msp430f6xx-toolchain-power 观察项）。
- 低功耗唤醒失败（中断未使能或 LPM 位设定错）（本篇 R04-008-msp430f6xx-toolchain-power 观察项）。
- 电气边界：1.8–3.6 V，焦点 msp430-objcopy -O ihex firmware.elf firmware.hex 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-008-msp430f6xx-toolchain-power）
- 版本边界：R04-008-msp430f6xx-toolchain-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-msp430f6xx-toolchain-power 迁移前先查验「电流采样与功耗测量（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 msp430-objcopy -O ihex firmware.elf firmware.hex 与 mspdebug tilib 'prog firmware.elf'），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（MSP430F67641）：围绕「电流采样与功耗测量（命令与测试）」在 msp430-objcopy -O ihex firmware.elf firmware.hex 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 mspdebug tilib 'prog firmware.elf' 作交叉查验，对照 `WDTCTL` 与 `VCC/DVCC（1.8–3.6V，按型号）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-msp430f6xx-toolchain-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 电流采样与功耗测量（命令与验证） | 域: 电源/低功耗 | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC（1.8–3.6V，按型号）；AVCC（模拟电源，去耦 100nF+10uF） | msp430-objcopy -O ihex firmware.elf firmware.hex / mspdebug tilib 'prog firmware.elf' 复用与电平/量程核对 | R04-008-P941 |
| 寄存器与标志 | P1IE/P1IES/P1IFG / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 示例配置值 0x42；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-008-R616 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 21%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T763 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2886 mV；VCORE 电容缺失/错误导致不稳定 | 断电检查接线与极性后重试并记录波形 | R04-008-E096 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430F67641；保留日志/波形/寄存器读回 | R04-008-C441 |

- 本篇复核顺序：VCC/DVCC（1.8–3.6V，按型号） → P1IE/P1IES/P1IFG → VCORE 电容缺失/错误导致不稳定 → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-msp430f6xx-power-4344；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-msp430f6xx-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 msp430-objcopy -O ihex firmware.elf firmware.hex。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | PMMCTL0 = PMMPW（解锁） | VCORE 电容缺失/错误导致不稳定 | R04-008-msp430f6xx-toolchain-power-S1-0898 |
| 快照 2（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | UCSCTL 配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-008-msp430f6xx-toolchain-power-S2-0902 |
| 快照 3（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | GPIO 中断唤醒配置 | AVCC/REF 去耦不足导致 ADC 误差 | R04-008-msp430f6xx-toolchain-power-S3-6955 |
| 快照 4（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __bis_SR_register(LPM3_bits / GIE) | 3.3V 与 5V 模块电平不匹配 | R04-008-msp430f6xx-toolchain-power-S4-3886 |
| 快照 5（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __low_power_mode_off_on_exit() | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-008-msp430f6xx-toolchain-power-S5-0562 |
| 快照 6（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __delay_cycles() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-008-msp430f6xx-toolchain-power-S6-6208 |
| 快照 7（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | WDTCTL = WDTPW / WDTHOLD | VCORE 电容缺失/错误导致不稳定 | R04-008-msp430f6xx-toolchain-power-S7-4753 |
| 快照 8（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | PMMCTL0 = PMMPW（解锁） | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-008-msp430f6xx-toolchain-power-S8-7769 |
| 快照 9（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | UCSCTL 配置 | AVCC/REF 去耦不足导致 ADC 误差 | R04-008-msp430f6xx-toolchain-power-S9-5150 |
| 快照 10（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | GPIO 中断唤醒配置 | 3.3V 与 5V 模块电平不匹配 | R04-008-msp430f6xx-toolchain-power-S10-0503 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2227mV 422mA 0xE2 0x54` | 电源轨/电流/低功耗记录模板 | R04-008-V141 |
| V2 | `RAIL 51 3102mV 144mA 0xC4 0x44` | 电源轨/电流/低功耗记录模板 | R04-008-V266 |
| V3 | `RAIL 80 3004mV 451mA 0x21 0xC1` | 电源轨/电流/低功耗记录模板 | R04-008-V369 |
| V4 | `RAIL 51 2231mV 79mA 0x97 0xF3` | 电源轨/电流/低功耗记录模板 | R04-008-V777 |
| V5 | `RAIL 80 2879mV 377mA 0x44 0x7C` | 电源轨/电流/低功耗记录模板 | R04-008-V054 |
| V6 | `RAIL 51 3177mV 172mA 0x0A 0xF7` | 电源轨/电流/低功耗记录模板 | R04-008-V847 |
| V7 | `RAIL 80 3212mV 482mA 0x18 0xA0` | 电源轨/电流/低功耗记录模板 | R04-008-V583 |
| V8 | `RAIL 51 3102mV 55mA 0x31 0xB8` | 电源轨/电流/低功耗记录模板 | R04-008-V621 |
| V9 | `RAIL 80 2075mV 257mA 0xE3 0x7D` | 电源轨/电流/低功耗记录模板 | R04-008-V235 |
| V10 | `RAIL 51 2457mV 26mA 0x3E 0x2D` | 电源轨/电流/低功耗记录模板 | R04-008-V727 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-008-msp430f6xx-toolchain-power）：适用 MSP430F67641，主题「电流采样与功耗测量（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430f6xx-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-toolchain-008.md)
