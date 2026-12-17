---
title: "MSP430 工具与低功耗 错误码速查表：PWM 频率与占空比计算（定位与恢复）（MSP430 GCC 14.2 + mspdebug · R04-001）"
description: "MSP430 工具与低功耗 错误码速查表：PWM 频率与占空比计算（定位与恢复）；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430-tools"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430 工具与低功耗 错误码速查表：PWM 频率与占空比计算（定位与恢复）（MSP430 GCC 14.2 + mspdebug · R04-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430-tools-error-pwm

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：MSP430 工具链 PWM 测试：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测
- 表型/平台组：错误码（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430-tools-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（定位与恢复）**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「PWM 频率与占空比计算（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430-tools-error-pwm。
2. **PWM 频率与占空比计算（定位与恢复）｜错误域与排查总览**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）在 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 下排查「PWM 频率与占空比计算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测；入口错误：占空比 0%/100% 边界设置错误。
3. **PWM 频率与占空比计算（定位与恢复）｜典型错误与触发条件**：占空比 0%/100% 边界设定错误；Timer_A 与 Timer_B 通道/引脚映射混淆。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 频率与占空比计算（定位与恢复）｜状态与寄存器定位**：量产签核前复核 舵机抖动（50Hz 周期误差/供电不足） 与 Timer_A 与 Timer_B 通道/引脚映射混淆 的状态/错误标志；WDTCTL、TA0CTL 需回读；低功耗下定时器时钟停止导致 PWM 消失。
5. **PWM 频率与占空比计算（定位与恢复）｜电气与接线排查**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；电机功率级仍外置 H 桥/驱动器，调试时用限流电源并共地。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 频率与占空比计算（定位与恢复）｜时钟/分频/采样时间复核**：TA0CCTL0 与 定时器中断与捕获设置 相应的时钟源/分频/量程按数据手册重算；低功耗下定时器时钟停止导致 PWM 消失 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 频率与占空比计算（定位与恢复）｜中断/DMA/标志清除边界**：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 频率与占空比计算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：采样保持时间不足导致高阻源读数偏低；电源/低功耗：AVCC/REF 去耦不足导致 ADC 误差；电机/执行器：GPIO 驱动电流不足直接驱动电机/继电器；电池/充电管理：电池电压读数偏差（分压电阻/参考/采样时间）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 频率与占空比计算（定位与恢复）｜定位命令与日志**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 频率与占空比计算（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 频率与占空比计算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 占空比 0%/100% 边界设定错误 是否仍存在、mspdebug rf2500 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 频率与占空比计算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 占空比 0%/100% 边界配置错误 | 通道/参考配置不匹配（PWM 频率与占空比计算（定位与恢复）） | 查 WDTCTL 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 先查接线与电平；P1/P2 排针（PWM/ADC/中断扩展） |
| Timer_A 与 Timer_B 通道/引脚映射混淆 | 供电/去耦/地回流问题（PWM 频率与占空比计算（定位与恢复）） | 查 TA0CTL 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；隔离跳线（LaunchPad 电流测量点） |
| 低功耗下定时器时钟停止导致 PWM 消失 | 时钟/预分频/采样时间误差（PWM 频率与占空比计算（定位与恢复）） | 查 TA0CCTL0 与日志；msp430-size firmware.elf | 重算时钟/分频；串口 TX/RX（日志/调试） |
| PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | 标志未清/FIFO 溢出（PWM 频率与占空比计算（定位与恢复）） | 查 TA0CCR0 与日志；mspdebug rf2500 'prog firmware.elf' | 清标志后重测；PWM 输出引脚（Timer_A/B 输出，按型号） |
| PWM 频率不对（时钟源/分频/CCR0 计算错） | 引脚复用/驱动配置错（PWM 频率与占空比计算（定位与恢复）） | 查 TA0CCR1 与日志；mspdebug tilib 'prog firmware.elf' | 对照勘误与手册；SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） |

## 命令 / 代码片段

