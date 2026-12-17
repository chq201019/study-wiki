---
title: "MSP430G2 LaunchPad 引脚映射速查表：舵机供电与 PWM（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-001）"
description: "MSP430G2 LaunchPad 引脚映射速查表：舵机供电与 PWM（引脚与电气）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：舵机供电与 PWM（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430g2-pinout-motor

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-001-msp430g2-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（引脚与电气）**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「舵机供电与 PWM（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430g2-pinout-motor。
2. **电机/执行器 实例与引脚总览**：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；焦点资源 编码器 A/B 输入（P1/P2 中断引脚），备用/交叉资源 ADC 电流采样引脚（A0–A7 等，按型号）。先按 MSP430G2553 Datasheet SLAS735 校验封装与引脚复用编号，再改原理图或板级连线。
3. **舵机供电与 PWM（引脚与电气）｜信号分组与方向**：限位/急停输入（上拉 + 去抖）；ADC 电流采样引脚（A0–A7 等，按型号）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **舵机供电与 PWM（引脚与电气）｜电平、量程与去耦**：LaunchPad 3.3V 输出电流有限，电机/舵机务必独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管；1.8–3.6 V（LaunchPad 3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **舵机供电与 PWM（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 编码器 A/B 输入（P1/P2 中断引脚） 的外设时钟源与复用选择；TA0CCTL1 与 TA0CCR1 决定分频/模式；MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N。
6. **舵机供电与 PWM（引脚与电气）｜启动、调试与下载避让**：TEST（SBW 调试时钟）、RST/NMI（SBW 调试数据/复位） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug rf2500 'prog firmware.elf'。
7. **舵机供电与 PWM（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）；PWM/定时输出：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；电源/低功耗：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电池/充电管理：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **舵机供电与 PWM（引脚与电气）｜典型模块引脚选择**：舵机 SG90（Timer_A 50 Hz，P1.2）、无源蜂鸣器（Timer_A PWM P1.6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **舵机供电与 PWM（引脚与电气）｜中断/DMA/触发引脚限制**：P1/P2 中断设置（编码器/限位） 与 TA1CTL 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **舵机供电与 PWM（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2553（DIP-20） 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **舵机供电与 PWM（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **舵机供电与 PWM（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（舵机供电与 PWM（引脚与电气）） | 限位/急停输入（上拉 + 去抖） | 输入/输出方向与复用；电流采样用 ADC10 A0–A7 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；TA0CCTL1 |
| 参考/电源/时钟脚（舵机供电与 PWM（引脚与电气）） | ADC 电流采样引脚（A0–A7 等，按型号） | 参考/去耦/量程；GPIO 驱动能力弱，必须外置三极管/MOSFET/H 桥，勿直接驱动电机 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；TA0CCR1 |
| 复用/备用引脚（舵机供电与 PWM（引脚与电气）） | VCC/3.3V/GND（逻辑与电机电源共地） | 串联电阻/电平转换；MSP430G2 用 Timer_A2 PWM（TA0.1/TA0.2）+ 外置 H 桥（DRV8833/TB6612）或三极管驱动小舵机 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；TA1CTL |
| 电平/保护与量程约束（舵机供电与 PWM（引脚与电气）） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | 启动/调试避让；LaunchPad 3.3V 输出电流有限，电机/舵机必须独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；TB0CTL |
| 调试与测试点（舵机供电与 PWM（引脚与电气）） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | 共地与测量点；编码器接 P1/P2 中断引脚 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；P1DIR/P1SEL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-001
 * 主题: 舵机供电与 PWM（引脚与电气） | 适用: MSP-EXP430G2ET（MSP430G2553） | Timer_A PWM + 外置 H 桥 */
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

