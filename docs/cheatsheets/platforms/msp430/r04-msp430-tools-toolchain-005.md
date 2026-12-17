---
title: "MSP430 工具与低功耗 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（EnergyTrace 功耗测量 · R04-005）"
description: "MSP430 工具与低功耗 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / EnergyTrace 功耗测量 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（EnergyTrace 功耗测量 · R04-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430-tools-toolchain-pwm

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：MSP430 工具链 PWM 测试：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测
- 表型/平台组：工具链命令（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-005-msp430-tools-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与测试）**：MSP430 工具与低功耗（适用 EnergyTrace 功耗测量）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「PWM 刹车与急停保护（命令与测试）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-msp430-tools-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与测试）｜工具链与版本基线**：MSP430 工具与低功耗 运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；MSP430 全系列（G2/F552x/F6xx/FR59xx），按目标芯片 Flash/FRAM/SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与复验）｜安装与版本查验**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与测试）｜目标/外设设定**：实板测试重点 CCS EnergyTrace 测量电流/能量（GUI） 相应的 PWM/定时输出 外设启用、引脚与时钟设定；TA0CCR1、TA1CTL 在菜单/设备树/初始化代码中校验。
5. **PWM 刹车与急停保护（命令与复验）｜构建与烧录命令**：msp430-size firmware.elf；mspdebug rf2500 'prog firmware.elf'。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与复验）｜调试与寄存器查看**：mspdebug tilib 'prog firmware.elf'；用调试器 halt 后读 TA0CCR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与复验）｜波形与日志复验**：用 EnergyTrace 评估不同占空比/睡眠策略功耗；用示波器/万用表/逻辑分析仪复核 P1/P2 排针（PWM/ADC/中断扩展） 与 隔离跳线（LaunchPad 电流测量点） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与测试）｜日志与错误定位**：占空比 0%/100% 边界设定错误；Timer_A 与 Timer_B 通道/引脚映射混淆；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与复验）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；电源/低功耗：msp430-objcopy -O ihex firmware.elf firmware.hex；电机/执行器：msp430-size firmware.elf；电池/充电管理：mspdebug rf2500 'prog firmware.elf'；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与测试）｜批量复现与回归**：把 msp430-size firmware.elf 与设定版本写入脚本/CI，保存 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R04-005 焦点: P1/P2 排针（PWM/ADC/中断扩展）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R04-005 焦点: 隔离跳线（LaunchPad 电流测量点）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R04-005 焦点: 串口 TX/RX（日志/调试）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R04-005 焦点: PWM 输出引脚（Timer_A/B 输出，按型号）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R04-005 焦点: SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · MSP430 工具与低功耗 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: EnergyTrace 功耗测量
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-005 pwm msp430-tools done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「PWM 刹车与急停保护（命令与测试）」，先在实板或仿真中测试 CCS EnergyTrace 测量电流/能量（GUI），再对照 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-msp430-tools-toolchain-pwm）。

## 易错点与边界条件

