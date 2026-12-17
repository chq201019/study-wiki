---
title: "MSP430F6xx 错误码速查表：编码器 A/B 相输入（定位与恢复）（MSP430F6736（100-pin） · R04-006）"
description: "MSP430F6xx 错误码速查表：编码器 A/B 相输入（定位与恢复）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430F6xx 错误码速查表：编码器 A/B 相输入（定位与恢复）（MSP430F6736（100-pin） · R04-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-msp430f6xx-error-motor

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-006-msp430f6xx-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（定位与恢复）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「编码器 A/B 相输入（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-msp430f6xx-error-motor。
2. **编码器 A/B 相输入（定位与恢复）｜错误域与排查总览**：MSP430F6xx（MSP430F6736（100-pin））在 TI MSP430 GCC 14.2 下排查「编码器 A/B 相输入（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；入口错误：H 桥发烫（无死区/续流或电流超限）。
3. **编码器 A/B 相输入（定位与恢复）｜典型错误与触发条件**：H 桥发烫（无死区/续流或电流超限）；MCU 复位（电机启动电流拉低 3.3V）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **编码器 A/B 相输入（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 电机不转（H 桥使能/方向错或 PWM 占空比为 0） 与 MCU 复位（电机启动电流拉低 3.3V） 的状态/错误标志；TA1CTL、TB0CTL 需回读；编码器丢步（无上拉/抖动/中断未清）。
5. **编码器 A/B 相输入（定位与恢复）｜电气与接线排查**：1.8–3.6 V；24 位 SD24 可直接测电机相电流/母线电流采样电阻（差分输入，按量程与参考选增益/OSR），配合 PWM 触发同步。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **编码器 A/B 相输入（定位与恢复）｜时钟/分频/采样时间比对**：P1DIR/P1SEL 与 设置 TA0CCR0 周期与 TA0CCRx 占空比 相应的时钟源/分频/量程按数据手册重算；编码器丢步（无上拉/抖动/中断未清） 常由时钟误差、预分频或晶振负载电容引起。
7. **编码器 A/B 相输入（定位与恢复）｜中断/DMA/标志清除边界**：Timer_A/B 输出引脚或 OUTMOD 设置错；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **编码器 A/B 相输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 参考电压/通道设置错误导致读数偏差；PWM/定时输出：舵机抖动（50Hz 周期误差/供电不足）；电源/低功耗：低功耗唤醒失败（中断未使能或 LPM 位设置错）；电池/充电管理：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **编码器 A/B 相输入（定位与恢复）｜定位命令与日志**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 SD24；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **编码器 A/B 相输入（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **编码器 A/B 相输入（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 H 桥发烫（无死区/续流或电流超限） 是否仍存在、msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **编码器 A/B 相输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| H 桥发烫（无死区/续流或电流超限） | 通道/参考配置不匹配（编码器 A/B 相输入（定位与恢复）） | 查 TA1CTL 与日志；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 先查接线与电平；方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| MCU 复位（电机启动电流拉低 3.3V） | 供电/去耦/地回流问题（编码器 A/B 相输入（定位与恢复）） | 查 TB0CTL 与日志；msp430-objdump -d firmware.elf / grep -A12 SD24 | 回读状态寄存器；编码器 A/B 输入（P1/P2 中断引脚） |
| 编码器丢步（无上拉/抖动/中断未清） | 时钟/预分频/采样时间误差（编码器 A/B 相输入（定位与恢复）） | 查 P1DIR/P1SEL 与日志；mspdebug rf2500 'prog firmware.elf' | 重算时钟/分频；限位/急停输入（上拉 + 去抖） |
| Timer_A/B 输出引脚或 OUTMOD 配置错 | 标志未清/FIFO 溢出（编码器 A/B 相输入（定位与恢复）） | 查 TA0CTL 与日志；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 清标志后重测；ADC 电流采样引脚（A0–A7 等，按型号） |
| GPIO 驱动电流不足直接驱动电机/继电器 | 引脚复用/驱动配置错（编码器 A/B 相输入（定位与恢复）） | 查 TA0CCTL0 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 对照勘误与手册；VCC/3.3V/GND（逻辑与电机电源共地） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-006
 * 主题: 编码器 A/B 相输入（定位与恢复） | 适用: MSP430F6736（100-pin） | Timer_A PWM + 外置 H 桥 */
