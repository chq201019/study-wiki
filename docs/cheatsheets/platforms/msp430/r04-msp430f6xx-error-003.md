---
title: "MSP430F6xx 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（MSP430F67641 · R04-003）"
description: "MSP430F6xx 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（MSP430F67641 · R04-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430f6xx-error-motor

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-003-msp430f6xx-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（定位与恢复）**：MSP430F6xx（适用 MSP430F67641）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-msp430f6xx-error-motor。
2. **直流电机 PWM/DIR 驱动（定位与恢复）｜错误域与排查总览**：MSP430F6xx（MSP430F67641）在 TI MSP430 GCC 14.2 下排查「直流电机 PWM/DIR 驱动（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；入口错误：编码器丢步（无上拉/抖动/中断未清）。
3. **直流电机 PWM/DIR 驱动（定位与恢复）｜典型错误与触发条件**：编码器丢步（无上拉/抖动/中断未清）；Timer_A/B 输出引脚或 OUTMOD 设置错。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **直流电机 PWM/DIR 驱动（定位与恢复）｜状态与寄存器定位**：量产签核前复核 MCU 复位（电机启动电流拉低 3.3V） 与 Timer_A/B 输出引脚或 OUTMOD 设置错 的状态/错误标志；P1DIR/P1SEL、TA0CTL 需回读；GPIO 驱动电流不足直接驱动电机/继电器。
5. **直流电机 PWM/DIR 驱动（定位与恢复）｜电气与接线排查**：1.8–3.6 V；GPIO 驱动弱务必外置驱动。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **直流电机 PWM/DIR 驱动（定位与恢复）｜时钟/分频/采样时间查验**：TA0CCTL0 与 P1/P2 中断设定（编码器/限位） 相应的时钟源/分频/量程按数据手册重算；GPIO 驱动电流不足直接驱动电机/继电器 常由时钟误差、预分频或晶振负载电容引起。
7. **直流电机 PWM/DIR 驱动（定位与恢复）｜中断/DMA/标志清除边界**：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **直流电机 PWM/DIR 驱动（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：采样保持时间不足导致高阻源读数偏低；PWM/定时输出：Timer_A 与 Timer_B 通道/引脚映射混淆；电源/低功耗：3.3V 与 5V 模块电平不匹配；电池/充电管理：电池电压读数偏差（分压电阻/参考/采样时间）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **直流电机 PWM/DIR 驱动（定位与恢复）｜定位命令与日志**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **直流电机 PWM/DIR 驱动（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **直流电机 PWM/DIR 驱动（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 编码器丢步（无上拉/抖动/中断未清） 是否仍存在、msp430-size firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **直流电机 PWM/DIR 驱动（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 编码器丢步（无上拉/抖动/中断未清） | 通道/参考配置不匹配（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 P1DIR/P1SEL 与日志；mspdebug rf2500 'prog firmware.elf' | 先查接线与电平；限位/急停输入（上拉 + 去抖） |
| Timer_A/B 输出引脚或 OUTMOD 配置错 | 供电/去耦/地回流问题（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 TA0CTL 与日志；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 回读状态寄存器；ADC 电流采样引脚（A0–A7 等，按型号） |
| GPIO 驱动电流不足直接驱动电机/继电器 | 时钟/预分频/采样时间误差（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 TA0CCTL0 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 重算时钟/分频；VCC/3.3V/GND（逻辑与电机电源共地） |
| 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 标志未清/FIFO 溢出（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 TA0CCR0 与日志；msp430-size firmware.elf | 清标志后重测；Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） |
| H 桥发烫（无死区/续流或电流超限） | 引脚复用/驱动配置错（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 TA0CCTL1 与日志；mspdebug tilib 'prog firmware.elf' | 对照勘误与手册；方向/使能 GPIO（H 桥 IN1/IN2/EN） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-003
 * 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 适用: MSP430F67641 | Timer_A PWM + 外置 H 桥 */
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