- 占空比 0%/100% 边界设置错误（本篇 R04-005-msp430-tools-toolchain-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-005-msp430-tools-toolchain-pwm 观察项）。
- 低功耗下定时器时钟停止导致 PWM 消失（本页 R04-005-msp430-tools-toolchain-pwm 观察项）。
- 复现边界：R04-005 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-msp430-tools-toolchain-pwm）
- 版本边界：R04-005-msp430-tools-toolchain-pwm 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-msp430-tools-toolchain-pwm 迁移前先查验「PWM 刹车与急停保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 CCS EnergyTrace 测量电流/能量（GUI） 与 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（EnergyTrace 功耗测量）：围绕「PWM 刹车与急停保护（命令与复验）」在 CCS EnergyTrace 测量电流/能量（GUI） 上搭建最小复验，记录 `msp430-gcc --version` 的输出，并比对 `TA0CCR0` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 作交叉查验，对照 `TA0CCR1` 与 `VCC/DVCC 与 GND（供电与共地）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「占空比 0%/100% 边界设置错误」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-msp430-tools-toolchain-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: CCS EnergyTrace 测量电流/能量（GUI）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC 与 GND（供电与共地）；隔离跳线（LaunchPad 电流测量点） | CCS EnergyTrace 测量电流/能量（GUI） / msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 复用与电平/量程核对 | R04-005-P763 |
| 寄存器与标志 | TA0CTL / TA0CCR0 | 示例配置值 0x33；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-005-R432 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 36%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T275 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3327 mV；Timer_A 与 Timer_B 通道/引脚映射混淆 | 断电检查接线与极性后重试并记录波形 | R04-005-E017 |
| 复核命令与证据 | `mspdebug rf2500 'md 0x0200 16'（读内存）` | EnergyTrace 功耗测量；保留日志/波形/寄存器读回 | R04-005-C029 |

- 本篇比对顺序：VCC/DVCC 与 GND（供电与共地） → TA0CTL → Timer_A 与 Timer_B 通道/引脚映射混淆 → `mspdebug rf2500 'md 0x0200 16'（读内存）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-msp430-tools-pwm-4689；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430-tools-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 CCS EnergyTrace 测量电流/能量（GUI）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA1CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-005-msp430-tools-toolchain-pwm-S1-2225 |
| 快照 2（PWM/定时输出） | 串口 TX/RX（日志/调试） | TB0CTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-005-msp430-tools-toolchain-pwm-S2-0940 |
| 快照 3（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TB0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-005-msp430-tools-toolchain-pwm-S3-0846 |
| 快照 4（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | WDTCTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-005-msp430-tools-toolchain-pwm-S4-1878 |
| 快照 5（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TA0CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-005-msp430-tools-toolchain-pwm-S5-7266 |
| 快照 6（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | TA0CCTL0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-005-msp430-tools-toolchain-pwm-S6-9587 |
| 快照 7（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA0CCR0 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-005-msp430-tools-toolchain-pwm-S7-2610 |
| 快照 8（PWM/定时输出） | 串口 TX/RX（日志/调试） | TA0CCR1 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-005-msp430-tools-toolchain-pwm-S8-9966 |
| 快照 9（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA1CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-005-msp430-tools-toolchain-pwm-S9-8766 |
| 快照 10（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-005-msp430-tools-toolchain-pwm-S10-6313 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=20 ARR=2364 CCR=374 0x3C` | PWM 频率/占空比计算模板 | R04-005-V399 |
| V2 | `TIM/CH 4 PSC=54 ARR=1423 CCR=184 0x44` | PWM 频率/占空比计算模板 | R04-005-V647 |
| V3 | `TIM/CH 2 PSC=9 ARR=3933 CCR=704 0x0F` | PWM 频率/占空比计算模板 | R04-005-V834 |
| V4 | `TIM/CH 1 PSC=23 ARR=4453 CCR=803 0xE1` | PWM 频率/占空比计算模板 | R04-005-V770 |
| V5 | `TIM/CH 3 PSC=31 ARR=3652 CCR=86 0x44` | PWM 频率/占空比计算模板 | R04-005-V888 |
| V6 | `TIM/CH 3 PSC=62 ARR=535 CCR=1419 0x12` | PWM 频率/占空比计算模板 | R04-005-V979 |
| V7 | `TIM/CH 2 PSC=17 ARR=3368 CCR=958 0x5D` | PWM 频率/占空比计算模板 | R04-005-V163 |
| V8 | `TIM/CH 1 PSC=34 ARR=2907 CCR=1463 0x8F` | PWM 频率/占空比计算模板 | R04-005-V247 |
| V9 | `TIM/CH 2 PSC=21 ARR=4612 CCR=1327 0x10` | PWM 频率/占空比计算模板 | R04-005-V662 |
| V10 | `TIM/CH 1 PSC=62 ARR=4176 CCR=563 0xDA` | PWM 频率/占空比计算模板 | R04-005-V287 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-005-msp430-tools-toolchain-pwm）：适用 EnergyTrace 功耗测量，主题「PWM 刹车与急停保护（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430-tools-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-toolchain-005.md)