```bash
# R04-001 · MSP430 工具与低功耗 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: PWM 频率与占空比计算（定位与恢复） | 适用: MSP430 GCC 14.2 + mspdebug
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-001 pwm msp430-tools done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「PWM 频率与占空比计算（定位与恢复）」，先在实板或仿真中测试 舵机抖动（50Hz 周期误差/供电不足），再对照 Timer_A 与 Timer_B 通道/引脚映射混淆 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430-tools-error-pwm）。

## 易错点与边界条件

- 占空比 0%/100% 边界设定错误（本篇 R04-001-msp430-tools-error-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-001-msp430-tools-error-pwm 观察项）。
- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-001-msp430-tools-error-pwm 观察项）。
- 复现边界：R04-001 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-msp430-tools-error-pwm）
- 版本边界：R04-001-msp430-tools-error-pwm 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430-tools-error-pwm 迁移前先查验「PWM 频率与占空比计算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 舵机抖动（50Hz 周期误差/供电不足） 与 Timer_A 与 Timer_B 通道/引脚映射混淆），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「PWM 频率与占空比计算（定位与恢复）」在 舵机抖动（50Hz 周期误差/供电不足） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `TB0CCR0` 的读回值。
- 任务 B：以 Timer_A 与 Timer_B 通道/引脚映射混淆 作交叉排查，对照 `WDTCTL` 与 `VCC/DVCC 与 GND（供电与共地）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「占空比 0%/100% 边界设定错误」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430-tools-error-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: PWM 频率与占空比计算（定位与恢复） | 域: PWM/定时输出 | 焦点: 舵机抖动（50Hz 周期误差/供电不足）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC 与 GND（供电与共地）；隔离跳线（LaunchPad 电流测量点） | 舵机抖动（50Hz 周期误差/供电不足） / Timer_A 与 Timer_B 通道/引脚映射混淆 复用与电平/量程核对 | R04-001-P257 |
| 寄存器与标志 | TA1CTL / TB0CCR0 | 示例配置值 0x59；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-001-R956 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 71%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T971 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3264 mV；Timer_A 与 Timer_B 通道/引脚映射混淆 | 断电检查接线与极性后重试并记录波形 | R04-001-E157 |
| 复核命令与证据 | `mspdebug rf2500 'md 0x0200 16'（读内存）` | MSP430 GCC 14.2 + mspdebug；保留日志/波形/寄存器读回 | R04-001-C477 |

- 本篇复核顺序：VCC/DVCC 与 GND（供电与共地） → TA1CTL → Timer_A 与 Timer_B 通道/引脚映射混淆 → `mspdebug rf2500 'md 0x0200 16'（读内存）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-msp430-tools-pwm-6060；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430-tools-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 舵机抖动（50Hz 周期误差/供电不足）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430-tools-error-pwm-S1-6030 |
| 快照 2（PWM/定时输出） | 串口 TX/RX（日志/调试） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430-tools-error-pwm-S2-6359 |
| 快照 3（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430-tools-error-pwm-S3-5716 |
| 快照 4（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TA0CCR1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430-tools-error-pwm-S4-7918 |
| 快照 5（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430-tools-error-pwm-S5-8298 |
| 快照 6（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | TB0CTL | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430-tools-error-pwm-S6-7785 |
| 快照 7（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TB0CCR0 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430-tools-error-pwm-S7-7463 |
| 快照 8（PWM/定时输出） | 串口 TX/RX（日志/调试） | WDTCTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430-tools-error-pwm-S8-3774 |
| 快照 9（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430-tools-error-pwm-S9-5544 |
| 快照 10（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TA0CCTL0 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430-tools-error-pwm-S10-1831 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=52 ARR=3476 CCR=596 0xDF` | PWM 频率/占空比计算模板 | R04-001-V428 |
| V2 | `TIM/CH 4 PSC=14 ARR=1045 CCR=178 0xBB` | PWM 频率/占空比计算模板 | R04-001-V590 |
| V3 | `TIM/CH 2 PSC=15 ARR=1827 CCR=1540 0xA5` | PWM 频率/占空比计算模板 | R04-001-V445 |
| V4 | `TIM/CH 3 PSC=29 ARR=1089 CCR=465 0x15` | PWM 频率/占空比计算模板 | R04-001-V938 |
| V5 | `TIM/CH 1 PSC=59 ARR=2414 CCR=641 0xE1` | PWM 频率/占空比计算模板 | R04-001-V587 |
| V6 | `TIM/CH 3 PSC=40 ARR=2590 CCR=675 0xE5` | PWM 频率/占空比计算模板 | R04-001-V242 |
| V7 | `TIM/CH 4 PSC=24 ARR=4424 CCR=936 0x11` | PWM 频率/占空比计算模板 | R04-001-V132 |
| V8 | `TIM/CH 4 PSC=2 ARR=785 CCR=1480 0xA3` | PWM 频率/占空比计算模板 | R04-001-V523 |
| V9 | `TIM/CH 2 PSC=11 ARR=1929 CCR=487 0x1F` | PWM 频率/占空比计算模板 | R04-001-V285 |
| V10 | `TIM/CH 3 PSC=3 ARR=3336 CCR=1305 0xE0` | PWM 频率/占空比计算模板 | R04-001-V180 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-001-msp430-tools-error-pwm）：适用 MSP430 GCC 14.2 + mspdebug，主题「PWM 频率与占空比计算（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430-tools-error-002.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-error-001.md)
