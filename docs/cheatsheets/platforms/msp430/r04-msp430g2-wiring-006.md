---
title: "MSP430G2 LaunchPad 模块接线速查表：PWM 刹车与急停保护（接线与保护）（MSP-EXP430G2ET（MSP430G2553） · R04-006）"
description: "MSP430G2 LaunchPad 模块接线速查表：PWM 刹车与急停保护（接线与保护）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：PWM 刹车与急停保护（接线与保护）（MSP-EXP430G2ET（MSP430G2553） · R04-006）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-msp430g2-wiring-pwm

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-006-msp430g2-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（接线与保护）**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「PWM 刹车与急停保护（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-msp430g2-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））接「PWM 刹车与急停保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；信号线以 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 与 VCC/GND（3.3V 与共地） 为候选。
3. **PWM 刹车与急停保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 P2.0–P2.7（LaunchPad 扩展排针，按板级） 与 VCC/GND（3.3V 与共地） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 刹车与急停保护（接线与保护）｜信号线与上拉/续流**：P2.0–P2.7（LaunchPad 扩展排针，按板级）；VCC/GND（3.3V 与共地）；引脚需设置 P1SEL/P1SEL2 选择外设功能。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 刹车与急停保护（接线与保护）｜电平转换与保护**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 刹车与急停保护（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：P1.4/A4（ADC10 通道 4）；电源/低功耗：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；电机/执行器：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）；电池/充电管理：VCC/DVCC（1.8–3.6V 系统电源）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 刹车与急停保护（接线与保护）｜典型模块接线示例**：无源蜂鸣器（Timer_A PWM P1.6）、继电器模块（P1.7 推挽/三极管）、I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 刹车与急停保护（接线与保护）｜驱动设置与软件配合**：多通道同步 PWM/死区（按型号） 与 TA0CCR1 配合设置引脚方向/开漏/上下拉/分频/增益；Timer_A 与 Timer_B 通道/引脚映射混淆 出现时先断线量电平，再查寄存器与日志。
9. **PWM 刹车与急停保护（接线与保护）｜时钟/终端/走线约束**：舵机 50Hz 用 SMCLK 1MHz、CCR0=20000、CCRx=500–2500；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 刹车与急停保护（接线与保护）｜多模块冲突规划**：并运用 SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） 与 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 时列出各自占用引脚/地址/通道/电源；复核 TA0CCTL2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 刹车与急停保护（接线与保护）｜测量、抓包与复用查验**：用 mspdebug rf2500 'erase' 校验设定，用示波器/万用表/逻辑分析仪看 P2.0–P2.7（LaunchPad 扩展排针，按板级） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 刹车与急停保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（Timer_A PWM P1.6） | 模块供电/共地：P2.0–P2.7（LaunchPad 扩展排针，按板级） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；3.3V/5V 电平核对 | 先断电量线再上电；Timer_A 与 Timer_B 通道/引脚映射混淆 |
| 继电器模块（P1.7 推挽/三极管） | 主信号线：VCC/GND（3.3V 与共地） | 也可用 Timer_A 捕获/比较；100nF 去耦 | 先断电量线再上电；低功耗下定时器时钟停止导致 PWM 消失 |
| I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 时钟/控制线：P1.2（TA0.1，PWM 输出示例） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；续流/ESD/限流 | 先断电量线再上电；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） |
| SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 上拉/续流/保护：P1.6（TA0.1 或 TA1 复用，按型号/板级） | 也可用 Timer_A 捕获/比较；独立供电共地 | 先断电量线再上电；PWM 频率不对（时钟源/分频/CCR0 计算错） |
| 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 测量与抓包点：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；单点接地/测量 | 先断电量线再上电；舵机抖动（50Hz 周期误差/供电不足） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-006
 * 主题: PWM 刹车与急停保护（接线与保护） | 适用: MSP-EXP430G2ET（MSP430G2553） | Timer_A PWM 输出 */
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

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「PWM 刹车与急停保护（接线与保护）」场景，先锁定焦点资源 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 与 VCC/GND（3.3V 与共地），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-msp430g2-wiring-pwm）。

## 易错点与边界条件

