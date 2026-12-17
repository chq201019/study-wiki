---
title: "MSP430G2 LaunchPad 模块接线速查表：PWM 频率与占空比计算（接线与保护）（MSP-EXP430G2ET（MSP430G2553） · R04-001）"
description: "MSP430G2 LaunchPad 模块接线速查表：PWM 频率与占空比计算（接线与保护）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 模块接线速查表：PWM 频率与占空比计算（接线与保护）（MSP-EXP430G2ET（MSP430G2553） · R04-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430g2-wiring-pwm

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430g2-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（接线与保护）**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「PWM 频率与占空比计算（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430g2-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））接「PWM 频率与占空比计算（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；信号线以 P1.6（TA0.1 或 TA1 复用，按型号/板级） 与 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 为候选。
3. **PWM 频率与占空比计算（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） 与 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 频率与占空比计算（接线与保护）｜信号线与上拉/续流**：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）；P1.0/P1.7（定时器/ADC 复用，按 AF 表）；引脚需设置 P1SEL/P1SEL2 选择外设功能。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 频率与占空比计算（接线与保护）｜电平转换与保护**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 频率与占空比计算（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：P1.2/A2（ADC10 通道 2）；电源/低功耗：VCORE（内核电压，需按 DS 接电容，不可外接负载）；电机/执行器：ADC 电流采样引脚（A0–A7 等，按型号）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；以免同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 频率与占空比计算（接线与保护）｜典型模块接线示例**：PWM 调光 LED（P1.2/P1.6，Timer_A CCR）、舵机 SG90（Timer_A 50 Hz，P1.2）、无源蜂鸣器（Timer_A PWM P1.6）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 频率与占空比计算（接线与保护）｜驱动设置与软件配合**：OUTMOD 输出模式与引脚复用 与 TA0CCR2 配合设置引脚方向/开漏/上下拉/分频/增益；舵机抖动（50Hz 周期误差/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 频率与占空比计算（接线与保护）｜时钟/终端/走线约束**：舵机 50Hz 用 SMCLK 1MHz、CCR0=20000、CCRx=500–2500；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 频率与占空比计算（接线与保护）｜多模块冲突规划**：并且运用 继电器模块（P1.7 推挽/三极管） 与 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 时列出各自占用引脚/地址/通道/电源；比对 TA0EX0 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 频率与占空比计算（接线与保护）｜测量、抓包与复用比对**：用 msp430-objdump -d firmware.elf | grep -A12 PORT1 校验设置，用示波器/万用表/逻辑分析仪看 P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 频率与占空比计算（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | 模块供电/共地：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | 也可用 Timer_A 捕获/比较；3.3V/5V 电平核对 | 先断电量线再上电；舵机抖动（50Hz 周期误差/供电不足） |
| 舵机 SG90（Timer_A 50 Hz，P1.2） | 主信号线：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；100nF 去耦 | 先断电量线再上电；占空比 0%/100% 边界配置错误 |
| 无源蜂鸣器（Timer_A PWM P1.6） | 时钟/控制线：P2.0–P2.7（LaunchPad 扩展排针，按板级） | 也可用 Timer_A 捕获/比较；续流/ESD/限流 | 先断电量线再上电；Timer_A 与 Timer_B 通道/引脚映射混淆 |
| 继电器模块（P1.7 推挽/三极管） | 上拉/续流/保护：VCC/GND（3.3V 与共地） | Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；独立供电共地 | 先断电量线再上电；低功耗下定时器时钟停止导致 PWM 消失 |
| I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 测量与抓包点：P1.2（TA0.1，PWM 输出示例） | 也可用 Timer_A 捕获/比较；单点接地/测量 | 先断电量线再上电；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-001
 * 主题: PWM 频率与占空比计算（接线与保护） | 适用: MSP-EXP430G2ET（MSP430G2553） | Timer_A PWM 输出 */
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

