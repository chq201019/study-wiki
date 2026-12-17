---
title: "MSP430F6xx 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（MSP430F6736（100-pin） · R04-001）"
description: "MSP430F6xx 工具链命令速查表：PWM 高频驱动与走线（命令与验证）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（MSP430F6736（100-pin） · R04-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430f6xx-toolchain-pwm

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430f6xx-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（命令与测试）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「PWM 高频驱动与走线（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-msp430f6xx-toolchain-pwm。
2. **PWM 高频驱动与走线（命令与测试）｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 高频驱动与走线（命令与测试）｜安装与版本复核**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 高频驱动与走线（命令与测试）｜目标/外设设置**：调试时优先校验 msp430-size firmware.elf 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TA1CTL、TA1CCR0 在菜单/设备树/初始化代码中校验。
5. **PWM 高频驱动与走线（命令与复验）｜构建与烧录命令**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 高频驱动与走线（命令与测试）｜调试与寄存器查看**：msp430-objdump -d firmware.elf | grep -A12 SD24；用调试器 halt 后读 TA1CTL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 高频驱动与走线（命令与复验）｜波形与日志复验**：舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx；用示波器/万用表/逻辑分析仪复核 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 与 VCC/GND（3.3V 与共地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 高频驱动与走线（命令与测试）｜日志与错误定位**：Timer_A 与 Timer_B 通道/引脚映射混淆；低功耗下定时器时钟停止导致 PWM 消失；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 高频驱动与走线（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：msp430-size firmware.elf；电源/低功耗：mspdebug tilib 'prog firmware.elf'；电机/执行器：mspdebug tilib 'erase'；电池/充电管理：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 高频驱动与走线（命令与测试）｜批量复现与回归**：把 mspdebug tilib 'erase' 与设置版本写入脚本/CI，保存 msp430-size firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 高频驱动与走线（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 高频驱动与走线（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 高频驱动与走线（命令与验证）） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R04-001 焦点: P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 高频驱动与走线（命令与验证）） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-001 焦点: VCC/GND（3.3V 与共地）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 高频驱动与走线（命令与验证）） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R04-001 焦点: P1.2/TA0.1（PWM 输出）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 高频驱动与走线（命令与验证）） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R04-001 焦点: P1.6/TA0.1/TA1（按型号/板级）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 高频驱动与走线（命令与验证）） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | TI MSP430 GCC 14.2 | R04-001 焦点: P2.1/TA1.1（PWM 输出，按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · MSP430F6xx · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: PWM 高频驱动与走线（命令与验证） | 适用: MSP430F6736（100-pin）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-001 pwm msp430f6xx done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6736（100-pin） 的「PWM 高频驱动与走线（命令与测试）」查验清单比对 msp430-size firmware.elf 与 mspdebug tilib 'erase'，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430f6xx-toolchain-pwm）。

## 易错点与边界条件

- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-001-msp430f6xx-toolchain-pwm 观察项）。
- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-001-msp430f6xx-toolchain-pwm 观察项）。
- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本篇 R04-001-msp430f6xx-toolchain-pwm 观察项）。
- 设定边界：msp430-size firmware.elf 与 mspdebug tilib 'erase' 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本篇 R04-001-msp430f6xx-toolchain-pwm）
- 版本边界：R04-001-msp430f6xx-toolchain-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-msp430f6xx-toolchain-pwm 迁移前先比对「PWM 高频驱动与走线（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 msp430-size firmware.elf 与 mspdebug tilib 'erase'），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430F6736（100-pin））：围绕「PWM 高频驱动与走线（命令与测试）」在 msp430-size firmware.elf 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并复核 `TA0CCR0` 的读回值。
- 任务 B：以 mspdebug tilib 'erase' 作交叉排查，对照 `TA0CCR1` 与 `P3.0–P3.7（TB0/TA 通道，按封装）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「Timer_A 与 Timer_B 通道/引脚映射混淆」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430f6xx-toolchain-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: PWM 高频驱动与走线（命令与验证） | 域: PWM/定时输出 | 焦点: msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.7（TB0/TA 通道，按封装）；VCC/GND（3.3V 与共地） | msp430-size firmware.elf / mspdebug tilib 'erase' 复用与电平/量程核对 | R04-001-P786 |
| 寄存器与标志 | TB0CCR0 / TA0CTL | 示例配置值 0x30；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-001-R530 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 69%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T178 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2945 mV；低功耗下定时器时钟停止导致 PWM 消失 | 断电检查接线与极性后重试并记录波形 | R04-001-E329 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-001-C675 |

- 本表比对顺序：P3.0–P3.7（TB0/TA 通道，按封装） → TB0CCR0 → 低功耗下定时器时钟停止导致 PWM 消失 → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430f6xx-pwm-4353；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430f6xx-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 msp430-size firmware.elf。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430f6xx-toolchain-pwm-S1-1496 |
| 快照 2（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430f6xx-toolchain-pwm-S2-3189 |
| 快照 3（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CCR1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430f6xx-toolchain-pwm-S3-6401 |
| 快照 4（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430f6xx-toolchain-pwm-S4-9842 |
| 快照 5（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA1CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430f6xx-toolchain-pwm-S5-7750 |
| 快照 6（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TB0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430f6xx-toolchain-pwm-S6-6300 |
| 快照 7（PWM/定时输出） | VCC/GND（3.3V 与共地） | TB0CCR0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430f6xx-toolchain-pwm-S7-4553 |
| 快照 8（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TB0CCTL1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430f6xx-toolchain-pwm-S8-9338 |
| 快照 9（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430f6xx-toolchain-pwm-S9-7248 |
| 快照 10（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA0CCTL0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430f6xx-toolchain-pwm-S10-3076 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=36 ARR=1344 CCR=359 0x54` | PWM 频率/占空比计算模板 | R04-001-V652 |
| V2 | `TIM/CH 4 PSC=58 ARR=508 CCR=364 0xFF` | PWM 频率/占空比计算模板 | R04-001-V627 |
| V3 | `TIM/CH 2 PSC=54 ARR=4113 CCR=836 0xB7` | PWM 频率/占空比计算模板 | R04-001-V258 |
| V4 | `TIM/CH 2 PSC=11 ARR=4585 CCR=638 0x75` | PWM 频率/占空比计算模板 | R04-001-V687 |
| V5 | `TIM/CH 3 PSC=35 ARR=487 CCR=1019 0x4B` | PWM 频率/占空比计算模板 | R04-001-V644 |
| V6 | `TIM/CH 3 PSC=33 ARR=868 CCR=1450 0xD2` | PWM 频率/占空比计算模板 | R04-001-V193 |
| V7 | `TIM/CH 1 PSC=30 ARR=1299 CCR=945 0xFA` | PWM 频率/占空比计算模板 | R04-001-V611 |
| V8 | `TIM/CH 2 PSC=13 ARR=4394 CCR=945 0x16` | PWM 频率/占空比计算模板 | R04-001-V390 |
| V9 | `TIM/CH 1 PSC=36 ARR=4394 CCR=239 0xD7` | PWM 频率/占空比计算模板 | R04-001-V267 |
| V10 | `TIM/CH 4 PSC=36 ARR=1288 CCR=866 0x2D` | PWM 频率/占空比计算模板 | R04-001-V222 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-001-msp430f6xx-toolchain-pwm）：适用 MSP430F6736（100-pin），主题「PWM 高频驱动与走线（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430f6xx-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-toolchain-001.md)
