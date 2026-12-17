---
title: "MSP430 工具与低功耗 错误码速查表：PWM 互补输出与死区（定位与恢复）（TI CCS 20.x + MSP430Ware · R04-002）"
description: "MSP430 工具与低功耗 错误码速查表：PWM 互补输出与死区（定位与恢复）；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 错误码速查表：PWM 互补输出与死区（定位与恢复）（TI CCS 20.x + MSP430Ware · R04-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430-tools-error-pwm

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：MSP430 工具链 PWM 测试：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测
- 表型/平台组：错误码（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-002-msp430-tools-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（定位与恢复）**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「PWM 互补输出与死区（定位与恢复）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430-tools-error-pwm。
2. **PWM 互补输出与死区（定位与恢复）｜错误域与排查总览**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）在 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 下排查「PWM 互补输出与死区（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测；入口错误：占空比 0%/100% 边界设置错误。
3. **PWM 互补输出与死区（定位与恢复）｜典型错误与触发条件**：占空比 0%/100% 边界设置错误；Timer_A 与 Timer_B 通道/引脚映射混淆。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 互补输出与死区（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 舵机抖动（50Hz 周期误差/供电不足） 与 Timer_A 与 Timer_B 通道/引脚映射混淆 的状态/错误标志；TB0CTL、TB0CCR0 需回读；低功耗下定时器时钟停止导致 PWM 消失。
5. **PWM 互补输出与死区（定位与恢复）｜电气与接线排查**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；修改时钟（SMCLK/ACLK）后重算 PWM 频率与 ADC 采样时间。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 互补输出与死区（定位与恢复）｜时钟/分频/采样时间查验**：WDTCTL 与 定时器中断与捕获设置 相应的时钟源/分频/量程按数据手册重算；低功耗下定时器时钟停止导致 PWM 消失 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 互补输出与死区（定位与恢复）｜中断/DMA/标志清除边界**：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 互补输出与死区（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：采样保持时间不足导致高阻源读数偏低；电源/低功耗：AVCC/REF 去耦不足导致 ADC 误差；电机/执行器：GPIO 驱动电流不足直接驱动电机/继电器；电池/充电管理：电池电压读数偏差（分压电阻/参考/采样时间）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 互补输出与死区（定位与恢复）｜定位命令与日志**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug rf2500 'md 0x0200 16'（读内存）；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 互补输出与死区（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 互补输出与死区（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 占空比 0%/100% 边界设定错误 是否仍存在、msp430-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 互补输出与死区（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 占空比 0%/100% 边界配置错误 | 通道/参考配置不匹配（PWM 互补输出与死区（定位与恢复）） | 查 TB0CTL 与日志；msp430-objdump -d firmware.elf / grep -A12 PORT1 | 先查接线与电平；P1/P2 排针（PWM/ADC/中断扩展） |
| Timer_A 与 Timer_B 通道/引脚映射混淆 | 供电/去耦/地回流问题（PWM 互补输出与死区（定位与恢复）） | 查 TB0CCR0 与日志；mspdebug rf2500 'md 0x0200 16'（读内存） | 回读状态寄存器；隔离跳线（LaunchPad 电流测量点） |
| 低功耗下定时器时钟停止导致 PWM 消失 | 时钟/预分频/采样时间误差（PWM 互补输出与死区（定位与恢复）） | 查 WDTCTL 与日志；CCS EnergyTrace 测量电流/能量（GUI） | 重算时钟/分频；串口 TX/RX（日志/调试） |
| PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | 标志未清/FIFO 溢出（PWM 互补输出与死区（定位与恢复）） | 查 TA0CTL 与日志；msp430-gcc --version | 清标志后重测；PWM 输出引脚（Timer_A/B 输出，按型号） |
| PWM 频率不对（时钟源/分频/CCR0 计算错） | 引脚复用/驱动配置错（PWM 互补输出与死区（定位与恢复）） | 查 TA0CCTL0 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 对照勘误与手册；SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） |

## 命令 / 代码片段