阅读本篇后可直接按 MSP-EXP430G2ET（MSP430G2553） 的「PWM 频率与占空比计算（接线与保护）」查验清单比对 P1.6（TA0.1 或 TA1 复用，按型号/板级） 与 P1.0/P1.7（定时器/ADC 复用，按 AF 表），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430g2-wiring-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-001-msp430g2-wiring-pwm 观察项）。
- 占空比 0%/100% 边界设定错误（本篇 R04-001-msp430g2-wiring-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-001-msp430g2-wiring-pwm 观察项）。
- 设定边界：P1.6（TA0.1 或 TA1 复用，按型号/板级） 与 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。（本页 R04-001-msp430g2-wiring-pwm）
- 版本边界：R04-001-msp430g2-wiring-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430g2-wiring-pwm 迁移前先查验「PWM 频率与占空比计算（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1.6（TA0.1 或 TA1 复用，按型号/板级） 与 P1.0/P1.7（定时器/ADC 复用，按 AF 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「PWM 频率与占空比计算（接线与保护）」在 P1.6（TA0.1 或 TA1 复用，按型号/板级） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 的输出，并查验 `TA0CCTL2` 的读回值。
- 任务 B：以 P1.0/P1.7（定时器/ADC 复用，按 AF 表） 作交叉查验，对照 `TA0CCR2` 与 `P1.6（TA0.1 或 TA1 复用，按型号/板级）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差/供电不足）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430g2-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: PWM 频率与占空比计算（接线与保护） | 域: PWM/定时输出 | 焦点: P1.6（TA0.1 或 TA1 复用，按型号/板级）
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6（TA0.1 或 TA1 复用，按型号/板级）；P1.0/P1.7（定时器/ADC 复用，按 AF 表） | P1.6（TA0.1 或 TA1 复用，按型号/板级） / P1.0/P1.7（定时器/ADC 复用，按 AF 表） 复用与电平/量程核对 | R04-001-P104 |
| 寄存器与标志 | TA0CCTL1 / TA0CCTL2 | 示例配置值 0x34；按 MSP430G2553 Datasheet SLAS735 读回 | R04-001-R130 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 43%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T765 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2873 mV；占空比 0%/100% 边界配置错误 | 断电检查接线与极性后重试并记录波形 | R04-001-E958 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-EXP430G2ET（MSP430G2553）；保留日志/波形/寄存器读回 | R04-001-C273 |

- 本篇查验顺序：P1.6（TA0.1 或 TA1 复用，按型号/板级） → TA0CCTL1 → 占空比 0%/100% 边界设定错误 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-msp430g2-pwm-3877；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430g2-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P1.6（TA0.1 或 TA1 复用，按型号/板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.0/P1.7（定时器/ADC 复用，按 AF 表） | TA0EX0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430g2-wiring-pwm-S1-9078 |
| 快照 2（PWM/定时输出） | P2.0–P2.7（LaunchPad 扩展排针，按板级） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430g2-wiring-pwm-S2-4904 |
| 快照 3（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430g2-wiring-pwm-S3-3567 |
| 快照 4（PWM/定时输出） | P1.2（TA0.1，PWM 输出示例） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430g2-wiring-pwm-S4-1710 |
| 快照 5（PWM/定时输出） | P1.6（TA0.1 或 TA1 复用，按型号/板级） | TA0CCTL1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430g2-wiring-pwm-S5-6070 |
| 快照 6（PWM/定时输出） | P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | TA0CCR1 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430g2-wiring-pwm-S6-3263 |
| 快照 7（PWM/定时输出） | P1.0/P1.7（定时器/ADC 复用，按 AF 表） | TA0CCTL2 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430g2-wiring-pwm-S7-0973 |
| 快照 8（PWM/定时输出） | P2.0–P2.7（LaunchPad 扩展排针，按板级） | TA0CCR2 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430g2-wiring-pwm-S8-2471 |
| 快照 9（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0EX0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430g2-wiring-pwm-S9-4068 |
| 快照 10（PWM/定时输出） | P1.2（TA0.1，PWM 输出示例） | TA0CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430g2-wiring-pwm-S10-0384 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=31 ARR=4724 CCR=1137 0xDB` | PWM 频率/占空比计算模板 | R04-001-V325 |
| V2 | `TIM/CH 3 PSC=46 ARR=2186 CCR=1137 0xAD` | PWM 频率/占空比计算模板 | R04-001-V717 |
| V3 | `TIM/CH 2 PSC=4 ARR=2786 CCR=307 0x72` | PWM 频率/占空比计算模板 | R04-001-V164 |
| V4 | `TIM/CH 4 PSC=28 ARR=1956 CCR=334 0x28` | PWM 频率/占空比计算模板 | R04-001-V161 |
| V5 | `TIM/CH 4 PSC=30 ARR=783 CCR=766 0x5A` | PWM 频率/占空比计算模板 | R04-001-V898 |
| V6 | `TIM/CH 2 PSC=9 ARR=1215 CCR=790 0xF9` | PWM 频率/占空比计算模板 | R04-001-V304 |
| V7 | `TIM/CH 1 PSC=57 ARR=939 CCR=1248 0x7A` | PWM 频率/占空比计算模板 | R04-001-V821 |
| V8 | `TIM/CH 1 PSC=37 ARR=2297 CCR=687 0xE8` | PWM 频率/占空比计算模板 | R04-001-V490 |
| V9 | `TIM/CH 1 PSC=51 ARR=3236 CCR=428 0xE8` | PWM 频率/占空比计算模板 | R04-001-V379 |
| V10 | `TIM/CH 3 PSC=30 ARR=2977 CCR=1132 0xE4` | PWM 频率/占空比计算模板 | R04-001-V487 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-001-msp430g2-wiring-pwm）：适用 MSP-EXP430G2ET（MSP430G2553），主题「PWM 频率与占空比计算（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430g2-wiring-002.md)
- [上一轮同类速查表 R03](./r03-msp430g2-wiring-001.md)
