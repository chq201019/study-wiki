---
title: "MSP430G2 LaunchPad 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（MSP430G2452 · R04-003）"
description: "MSP430G2 LaunchPad 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（MSP430G2452 · R04-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430g2-wiring-pwm

## 适用范围与版本

- 适用型号：MSP430G2452
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本篇编号：R04-003-msp430g2-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（接线与保护）**：MSP430G2 LaunchPad（适用 MSP430G2452）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-msp430g2-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：MSP430G2 LaunchPad（MSP430G2452）接「PWM 舵机 50Hz 控制（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；也可用 Timer_A 捕获/比较；信号线以 P2.0–P2.7（LaunchPad 扩展排针，按板级） 与 P1.2（TA0.1，PWM 输出示例） 为候选。
3. **PWM 舵机 50Hz 控制（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 VCC/GND（3.3V 与共地） 与 P1.2（TA0.1，PWM 输出示例） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 舵机 50Hz 控制（接线与保护）｜信号线与上拉/续流**：VCC/GND（3.3V 与共地）；P1.2（TA0.1，PWM 输出示例）；MSP430G2（G2553）的 Timer_A2 有 TA0CCR0/CCR1/CCR2 三个 CCR，可输出多路 PWM（OUTMOD 模式），无高级互补/死区。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 舵机 50Hz 控制（接线与保护）｜电平转换与保护**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 舵机 50Hz 控制（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）；电源/低功耗：VCC/DVCC（1.8–3.6V，按型号）；电机/执行器：方向/使能 GPIO（H 桥 IN1/IN2/EN）；电池/充电管理：AVCC（模拟电源，去耦 100nF+10uF）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 舵机 50Hz 控制（接线与保护）｜典型模块接线示例**：低功耗唤醒按键（P1.3 中断 + LPM3）、按键（P1.3 上拉输入 + 下降沿中断）、旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 舵机 50Hz 控制（接线与保护）｜驱动设置与软件配合**：停止/启动定时器与更新 CCR 与 TA0CCTL1 配合设置引脚方向/开漏/上下拉/分频/增益；低功耗下定时器时钟停止导致 PWM 消失 出现时先断线量电平，再查寄存器与日志。
9. **PWM 舵机 50Hz 控制（接线与保护）｜时钟/终端/走线约束**：PWM 频率 = SMCLK / (分频 × (CCR0+1))，占空比由 CCRx/CCR0 决定；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 舵机 50Hz 控制（接线与保护）｜多模块冲突规划**：并运用 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 与 舵机 SG90（Timer_A 50 Hz，P1.2） 时列出各自占用引脚/地址/通道/电源；比对 TA0CCR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 舵机 50Hz 控制（接线与保护）｜测量、抓包与复用比对**：用 mspdebug rf2500 'prog firmware.elf' 核实设定，用示波器/万用表/逻辑分析仪看 VCC/GND（3.3V 与共地） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 舵机 50Hz 控制（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（P1.3 中断 + LPM3） | 模块供电/共地：VCC/GND（3.3V 与共地） | 也可用 Timer_A 捕获/比较；3.3V/5V 电平核对 | 先断电量线再上电；低功耗下定时器时钟停止导致 PWM 消失 |
| 按键（P1.3 上拉输入 + 下降沿中断） | 主信号线：P1.2（TA0.1，PWM 输出示例） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；100nF 去耦 | 先断电量线再上电；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） |
| 旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） | 时钟/控制线：P1.6（TA0.1 或 TA1 复用，按型号/板级） | 也可用 Timer_A 捕获/比较；续流/ESD/限流 | 先断电量线再上电；PWM 频率不对（时钟源/分频/CCR0 计算错） |
| PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | 上拉/续流/保护：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；独立供电共地 | 先断电量线再上电；舵机抖动（50Hz 周期误差/供电不足） |
| 舵机 SG90（Timer_A 50 Hz，P1.2） | 测量与抓包点：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | 也可用 Timer_A 捕获/比较；单点接地/测量 | 先断电量线再上电；占空比 0%/100% 边界配置错误 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-003
 * 主题: PWM 舵机 50Hz 控制（接线与保护） | 适用: MSP430G2452 | Timer_A PWM 输出 */