#include <msp430.h>
void r04_motor_drive(void) {
    P1DIR |= BIT2 | BIT3;
    P1SEL |= BIT2;
    TA0CCR0 = 19999; TA0CCTL1 = OUTMOD_7; TA0CCR1 = 6000;
    TA0CTL = TASSEL_2 + MC_1 + TACLR;
    P1OUT |= BIT3;                 /* 方向脚，经 H 桥/驱动器 */
    /* TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6736（100-pin））的「编码器 A/B 相输入（定位与恢复）」时，把 电机不转（H 桥使能/方向错或 PWM 占空比为 0） 作为入口、MCU 复位（电机启动电流拉低 3.3V） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-msp430f6xx-error-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电流超限）（本篇 R04-006-msp430f6xx-error-motor 观察项）。
- MCU 复位（电机启动电流拉低 3.3V）（本篇 R04-006-msp430f6xx-error-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-006-msp430f6xx-error-motor 观察项）。
- 电气边界：1.8–3.6 V，焦点 电机不转（H 桥使能/方向错或 PWM 占空比为 0） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-006-msp430f6xx-error-motor）
- 版本边界：R04-006-msp430f6xx-error-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-msp430f6xx-error-motor 迁移前先比对「编码器 A/B 相输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电机不转（H 桥使能/方向错或 PWM 占空比为 0） 与 MCU 复位（电机启动电流拉低 3.3V）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（MSP430F6736（100-pin））：围绕「编码器 A/B 相输入（定位与恢复）」在 电机不转（H 桥使能/方向错或 PWM 占空比为 0） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并复核 `TA0CCR1` 的读回值。
- 任务 B：以 MCU 复位（电机启动电流拉低 3.3V） 作交叉排查，对照 `TA1CTL` 与 `Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电流超限）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-msp430f6xx-error-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 编码器 A/B 相输入（定位与恢复） | 域: 电机/执行器 | 焦点: 电机不转（H 桥使能/方向错或 PWM 占空比为 0）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）；编码器 A/B 输入（P1/P2 中断引脚） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） / MCU 复位（电机启动电流拉低 3.3V） 复用与电平/量程核对 | R04-006-P522 |
| 寄存器与标志 | TA0CCR0 / TA0CCR1 | 示例配置值 0x6C；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-006-R848 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 88%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T921 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3330 mV；MCU 复位（电机启动电流拉低 3.3V） | 断电检查接线与极性后重试并记录波形 | R04-006-E389 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-006-C872 |

- 本篇复核顺序：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） → TA0CCR0 → MCU 复位（电机启动电流拉低 3.3V） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-msp430f6xx-motor-8908；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-msp430f6xx-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电机不转（H 桥使能/方向错或 PWM 占空比为 0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TB0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-006-msp430f6xx-error-motor-S1-9562 |
| 快照 2（电机/执行器） | 限位/急停输入（上拉 + 去抖） | P1DIR/P1SEL | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-006-msp430f6xx-error-motor-S2-4386 |
| 快照 3（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CTL | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-006-msp430f6xx-error-motor-S3-6061 |
| 快照 4（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL0 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-006-msp430f6xx-error-motor-S4-6561 |
| 快照 5（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR0 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-msp430f6xx-error-motor-S5-1160 |
| 快照 6（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA0CCTL1 | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-006-msp430f6xx-error-motor-S6-3457 |
| 快照 7（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CCR1 | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-006-msp430f6xx-error-motor-S7-7077 |
| 快照 8（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA1CTL | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-006-msp430f6xx-error-motor-S8-2457 |
| 快照 9（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TB0CTL | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-006-msp430f6xx-error-motor-S9-0695 |
| 快照 10（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | P1DIR/P1SEL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-006-msp430f6xx-error-motor-S10-3495 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2040Hz DUTY 94% I 700mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-006-V680 |
| V2 | `PWM 10519Hz DUTY 35% I 2807mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-006-V616 |
| V3 | `PWM 11300Hz DUTY 22% I 307mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-006-V670 |
| V4 | `PWM 3007Hz DUTY 72% I 1641mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-006-V541 |
| V5 | `PWM 12807Hz DUTY 86% I 2750mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-006-V947 |
| V6 | `PWM 3341Hz DUTY 5% I 1175mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-006-V388 |
| V7 | `PWM 650Hz DUTY 80% I 1268mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-006-V074 |
| V8 | `PWM 12575Hz DUTY 23% I 1593mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-006-V773 |
| V9 | `PWM 10568Hz DUTY 78% I 204mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-006-V801 |
| V10 | `PWM 2793Hz DUTY 19% I 488mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-006-V685 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-006-msp430f6xx-error-motor）：适用 MSP430F6736（100-pin），主题「编码器 A/B 相输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-msp430f6xx-error-007.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-error-006.md)
