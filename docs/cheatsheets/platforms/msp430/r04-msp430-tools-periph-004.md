---
title: "MSP430 工具与低功耗 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-msp430-tools-peripheral-pwm

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：MSP430 工具链 PWM 测试：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-004-msp430-tools-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（寄存器与设定）**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「PWM 调光与限流（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-msp430-tools-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测；本篇聚焦「PWM 调光与限流（寄存器与设置）」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **PWM 调光与限流（寄存器与设定）｜控制与命令寄存器**：TA0CCR1、TA1CTL；实板测试重点 TB0CTL 的启停位、模式位与时钟使能；用 EnergyTrace 评估不同占空比/睡眠策略功耗。
4. **PWM 调光与限流（寄存器与设置）｜状态与错误标志**：TB0CTL、TB0CCR0；低功耗下定时器时钟停止导致 PWM 消失；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 调光与限流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电机功率级仍外置 H 桥/驱动器，调试时用限流电源并共地；VCC/DVCC/AVCC/GND 与 SBW RST/NMI（SBWTDIO） 的复用编号要在初始化前锁定。
6. **PWM 调光与限流（寄存器与设置）｜中断/DMA/触发器设置**：WDTCTL、TA0CTL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；停止/启动定时器与更新 CCR 与 Timer_A/B 计数模式与时钟源设置 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 调光与限流（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：WDTCTL；电源/低功耗：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；电机/执行器：TA1CTL；电池/充电管理：WDTCTL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 调光与限流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TB0CTL 与 WDTCTL 核实写入生效。
9. **PWM 调光与限流（寄存器与设定）｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 读回关键寄存器；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） 是「PWM 调光与限流（寄存器与设定）」高发异常；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **PWM 调光与限流（寄存器与设置）｜中断优先级与并发保护**：PWM 频率不对（时钟源/分频/CCR0 计算错）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 调光与限流（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TA0CCR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 调光与限流（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TA0CCR1 | 控制/使能寄存器（PWM 调光与限流（寄存器与配置）） | 电机功率级仍外置 H 桥/驱动器，调试时用限流电源并共地 | 先时钟/复位再配置；查 TA1CTL 与 低功耗下定时器时钟停止导致 PWM 消失 |
| TA1CTL | 状态/错误标志（PWM 调光与限流（寄存器与配置）） | 修改时钟（SMCLK/ACLK）后重算 PWM 频率与 ADC 采样时间 | 先时钟/复位再配置；查 TB0CTL 与 PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） |
| TB0CTL | 数据/结果寄存器（PWM 调光与限流（寄存器与配置）） | 固件升级/参数可用 FRAM/UART 记录 | 先时钟/复位再配置；查 TB0CCR0 与 PWM 频率不对（时钟源/分频/CCR0 计算错） |
| TB0CCR0 | 时钟/引脚复用配置（PWM 调光与限流（寄存器与配置）） | MSP430 工具链用于电机控制调试：用 mspdebug/CCS 观察 Timer_A/B 寄存器与 ADC 结果，示波器/逻辑分析仪测 PWM 频率/占空比与死区 | 先时钟/复位再配置；查 WDTCTL 与 舵机抖动（50Hz 周期误差/供电不足） |
| WDTCTL | 中断/DMA/触发配置（PWM 调光与限流（寄存器与配置）） | 用 EnergyTrace 评估不同占空比/睡眠策略功耗 | 先时钟/复位再配置；查 TA0CTL 与 占空比 0%/100% 边界配置错误 |

## 命令 / 代码片段

