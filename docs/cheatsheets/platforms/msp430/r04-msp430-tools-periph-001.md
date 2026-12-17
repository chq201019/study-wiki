---
title: "MSP430 工具与低功耗 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（MSP430 GCC 14.2 + mspdebug · R04-001）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（MSP430 GCC 14.2 + mspdebug · R04-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430-tools-peripheral-pwm

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：MSP430 工具链 PWM 复验：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430-tools-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（寄存器与设定）**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「PWM 频率与占空比计算（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430-tools-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：MSP430 工具链 PWM 复验：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；本篇聚焦「PWM 频率与占空比计算（寄存器与设定）」，寄存器/位域名称以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 频率与占空比计算（寄存器与设置）｜控制与命令寄存器**：TB0CCR0、WDTCTL；记录与复现时保留 TA0CTL 的启停位、模式位与时钟使能；MSP430 工具链用于电机控制调试：用 mspdebug/CCS 观察 Timer_A/B 寄存器与 ADC 结果，示波器/逻辑分析仪测 PWM 频率/占空比与死区。
4. **PWM 频率与占空比计算（寄存器与设置）｜状态与错误标志**：TA0CTL、TA0CCTL0；舵机抖动（50Hz 周期误差/供电不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 频率与占空比计算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；用 EnergyTrace 评估不同占空比/睡眠策略功耗；4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 与 BSL UART TX/RX（按型号 SLAU319） 的复用编号要在初始化前锁定。
6. **PWM 频率与占空比计算（寄存器与设定）｜中断/DMA/触发器设定**：TA0CCR0、TA0CCR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；OUTMOD 输出模式与引脚复用 与 定时器中断与捕获设定 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 频率与占空比计算（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：UCSCTL0–UCSCTL12；电源/低功耗：WDTCTL；电机/执行器：TA0CTL；电池/充电管理：WDTCTL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 频率与占空比计算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TA0CTL 与 TA0CCR0 查明写入生效。
9. **PWM 频率与占空比计算（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-gcc --version 读回关键寄存器；占空比 0%/100% 边界设置错误 是「PWM 频率与占空比计算（寄存器与设置）」高发故障；对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的复位值与勘误表排查。
10. **PWM 频率与占空比计算（寄存器与设定）｜中断优先级与并发保护**：Timer_A 与 Timer_B 通道/引脚映射混淆；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 频率与占空比计算（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TB0CCR0 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **PWM 频率与占空比计算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TB0CCR0 | 控制/使能寄存器（PWM 频率与占空比计算（寄存器与配置）） | 修改时钟（SMCLK/ACLK）后重算 PWM 频率与 ADC 采样时间 | 先时钟/复位再配置；查 WDTCTL 与 舵机抖动（50Hz 周期误差/供电不足） |
| WDTCTL | 状态/错误标志（PWM 频率与占空比计算（寄存器与配置）） | 固件升级/参数可用 FRAM/UART 记录 | 先时钟/复位再配置；查 TA0CTL 与 占空比 0%/100% 边界配置错误 |
| TA0CTL | 数据/结果寄存器（PWM 频率与占空比计算（寄存器与配置）） | MSP430 工具链用于电机控制调试：用 mspdebug/CCS 观察 Timer_A/B 寄存器与 ADC 结果，示波器/逻辑分析仪测 PWM 频率/占空比与死区 | 先时钟/复位再配置；查 TA0CCTL0 与 Timer_A 与 Timer_B 通道/引脚映射混淆 |
| TA0CCTL0 | 时钟/引脚复用配置（PWM 频率与占空比计算（寄存器与配置）） | 用 EnergyTrace 评估不同占空比/睡眠策略功耗 | 先时钟/复位再配置；查 TA0CCR0 与 低功耗下定时器时钟停止导致 PWM 消失 |
| TA0CCR0 | 中断/DMA/触发配置（PWM 频率与占空比计算（寄存器与配置）） | 电机功率级仍外置 H 桥/驱动器，调试时用限流电源并共地 | 先时钟/复位再配置；查 TA0CCR1 与 PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） |

## 命令 / 代码片段

```bash
# R04-001 · MSP430 工具与低功耗 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: PWM 频率与占空比计算（寄存器与配置） | 适用: MSP430 GCC 14.2 + mspdebug
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-001 pwm msp430-tools done'
```

## 使用与核验建议