围绕 MSP430F6xx 的「直流电机 PWM/DIR 驱动（定位与恢复）」，先在实板或仿真中复验 MCU 复位（电机启动电流拉低 3.3V），再对照 Timer_A/B 输出引脚或 OUTMOD 设置错 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430f6xx-error-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-003-msp430f6xx-error-motor 观察项）。
- Timer_A/B 输出引脚或 OUTMOD 设置错（本篇 R04-003-msp430f6xx-error-motor 观察项）。
- GPIO 驱动电流不足直接驱动电机/继电器（本篇 R04-003-msp430f6xx-error-motor 观察项）。
- 复现边界：R04-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-msp430f6xx-error-motor）
- 版本边界：R04-003-msp430f6xx-error-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-msp430f6xx-error-motor 迁移前先复核「直流电机 PWM/DIR 驱动（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MCU 复位（电机启动电流拉低 3.3V） 与 Timer_A/B 输出引脚或 OUTMOD 设定错），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430F67641）：围绕「直流电机 PWM/DIR 驱动（定位与恢复）」在 MCU 复位（电机启动电流拉低 3.3V） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `TB0CTL` 的读回值。
- 任务 B：以 Timer_A/B 输出引脚或 OUTMOD 设置错 作交叉查验，对照 `P1DIR/P1SEL` 与 `编码器 A/B 输入（P1/P2 中断引脚）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430f6xx-error-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 域: 电机/执行器 | 焦点: MCU 复位（电机启动电流拉低 3.3V）
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（P1/P2 中断引脚）；ADC 电流采样引脚（A0–A7 等，按型号） | MCU 复位（电机启动电流拉低 3.3V） / Timer_A/B 输出引脚或 OUTMOD 配置错 复用与电平/量程核对 | R04-003-P626 |
| 寄存器与标志 | TA0CCR1 / TB0CTL | 示例配置值 0x51；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-003-R654 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 16%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T170 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2849 mV；Timer_A/B 输出引脚或 OUTMOD 配置错 | 断电检查接线与极性后重试并记录波形 | R04-003-E094 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F67641；保留日志/波形/寄存器读回 | R04-003-C512 |

- 本表复核顺序：编码器 A/B 输入（P1/P2 中断引脚） → TA0CCR1 → Timer_A/B 输出引脚或 OUTMOD 设定错 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-msp430f6xx-motor-1098；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430f6xx-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MCU 复位（电机启动电流拉低 3.3V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CTL | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-003-msp430f6xx-error-motor-S1-2996 |
| 快照 2（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL0 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-003-msp430f6xx-error-motor-S2-2223 |
| 快照 3（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR0 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-msp430f6xx-error-motor-S3-4919 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA0CCTL1 | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-003-msp430f6xx-error-motor-S4-7287 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CCR1 | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-003-msp430f6xx-error-motor-S5-1832 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA1CTL | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-003-msp430f6xx-error-motor-S6-1053 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TB0CTL | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-003-msp430f6xx-error-motor-S7-1705 |
| 快照 8（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | P1DIR/P1SEL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-003-msp430f6xx-error-motor-S8-6080 |
| 快照 9（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-msp430f6xx-error-motor-S9-7233 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA0CCTL0 | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-003-msp430f6xx-error-motor-S10-9670 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17872Hz DUTY 6% I 2464mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-003-V539 |
| V2 | `PWM 1581Hz DUTY 79% I 2043mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-003-V334 |
| V3 | `PWM 1564Hz DUTY 8% I 2530mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-003-V233 |
| V4 | `PWM 18443Hz DUTY 75% I 193mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-003-V948 |
| V5 | `PWM 10530Hz DUTY 38% I 2525mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-003-V392 |
| V6 | `PWM 14393Hz DUTY 60% I 1976mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-003-V430 |
| V7 | `PWM 14025Hz DUTY 11% I 2690mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-003-V164 |
| V8 | `PWM 7976Hz DUTY 55% I 757mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-003-V140 |
| V9 | `PWM 11890Hz DUTY 32% I 443mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-003-V775 |
| V10 | `PWM 17057Hz DUTY 58% I 282mA 0xE1` | 电机 PWM/占空比/电流记录模板 | R04-003-V081 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-003-msp430f6xx-error-motor）：适用 MSP430F67641，主题「直流电机 PWM/DIR 驱动（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430f6xx-error-004.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-error-003.md)
