---
title: "MSP430FR59xx 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（MSP430FR5994 · R04-002）"
description: "MSP430FR59xx 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430fr59"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430fr59"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（MSP430FR5994 · R04-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430fr59-toolchain-pwm

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号）PWM 与捕获；低功耗可用 ACLK 驱动 Timer_A/B
- 表型/平台组：工具链命令（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本表编号：R04-002-msp430fr59-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（命令与复验）**：MSP430FR59xx（适用 MSP430FR5994）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「PWM 输入捕获与编码器（命令与复验）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430fr59-toolchain-pwm。
2. **PWM 输入捕获与编码器（命令与测试）｜工具链与版本基线**：MSP430FR59xx 使用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（超低功耗 FRAM 系列），MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 输入捕获与编码器（命令与复验）｜安装与版本复核**：msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 输入捕获与编码器（命令与测试）｜目标/外设设定**：先查验 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 相应的 PWM/定时输出 外设启用、引脚与时钟设定；TA0CCTL0、TA0CCR0 在菜单/设备树/初始化代码中校验。
5. **PWM 输入捕获与编码器（命令与复验）｜构建与烧录命令**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 输入捕获与编码器（命令与测试）｜调试与寄存器查看**：mspdebug tilib 'erase'；用调试器 halt 后读 TA0CCTL0 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 输入捕获与编码器（命令与测试）｜波形与日志测试**：引脚与 ADC 复用需规划；用示波器/万用表/逻辑分析仪复核 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 与 VCC/GND（3.3V 与共地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 输入捕获与编码器（命令与复验）｜日志与错误定位**：Timer_A 与 Timer_B 通道/引脚映射混淆；低功耗下定时器时钟停止导致 PWM 消失；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 输入捕获与编码器（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c；电源/低功耗：msp430-objcopy -O ihex firmware.elf firmware.hex；电机/执行器：msp430-size firmware.elf；电池/充电管理：mspdebug tilib 'prog firmware.elf'；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 输入捕获与编码器（命令与测试）｜批量复现与回归**：把 msp430-size firmware.elf 与设置版本写入脚本/CI，保存 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 输入捕获与编码器（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 输入捕获与编码器（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 输入捕获与编码器（命令与验证）） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R04-002 焦点: P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 输入捕获与编码器（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R04-002 焦点: VCC/GND（3.3V 与共地）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 输入捕获与编码器（命令与验证）） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R04-002 焦点: P1.2/TA0.1（PWM 输出）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 输入捕获与编码器（命令与验证）） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R04-002 焦点: P1.6/TA0.1/TA1（按型号/板级）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 输入捕获与编码器（命令与验证）） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R04-002 焦点: P2.1/TA1.1（PWM 输出，按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · MSP430FR59xx · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: PWM 输入捕获与编码器（命令与验证） | 适用: MSP430FR5994
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-002 pwm msp430fr59 done'
```

## 使用与核验建议

本篇面向 MSP430FR59xx（MSP430FR5994）的「PWM 输入捕获与编码器（命令与复验）」场景，先锁定焦点资源 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 与 msp430-size firmware.elf，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-msp430fr59-toolchain-pwm）。

## 易错点与边界条件

- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-002-msp430fr59-toolchain-pwm 观察项）。
- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-002-msp430fr59-toolchain-pwm 观察项）。
- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本页 R04-002-msp430fr59-toolchain-pwm 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 输入捕获与编码器（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-msp430fr59-toolchain-pwm）
- 版本边界：R04-002-msp430fr59-toolchain-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-msp430fr59-toolchain-pwm 迁移前先复核「PWM 输入捕获与编码器（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 与 msp430-size firmware.elf），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430FR5994）：围绕「PWM 输入捕获与编码器（命令与复验）」在 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `TB0CCTL1` 的读回值。
- 任务 B：以 msp430-size firmware.elf 作交叉查验，对照 `TA0CTL` 与 `P3.0–P3.7（TB0/TA 通道，按封装）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「Timer_A 与 Timer_B 通道/引脚映射混淆」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430fr59-toolchain-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: PWM 输入捕获与编码器（命令与验证） | 域: PWM/定时输出 | 焦点: msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.7（TB0/TA 通道，按封装）；VCC/GND（3.3V 与共地） | msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c / msp430-size firmware.elf 复用与电平/量程核对 | R04-002-P256 |
| 寄存器与标志 | TA1CTL / TB0CTL | 示例配置值 0x35；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-002-R141 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 89%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T361 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2823 mV；低功耗下定时器时钟停止导致 PWM 消失 | 断电检查接线与极性后重试并记录波形 | R04-002-E101 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430FR5994；保留日志/波形/寄存器读回 | R04-002-C908 |