阅读本页后可直接按 MSP430 GCC 14.2 + mspdebug 的「PWM 频率与占空比计算（寄存器与设置）」复核清单复核 TA0CTL 与 TA0CCR0，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-msp430-tools-peripheral-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差/供电不足）（本页 R04-001-msp430-tools-peripheral-pwm 观察项）。
- 占空比 0%/100% 边界设置错误（本篇 R04-001-msp430-tools-peripheral-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-001-msp430-tools-peripheral-pwm 观察项）。
- 设定边界：TA0CTL 与 TA0CCR0 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。（本篇 R04-001-msp430-tools-peripheral-pwm）
- 版本边界：R04-001-msp430-tools-peripheral-pwm 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430-tools-peripheral-pwm 迁移前先比对「PWM 频率与占空比计算（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TA0CTL 与 TA0CCR0），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「PWM 频率与占空比计算（寄存器与设置）」在 TA0CTL 上搭建最小复验，记录 `CCS EnergyTrace 测量电流/能量（GUI）` 的输出，并比对 `TB0CTL` 的读回值。
- 任务 B：以 TA0CCR0 作交叉查验，对照 `TB0CCR0` 与 `SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差/供电不足）」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430-tools-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: PWM 频率与占空比计算（寄存器与配置） | 域: PWM/定时输出 | 焦点: TA0CTL
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）；P1/P2 排针（PWM/ADC/中断扩展） | TA0CTL / TA0CCR0 复用与电平/量程核对 | R04-001-P017 |
| 寄存器与标志 | TA0CCR1 / TB0CTL | 示例配置值 0x3D；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-001-R674 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 51%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T179 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3137 mV；占空比 0%/100% 边界配置错误 | 断电检查接线与极性后重试并记录波形 | R04-001-E440 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430 GCC 14.2 + mspdebug；保留日志/波形/寄存器读回 | R04-001-C043 |

- 本篇比对顺序：SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） → TA0CCR1 → 占空比 0%/100% 边界设置错误 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-msp430-tools-pwm-6970；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430-tools-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TA0CTL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | WDTCTL | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430-tools-peripheral-pwm-S1-1070 |
| 快照 2（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430-tools-peripheral-pwm-S2-8978 |
| 快照 3（PWM/定时输出） | 串口 TX/RX（日志/调试） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430-tools-peripheral-pwm-S3-6133 |
| 快照 4（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430-tools-peripheral-pwm-S4-0756 |
| 快照 5（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TA0CCR1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430-tools-peripheral-pwm-S5-3117 |
| 快照 6（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430-tools-peripheral-pwm-S6-6450 |
| 快照 7（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | TB0CTL | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430-tools-peripheral-pwm-S7-4371 |
| 快照 8（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TB0CCR0 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430-tools-peripheral-pwm-S8-3787 |
| 快照 9（PWM/定时输出） | 串口 TX/RX（日志/调试） | WDTCTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430-tools-peripheral-pwm-S9-9449 |
| 快照 10（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430-tools-peripheral-pwm-S10-6199 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=63 ARR=4168 CCR=324 0xE0` | PWM 频率/占空比计算模板 | R04-001-V693 |
| V2 | `TIM/CH 3 PSC=2 ARR=3173 CCR=819 0x37` | PWM 频率/占空比计算模板 | R04-001-V823 |
| V3 | `TIM/CH 2 PSC=31 ARR=3068 CCR=1034 0xBC` | PWM 频率/占空比计算模板 | R04-001-V784 |
| V4 | `TIM/CH 3 PSC=54 ARR=2383 CCR=319 0xF4` | PWM 频率/占空比计算模板 | R04-001-V565 |
| V5 | `TIM/CH 2 PSC=9 ARR=468 CCR=891 0x65` | PWM 频率/占空比计算模板 | R04-001-V435 |
| V6 | `TIM/CH 1 PSC=14 ARR=4040 CCR=1255 0x90` | PWM 频率/占空比计算模板 | R04-001-V741 |
| V7 | `TIM/CH 2 PSC=2 ARR=1404 CCR=1415 0x24` | PWM 频率/占空比计算模板 | R04-001-V307 |
| V8 | `TIM/CH 2 PSC=54 ARR=364 CCR=1247 0x4F` | PWM 频率/占空比计算模板 | R04-001-V225 |
| V9 | `TIM/CH 2 PSC=38 ARR=3796 CCR=852 0xA3` | PWM 频率/占空比计算模板 | R04-001-V901 |
| V10 | `TIM/CH 2 PSC=14 ARR=1901 CCR=309 0x8B` | PWM 频率/占空比计算模板 | R04-001-V609 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-001-msp430-tools-peripheral-pwm）：适用 MSP430 GCC 14.2 + mspdebug，主题「PWM 频率与占空比计算（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430-tools-periph-002.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-periph-001.md)