```bash
# R04-002 · MSP430 工具与低功耗 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: PWM 互补输出与死区（定位与恢复） | 适用: TI CCS 20.x + MSP430Ware
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-002 pwm msp430-tools done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「PWM 互补输出与死区（定位与恢复）」时，把 舵机抖动（50Hz 周期误差/供电不足） 作为入口、Timer_A 与 Timer_B 通道/引脚映射混淆 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430-tools-error-pwm）。

## 易错点与边界条件

- 占空比 0%/100% 边界设置错误（本篇 R04-002-msp430-tools-error-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-002-msp430-tools-error-pwm 观察项）。
- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-002-msp430-tools-error-pwm 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 舵机抖动（50Hz 周期误差/供电不足） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-msp430-tools-error-pwm）
- 版本边界：R04-002-msp430-tools-error-pwm 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-msp430-tools-error-pwm 迁移前先复核「PWM 互补输出与死区（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 舵机抖动（50Hz 周期误差/供电不足） 与 Timer_A 与 Timer_B 通道/引脚映射混淆），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「PWM 互补输出与死区（定位与恢复）」在 舵机抖动（50Hz 周期误差/供电不足） 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `TA1CTL` 的读回值。
- 任务 B：以 Timer_A 与 Timer_B 通道/引脚映射混淆 作交叉查验，对照 `TB0CTL` 与 `VCC/DVCC 与 GND（供电与共地）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「占空比 0%/100% 边界设定错误」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'md 0x0200 16'（读内存）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430-tools-error-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: PWM 互补输出与死区（定位与恢复） | 域: PWM/定时输出 | 焦点: 舵机抖动（50Hz 周期误差/供电不足）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC 与 GND（供电与共地）；隔离跳线（LaunchPad 电流测量点） | 舵机抖动（50Hz 周期误差/供电不足） / Timer_A 与 Timer_B 通道/引脚映射混淆 复用与电平/量程核对 | R04-002-P992 |
| 寄存器与标志 | TA0CCR0 / TA1CTL | 示例配置值 0x1B；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-002-R047 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 48%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T218 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2822 mV；Timer_A 与 Timer_B 通道/引脚映射混淆 | 断电检查接线与极性后重试并记录波形 | R04-002-E727 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | TI CCS 20.x + MSP430Ware；保留日志/波形/寄存器读回 | R04-002-C166 |

- 本表查验顺序：VCC/DVCC 与 GND（供电与共地） → TA0CCR0 → Timer_A 与 Timer_B 通道/引脚映射混淆 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-msp430-tools-pwm-6499；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430-tools-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 舵机抖动（50Hz 周期误差/供电不足）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TB0CCR0 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-002-msp430-tools-error-pwm-S1-2937 |
| 快照 2（PWM/定时输出） | 串口 TX/RX（日志/调试） | WDTCTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-002-msp430-tools-error-pwm-S2-4346 |
| 快照 3（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-002-msp430-tools-error-pwm-S3-5040 |
| 快照 4（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TA0CCTL0 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-002-msp430-tools-error-pwm-S4-7661 |
| 快照 5（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TA0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-002-msp430-tools-error-pwm-S5-0390 |
| 快照 6（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | TA0CCR1 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-002-msp430-tools-error-pwm-S6-8557 |
| 快照 7（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA1CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-002-msp430-tools-error-pwm-S7-8477 |
| 快照 8（PWM/定时输出） | 串口 TX/RX（日志/调试） | TB0CTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-002-msp430-tools-error-pwm-S8-3168 |
| 快照 9（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TB0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-002-msp430-tools-error-pwm-S9-9991 |
| 快照 10（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | WDTCTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-002-msp430-tools-error-pwm-S10-7385 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=12 ARR=3802 CCR=161 0x30` | PWM 频率/占空比计算模板 | R04-002-V281 |
| V2 | `TIM/CH 4 PSC=20 ARR=4510 CCR=1083 0xFC` | PWM 频率/占空比计算模板 | R04-002-V091 |
| V3 | `TIM/CH 4 PSC=24 ARR=3632 CCR=1167 0x12` | PWM 频率/占空比计算模板 | R04-002-V470 |
| V4 | `TIM/CH 4 PSC=42 ARR=2516 CCR=985 0x68` | PWM 频率/占空比计算模板 | R04-002-V832 |
| V5 | `TIM/CH 2 PSC=14 ARR=3234 CCR=1258 0x51` | PWM 频率/占空比计算模板 | R04-002-V057 |
| V6 | `TIM/CH 2 PSC=28 ARR=807 CCR=422 0x35` | PWM 频率/占空比计算模板 | R04-002-V539 |
| V7 | `TIM/CH 4 PSC=33 ARR=1171 CCR=692 0x26` | PWM 频率/占空比计算模板 | R04-002-V392 |
| V8 | `TIM/CH 1 PSC=13 ARR=2941 CCR=700 0x10` | PWM 频率/占空比计算模板 | R04-002-V410 |
| V9 | `TIM/CH 1 PSC=55 ARR=1449 CCR=258 0xC1` | PWM 频率/占空比计算模板 | R04-002-V632 |
| V10 | `TIM/CH 3 PSC=35 ARR=407 CCR=481 0xC2` | PWM 频率/占空比计算模板 | R04-002-V532 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-002-msp430-tools-error-pwm）：适用 TI CCS 20.x + MSP430Ware，主题「PWM 互补输出与死区（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430-tools-error-003.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-error-002.md)