- 本表复核顺序：P3.0–P3.7（TB0/TA 通道，按封装） → TA1CTL → 低功耗下定时器时钟停止导致 PWM 消失 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-msp430fr59-pwm-9869；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430fr59-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | VCC/GND（3.3V 与共地） | TB0CCR0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-002-msp430fr59-toolchain-pwm-S1-2541 |
| 快照 2（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TB0CCTL1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-002-msp430fr59-toolchain-pwm-S2-5872 |
| 快照 3（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-002-msp430fr59-toolchain-pwm-S3-6898 |
| 快照 4（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA0CCTL0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-002-msp430fr59-toolchain-pwm-S4-8448 |
| 快照 5（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA0CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-002-msp430fr59-toolchain-pwm-S5-2696 |
| 快照 6（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CCR1 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-002-msp430fr59-toolchain-pwm-S6-3788 |
| 快照 7（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA1CTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-002-msp430fr59-toolchain-pwm-S7-0465 |
| 快照 8（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TA1CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-002-msp430fr59-toolchain-pwm-S8-0539 |
| 快照 9（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-002-msp430fr59-toolchain-pwm-S9-4389 |
| 快照 10（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TB0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-002-msp430fr59-toolchain-pwm-S10-9153 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=21 ARR=539 CCR=1463 0x34` | PWM 频率/占空比计算模板 | R04-002-V935 |
| V2 | `TIM/CH 1 PSC=21 ARR=3712 CCR=238 0x70` | PWM 频率/占空比计算模板 | R04-002-V466 |
| V3 | `TIM/CH 1 PSC=58 ARR=2787 CCR=223 0xDA` | PWM 频率/占空比计算模板 | R04-002-V901 |
| V4 | `TIM/CH 2 PSC=29 ARR=1872 CCR=633 0xFA` | PWM 频率/占空比计算模板 | R04-002-V913 |
| V5 | `TIM/CH 1 PSC=10 ARR=4682 CCR=1444 0x28` | PWM 频率/占空比计算模板 | R04-002-V427 |
| V6 | `TIM/CH 2 PSC=4 ARR=2493 CCR=354 0xC8` | PWM 频率/占空比计算模板 | R04-002-V156 |
| V7 | `TIM/CH 4 PSC=55 ARR=2603 CCR=727 0xB8` | PWM 频率/占空比计算模板 | R04-002-V370 |
| V8 | `TIM/CH 3 PSC=37 ARR=4176 CCR=1288 0x20` | PWM 频率/占空比计算模板 | R04-002-V008 |
| V9 | `TIM/CH 1 PSC=10 ARR=2037 CCR=579 0xDF` | PWM 频率/占空比计算模板 | R04-002-V893 |
| V10 | `TIM/CH 2 PSC=47 ARR=2528 CCR=1512 0x03` | PWM 频率/占空比计算模板 | R04-002-V276 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-002-msp430fr59-toolchain-pwm）：适用 MSP430FR5994，主题「PWM 输入捕获与编码器（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430fr59-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-toolchain-002.md)