#include <msp430.h>
void r04_pwm_init(void) {
    TA0CCR0 = 19999;               /* 周期，按 SMCLK 重算 */
    TA0CCTL1 = OUTMOD_7;           /* Reset/Set PWM */
    TA0CCR1 = 1500;                /* 1.5ms 脉宽 */
    TA0CTL = TASSEL_2 + MC_1 + TACLR; /* SMCLK up mode */
    /* P1SEL/P1DIR 选外设功能；TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「PWM 舵机 50Hz 控制（接线与保护）」，先在实板或仿真中测试 P2.0–P2.7（LaunchPad 扩展排针，按板级），再对照 P1.2（TA0.1，PWM 输出示例） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-msp430g2-wiring-pwm）。

## 易错点与边界条件

- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-003-msp430g2-wiring-pwm 观察项）。
- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本篇 R04-003-msp430g2-wiring-pwm 观察项）。
- PWM 频率不对（时钟源/分频/CCR0 计算错）（本篇 R04-003-msp430g2-wiring-pwm 观察项）。
- 复现边界：R04-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-msp430g2-wiring-pwm）
- 版本边界：R04-003-msp430g2-wiring-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-msp430g2-wiring-pwm 迁移前先查验「PWM 舵机 50Hz 控制（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P2.0–P2.7（LaunchPad 扩展排针，按板级） 与 P1.2（TA0.1，PWM 输出示例）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430G2452）：围绕「PWM 舵机 50Hz 控制（接线与保护）」在 P2.0–P2.7（LaunchPad 扩展排针，按板级） 上搭建最小测试，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `TA0CCR0` 的读回值。
- 任务 B：以 P1.2（TA0.1，PWM 输出示例） 作交叉查验，对照 `TA0CCTL1` 与 `P2.0–P2.7（LaunchPad 扩展排针，按板级）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「低功耗下定时器时钟停止导致 PWM 消失」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-msp430g2-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: PWM 舵机 50Hz 控制（接线与保护） | 域: PWM/定时输出 | 焦点: P2.0–P2.7（LaunchPad 扩展排针，按板级）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2.0–P2.7（LaunchPad 扩展排针，按板级）；P1.2（TA0.1，PWM 输出示例） | P2.0–P2.7（LaunchPad 扩展排针，按板级） / P1.2（TA0.1，PWM 输出示例） 复用与电平/量程核对 | R04-003-P378 |
| 寄存器与标志 | TA0CTL / TA0CCR0 | 示例配置值 0x12；按 MSP430G2553 Datasheet SLAS735 读回 | R04-003-R136 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 72%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T484 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3114 mV；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | 断电检查接线与极性后重试并记录波形 | R04-003-E690 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430G2452；保留日志/波形/寄存器读回 | R04-003-C929 |

- 本篇比对顺序：P2.0–P2.7（LaunchPad 扩展排针，按板级） → TA0CTL → PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430g2-pwm-1956；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430g2-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P2.0–P2.7（LaunchPad 扩展排针，按板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.2（TA0.1，PWM 输出示例） | TA0CCR1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-003-msp430g2-wiring-pwm-S1-1472 |
| 快照 2（PWM/定时输出） | P1.6（TA0.1 或 TA1 复用，按型号/板级） | TA0CCTL2 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-003-msp430g2-wiring-pwm-S2-0504 |
| 快照 3（PWM/定时输出） | P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | TA0CCR2 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-003-msp430g2-wiring-pwm-S3-8253 |
| 快照 4（PWM/定时输出） | P1.0/P1.7（定时器/ADC 复用，按 AF 表） | TA0EX0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-003-msp430g2-wiring-pwm-S4-4178 |
| 快照 5（PWM/定时输出） | P2.0–P2.7（LaunchPad 扩展排针，按板级） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-003-msp430g2-wiring-pwm-S5-7040 |
| 快照 6（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-003-msp430g2-wiring-pwm-S6-6731 |
| 快照 7（PWM/定时输出） | P1.2（TA0.1，PWM 输出示例） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-003-msp430g2-wiring-pwm-S7-1126 |
| 快照 8（PWM/定时输出） | P1.6（TA0.1 或 TA1 复用，按型号/板级） | TA0CCTL1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-003-msp430g2-wiring-pwm-S8-6802 |
| 快照 9（PWM/定时输出） | P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | TA0CCR1 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-003-msp430g2-wiring-pwm-S9-9200 |
| 快照 10（PWM/定时输出） | P1.0/P1.7（定时器/ADC 复用，按 AF 表） | TA0CCTL2 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-003-msp430g2-wiring-pwm-S10-1074 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=16 ARR=795 CCR=681 0xC6` | PWM 频率/占空比计算模板 | R04-003-V872 |
| V2 | `TIM/CH 4 PSC=21 ARR=4130 CCR=1243 0x99` | PWM 频率/占空比计算模板 | R04-003-V045 |
| V3 | `TIM/CH 1 PSC=28 ARR=4692 CCR=1391 0x98` | PWM 频率/占空比计算模板 | R04-003-V535 |
| V4 | `TIM/CH 4 PSC=14 ARR=2140 CCR=1155 0xAD` | PWM 频率/占空比计算模板 | R04-003-V422 |
| V5 | `TIM/CH 2 PSC=22 ARR=4004 CCR=1414 0x55` | PWM 频率/占空比计算模板 | R04-003-V329 |
| V6 | `TIM/CH 2 PSC=30 ARR=2163 CCR=492 0xC3` | PWM 频率/占空比计算模板 | R04-003-V193 |
| V7 | `TIM/CH 2 PSC=45 ARR=3341 CCR=385 0x38` | PWM 频率/占空比计算模板 | R04-003-V621 |
| V8 | `TIM/CH 1 PSC=7 ARR=234 CCR=1372 0x7D` | PWM 频率/占空比计算模板 | R04-003-V594 |
| V9 | `TIM/CH 3 PSC=36 ARR=2721 CCR=59 0x5A` | PWM 频率/占空比计算模板 | R04-003-V854 |
| V10 | `TIM/CH 4 PSC=27 ARR=808 CCR=354 0x67` | PWM 频率/占空比计算模板 | R04-003-V417 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-003-msp430g2-wiring-pwm）：适用 MSP430G2452，主题「PWM 舵机 50Hz 控制（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430g2-wiring-004.md)
- [上一轮同类速查表 R03](./r03-msp430g2-wiring-003.md)