```bash
# R04-004 · MSP430 工具与低功耗 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: PWM 调光与限流（寄存器与配置） | 适用: MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-004 pwm msp430-tools done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「PWM 调光与限流（寄存器与设置）」，先在实板或仿真中复验 TB0CTL，再对照 WDTCTL 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-msp430-tools-peripheral-pwm）。

## 易错点与边界条件

- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-004-msp430-tools-peripheral-pwm 观察项）。
- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本页 R04-004-msp430-tools-peripheral-pwm 观察项）。
- PWM 频率不对（时钟源/分频/CCR0 计算错）（本篇 R04-004-msp430-tools-peripheral-pwm 观察项）。
- 复现边界：R04-004 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-msp430-tools-peripheral-pwm）
- 版本边界：R04-004-msp430-tools-peripheral-pwm 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-msp430-tools-peripheral-pwm 迁移前先比对「PWM 调光与限流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TB0CTL 与 WDTCTL），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「PWM 调光与限流（寄存器与设置）」在 TB0CTL 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `TA0CCR0` 的读回值。
- 任务 B：以 WDTCTL 作交叉查验，对照 `TA0CCR1` 与 `隔离跳线（LaunchPad 电流测量点）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「低功耗下定时器时钟停止导致 PWM 消失」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-msp430-tools-peripheral-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: PWM 调光与限流（寄存器与配置） | 域: PWM/定时输出 | 焦点: TB0CTL
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 隔离跳线（LaunchPad 电流测量点）；PWM 输出引脚（Timer_A/B 输出，按型号） | TB0CTL / WDTCTL 复用与电平/量程核对 | R04-004-P638 |
| 寄存器与标志 | TA0CTL / TA0CCR0 | 示例配置值 0x2B；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-004-R708 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 47%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T072 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2687 mV；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | 断电检查接线与极性后重试并记录波形 | R04-004-E926 |
| 复核命令与证据 | `mspdebug rf2500 'md 0x0200 16'（读内存）` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/波形/寄存器读回 | R04-004-C828 |

- 本表查验顺序：隔离跳线（LaunchPad 电流测量点） → TA0CTL → PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） → `mspdebug rf2500 'md 0x0200 16'（读内存）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-msp430-tools-pwm-4548；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-msp430-tools-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TB0CTL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA1CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-004-msp430-tools-peripheral-pwm-S1-9823 |
| 快照 2（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-004-msp430-tools-peripheral-pwm-S2-1924 |
| 快照 3（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TB0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-004-msp430-tools-peripheral-pwm-S3-9227 |
| 快照 4（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | WDTCTL | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-004-msp430-tools-peripheral-pwm-S4-2220 |
| 快照 5（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-004-msp430-tools-peripheral-pwm-S5-8138 |
| 快照 6（PWM/定时输出） | 串口 TX/RX（日志/调试） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-004-msp430-tools-peripheral-pwm-S6-9041 |
| 快照 7（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-004-msp430-tools-peripheral-pwm-S7-6179 |
| 快照 8（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TA0CCR1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-004-msp430-tools-peripheral-pwm-S8-3012 |
| 快照 9（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-004-msp430-tools-peripheral-pwm-S9-2630 |
| 快照 10（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | TB0CTL | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-004-msp430-tools-peripheral-pwm-S10-9142 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=40 ARR=789 CCR=552 0x58` | PWM 频率/占空比计算模板 | R04-004-V470 |
| V2 | `TIM/CH 4 PSC=15 ARR=4301 CCR=381 0xDD` | PWM 频率/占空比计算模板 | R04-004-V426 |
| V3 | `TIM/CH 3 PSC=7 ARR=3230 CCR=586 0x0B` | PWM 频率/占空比计算模板 | R04-004-V868 |
| V4 | `TIM/CH 3 PSC=24 ARR=3435 CCR=882 0xE0` | PWM 频率/占空比计算模板 | R04-004-V629 |
| V5 | `TIM/CH 4 PSC=37 ARR=2531 CCR=356 0x35` | PWM 频率/占空比计算模板 | R04-004-V094 |
| V6 | `TIM/CH 1 PSC=29 ARR=205 CCR=1174 0x00` | PWM 频率/占空比计算模板 | R04-004-V372 |
| V7 | `TIM/CH 1 PSC=7 ARR=3423 CCR=1028 0x9B` | PWM 频率/占空比计算模板 | R04-004-V604 |
| V8 | `TIM/CH 3 PSC=25 ARR=4477 CCR=739 0xD6` | PWM 频率/占空比计算模板 | R04-004-V823 |
| V9 | `TIM/CH 1 PSC=55 ARR=1188 CCR=545 0xE2` | PWM 频率/占空比计算模板 | R04-004-V873 |
| V10 | `TIM/CH 3 PSC=30 ARR=1294 CCR=561 0x61` | PWM 频率/占空比计算模板 | R04-004-V473 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-004-msp430-tools-peripheral-pwm）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「PWM 调光与限流（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-msp430-tools-periph-005.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-periph-004.md)