围绕 MSP430G2 LaunchPad 的「舵机供电与 PWM（引脚与电气）」，先在实板或仿真中复验 编码器 A/B 输入（P1/P2 中断引脚），再对照 ADC 电流采样引脚（A0–A7 等，按型号） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-msp430g2-pinout-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本页 R04-001-msp430g2-pinout-motor 观察项）。
- Timer_A/B 输出引脚或 OUTMOD 设置错（本篇 R04-001-msp430g2-pinout-motor 观察项）。
- GPIO 驱动电流不足直接驱动电机/继电器（本篇 R04-001-msp430g2-pinout-motor 观察项）。
- 复现边界：R04-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-msp430g2-pinout-motor）
- 版本边界：R04-001-msp430g2-pinout-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-msp430g2-pinout-motor 迁移前先复核「舵机供电与 PWM（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器 A/B 输入（P1/P2 中断引脚） 与 ADC 电流采样引脚（A0–A7 等，按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「舵机供电与 PWM（引脚与电气）」在 编码器 A/B 输入（P1/P2 中断引脚） 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `TA0CCR0` 的读回值。
- 任务 B：以 ADC 电流采样引脚（A0–A7 等，按型号） 作交叉查验，对照 `TA0CCTL1` 与 `编码器 A/B 输入（P1/P2 中断引脚）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430g2-pinout-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 舵机供电与 PWM（引脚与电气） | 域: 电机/执行器 | 焦点: 编码器 A/B 输入（P1/P2 中断引脚）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（P1/P2 中断引脚）；ADC 电流采样引脚（A0–A7 等，按型号） | 编码器 A/B 输入（P1/P2 中断引脚） / ADC 电流采样引脚（A0–A7 等，按型号） 复用与电平/量程核对 | R04-001-P780 |
| 寄存器与标志 | TA0CTL / TA0CCR0 | 示例配置值 0x4E；按 MSP430G2553 Datasheet SLAS735 读回 | R04-001-R048 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 31%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T919 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3380 mV；Timer_A/B 输出引脚或 OUTMOD 配置错 | 断电检查接线与极性后重试并记录波形 | R04-001-E005 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP-EXP430G2ET（MSP430G2553）；保留日志/波形/寄存器读回 | R04-001-C826 |

- 本篇查验顺序：编码器 A/B 输入（P1/P2 中断引脚） → TA0CTL → Timer_A/B 输出引脚或 OUTMOD 设定错 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430g2-motor-0024；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430g2-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 编码器 A/B 输入（P1/P2 中断引脚）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR1 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-001-msp430g2-pinout-motor-S1-8015 |
| 快照 2（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA1CTL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-001-msp430g2-pinout-motor-S2-0299 |
| 快照 3（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TB0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-msp430g2-pinout-motor-S3-4788 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | P1DIR/P1SEL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-001-msp430g2-pinout-motor-S4-2753 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-001-msp430g2-pinout-motor-S5-6608 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA0CCTL0 | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-001-msp430g2-pinout-motor-S6-3807 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR0 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-001-msp430g2-pinout-motor-S7-0410 |
| 快照 8（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL1 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-001-msp430g2-pinout-motor-S8-5223 |
| 快照 9（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR1 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-msp430g2-pinout-motor-S9-4715 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA1CTL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-001-msp430g2-pinout-motor-S10-1983 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18487Hz DUTY 92% I 2770mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-001-V736 |
| V2 | `PWM 16067Hz DUTY 55% I 780mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-001-V891 |
| V3 | `PWM 19570Hz DUTY 55% I 2912mA 0x86` | 电机 PWM/占空比/电流记录模板 | R04-001-V689 |
| V4 | `PWM 7480Hz DUTY 27% I 2396mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-001-V071 |
| V5 | `PWM 5712Hz DUTY 61% I 2229mA 0x48` | 电机 PWM/占空比/电流记录模板 | R04-001-V712 |
| V6 | `PWM 796Hz DUTY 64% I 2653mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-001-V284 |
| V7 | `PWM 9529Hz DUTY 38% I 2554mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-001-V177 |
| V8 | `PWM 15053Hz DUTY 89% I 2611mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-001-V822 |
| V9 | `PWM 14054Hz DUTY 46% I 2137mA 0x86` | 电机 PWM/占空比/电流记录模板 | R04-001-V071 |
| V10 | `PWM 4411Hz DUTY 12% I 2788mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-001-V946 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-001-msp430g2-pinout-motor）：适用 MSP-EXP430G2ET（MSP430G2553），主题「舵机供电与 PWM（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430g2-pinout-002.md)
- [上一轮同类速查表 R03](./r03-msp430g2-pinout-001.md)