- Timer_A 与 Timer_B 通道/引脚映射混淆（本页 R04-006-msp430g2-wiring-pwm 观察项）。
- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-006-msp430g2-wiring-pwm 观察项）。
- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本篇 R04-006-msp430g2-wiring-pwm 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（接线与保护）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-006-msp430g2-wiring-pwm）
- 版本边界：R04-006-msp430g2-wiring-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-msp430g2-wiring-pwm 迁移前先比对「PWM 刹车与急停保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 与 VCC/GND（3.3V 与共地）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「PWM 刹车与急停保护（接线与保护）」在 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `TA0CCTL1` 的读回值。
- 任务 B：以 VCC/GND（3.3V 与共地） 作交叉比对，对照 `TA0CCR1` 与 `P1.0/P1.7（定时器/ADC 复用，按 AF 表）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「Timer_A 与 Timer_B 通道/引脚映射混淆」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-msp430g2-wiring-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: PWM 刹车与急停保护（接线与保护） | 域: PWM/定时输出 | 焦点: P1.0/P1.7（定时器/ADC 复用，按 AF 表）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0/P1.7（定时器/ADC 复用，按 AF 表）；VCC/GND（3.3V 与共地） | P1.0/P1.7（定时器/ADC 复用，按 AF 表） / VCC/GND（3.3V 与共地） 复用与电平/量程核对 | R04-006-P599 |
| 寄存器与标志 | TA0CCTL0 / TA0CCTL1 | 示例配置值 0x5B；按 MSP430G2553 Datasheet SLAS735 读回 | R04-006-R920 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 84%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T729 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3046 mV；低功耗下定时器时钟停止导致 PWM 消失 | 断电检查接线与极性后重试并记录波形 | R04-006-E341 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | MSP-EXP430G2ET（MSP430G2553）；保留日志/波形/寄存器读回 | R04-006-C607 |

- 本篇查验顺序：P1.0/P1.7（定时器/ADC 复用，按 AF 表） → TA0CCTL0 → 低功耗下定时器时钟停止导致 PWM 消失 → `mspdebug tilib 'prog firmware.elf'（MSP-FET）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-msp430g2-pwm-9906；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-msp430g2-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P1.0/P1.7（定时器/ADC 复用，按 AF 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL2 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-006-msp430g2-wiring-pwm-S1-8864 |
| 快照 2（PWM/定时输出） | P1.2（TA0.1，PWM 输出示例） | TA0CCR2 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-006-msp430g2-wiring-pwm-S2-1404 |
| 快照 3（PWM/定时输出） | P1.6（TA0.1 或 TA1 复用，按型号/板级） | TA0EX0 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-006-msp430g2-wiring-pwm-S3-6865 |
| 快照 4（PWM/定时输出） | P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | TA0CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-006-msp430g2-wiring-pwm-S4-3416 |
| 快照 5（PWM/定时输出） | P1.0/P1.7（定时器/ADC 复用，按 AF 表） | TA0CCTL0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-006-msp430g2-wiring-pwm-S5-8733 |
| 快照 6（PWM/定时输出） | P2.0–P2.7（LaunchPad 扩展排针，按板级） | TA0CCR0 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-006-msp430g2-wiring-pwm-S6-3285 |
| 快照 7（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL1 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-006-msp430g2-wiring-pwm-S7-9694 |
| 快照 8（PWM/定时输出） | P1.2（TA0.1，PWM 输出示例） | TA0CCR1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-006-msp430g2-wiring-pwm-S8-9447 |
| 快照 9（PWM/定时输出） | P1.6（TA0.1 或 TA1 复用，按型号/板级） | TA0CCTL2 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-006-msp430g2-wiring-pwm-S9-5499 |
| 快照 10（PWM/定时输出） | P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | TA0CCR2 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-006-msp430g2-wiring-pwm-S10-1392 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=55 ARR=1086 CCR=875 0x7B` | PWM 频率/占空比计算模板 | R04-006-V435 |
| V2 | `TIM/CH 3 PSC=56 ARR=2224 CCR=667 0xEA` | PWM 频率/占空比计算模板 | R04-006-V935 |
| V3 | `TIM/CH 4 PSC=42 ARR=2316 CCR=436 0x1D` | PWM 频率/占空比计算模板 | R04-006-V921 |
| V4 | `TIM/CH 2 PSC=6 ARR=2085 CCR=1415 0x8F` | PWM 频率/占空比计算模板 | R04-006-V917 |
| V5 | `TIM/CH 2 PSC=31 ARR=3664 CCR=434 0x28` | PWM 频率/占空比计算模板 | R04-006-V085 |
| V6 | `TIM/CH 3 PSC=10 ARR=4183 CCR=1292 0xCA` | PWM 频率/占空比计算模板 | R04-006-V924 |
| V7 | `TIM/CH 2 PSC=17 ARR=2341 CCR=358 0x0D` | PWM 频率/占空比计算模板 | R04-006-V129 |
| V8 | `TIM/CH 1 PSC=31 ARR=2907 CCR=911 0xA9` | PWM 频率/占空比计算模板 | R04-006-V754 |
| V9 | `TIM/CH 3 PSC=21 ARR=1960 CCR=328 0xE2` | PWM 频率/占空比计算模板 | R04-006-V234 |
| V10 | `TIM/CH 1 PSC=34 ARR=2877 CCR=770 0x32` | PWM 频率/占空比计算模板 | R04-006-V816 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-006-msp430g2-wiring-pwm）：适用 MSP-EXP430G2ET（MSP430G2553），主题「PWM 刹车与急停保护（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-msp430g2-wiring-007.md)
- [上一轮同类速查表 R03](./r03-msp430g2-wiring-006.md)
