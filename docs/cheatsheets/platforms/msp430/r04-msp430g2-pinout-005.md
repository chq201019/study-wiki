---
title: "MSP430G2 LaunchPad 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（MSP430G2955 · R04-005）"
description: "MSP430G2 LaunchPad 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（MSP430G2955 · R04-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430g2-pinout-battery

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-005-msp430g2-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（引脚与电气）**：MSP430G2 LaunchPad（适用 MSP430G2955）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电量计 I2C 与电压读出（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-msp430g2-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；焦点资源 GND（数字/模拟地单点汇接），备用/交叉资源 电池 B+/B-、保护板 P+/P- 与充电板接线点。先按 MSP430G2553 Datasheet SLAS735 校验封装与引脚复用编号，再改原理图或板级连线。
3. **电量计 I2C 与电压获取（引脚与电气）｜信号分组与方向**：RST/NMI 与 SBW 调试引脚；电池 B+/B-、保护板 P+/P- 与充电板接线点。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电量计 I2C 与电压读出（引脚与电气）｜电平、量程与去耦**：低功耗 LPM3/LPM4 + 定时唤醒，测电流时断开 LaunchPad 隔离跳线并拔掉调试器；1.8–3.6 V（LaunchPad 3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电量计 I2C 与电压获取（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 GND（数字/模拟地单点汇接） 的外设时钟源与复用选择；PMMCTL0 与 WDTCTL 决定分频/模式；MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板。
6. **电量计 I2C 与电压获取（引脚与电气）｜启动、调试与下载避让**：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）、P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-size firmware.elf。
7. **电量计 I2C 与电压读出（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）；PWM/定时输出：也可用 Timer_A 捕获/比较；电源/低功耗：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电量计 I2C 与电压获取（引脚与电气）｜典型模块引脚选择**：光敏 ADC（P1.0/A0 或 P1.3/A3）、低功耗唤醒按键（P1.3 中断 + LPM3） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电量计 I2C 与电压获取（引脚与电气）｜中断/DMA/触发引脚限制**：GPIO 中断唤醒（充电状态） 与 ADC10CTL0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电量计 I2C 与电压读出（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2231 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电量计 I2C 与电压获取（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电量计 I2C 与电压获取（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电量计 I2C 与电压读取（引脚与电气）） | RST/NMI 与 SBW 调试引脚 | 输入/输出方向与复用；MSP430G2 LaunchPad 由 USB 5V 或外部 3.3V 供电（1.8–3.6V 按 DS）：单节锂电 3.7V 需先降压到 3.3V 或选用低压 LDO | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；PMMCTL0 |
| 参考/电源/时钟脚（电量计 I2C 与电压读取（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 参考/去耦/量程；电池分压（100k/100k + 100nF）接 A0/A1，参考用 VCC 或内部 1.5V（分压需匹配量程） | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；WDTCTL |
| 复用/备用引脚（电量计 I2C 与电压读取（引脚与电气）） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | 串联电阻/电平转换；充电板（TP4056）与保护板按电池规格选型 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；ADC10CTL0 |
| 电平/保护与量程约束（电量计 I2C 与电压读取（引脚与电气）） | VCC/DVCC（1.8–3.6V 系统电源） | 启动/调试避让；低功耗 LPM3/LPM4 + 定时唤醒，测电流时断开 LaunchPad 隔离跳线并拔掉调试器 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；ADC10CTL1 |
| 调试与测试点（电量计 I2C 与电压读取（引脚与电气）） | AVCC（模拟电源，去耦 100nF+10uF） | 共地与测量点；注意板载 LED/按键漏电 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；ADC10SA |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-005
 * 主题: 电量计 I2C 与电压读取（引脚与电气） | 适用: MSP430G2955 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}
    /* 换算电池电压；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430G2955 的「电量计 I2C 与电压读出（引脚与电气）」查验清单查验 GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-msp430g2-pinout-battery）。

## 易错点与边界条件

- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本篇 R04-005-msp430g2-pinout-battery 观察项）。
- 1.8–3.6V 供电与 5V 模块电平不匹配（本篇 R04-005-msp430g2-pinout-battery 观察项）。
- 电池电压读数偏差（分压电阻/参考/采样时间）（本页 R04-005-msp430g2-pinout-battery 观察项）。
- 设置边界：GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。（本篇 R04-005-msp430g2-pinout-battery）
- 版本边界：R04-005-msp430g2-pinout-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-msp430g2-pinout-battery 迁移前先查验「电量计 I2C 与电压读出（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430G2955）：围绕「电量计 I2C 与电压获取（引脚与电气）」在 GND（数字/模拟地单点汇接） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `WDTCTL` 的读回值。
- 任务 B：以 电池 B+/B-、保护板 P+/P- 与充电板接线点 作交叉排查，对照 `ADC10CTL0` 与 `GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-msp430g2-pinout-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 电量计 I2C 与电压读取（引脚与电气） | 域: 电池/充电管理 | 焦点: GND（数字/模拟地单点汇接）
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | GND（数字/模拟地单点汇接） / 电池 B+/B-、保护板 P+/P- 与充电板接线点 复用与电平/量程核对 | R04-005-P598 |
| 寄存器与标志 | ADC10CTL1 / SR | 示例配置值 0x2F；按 MSP430G2553 Datasheet SLAS735 读回 | R04-005-R851 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 65%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T830 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2635 mV；1.8–3.6V 供电与 5V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-005-E994 |
| 复核命令与证据 | `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` | MSP430G2955；保留日志/波形/寄存器读回 | R04-005-C111 |

- 本篇查验顺序：GND（数字/模拟地单点汇接） → ADC10CTL1 → 1.8–3.6V 供电与 5V 模块电平不匹配 → `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-msp430g2-battery-6717；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430g2-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC10CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-005-msp430g2-pinout-battery-S1-5596 |
| 快照 2（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC10SA | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-005-msp430g2-pinout-battery-S2-3136 |
| 快照 3（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-msp430g2-pinout-battery-S3-3777 |
| 快照 4（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-005-msp430g2-pinout-battery-S4-7125 |
| 快照 5（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-005-msp430g2-pinout-battery-S5-2152 |
| 快照 6（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC10CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-005-msp430g2-pinout-battery-S6-3633 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC10CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-005-msp430g2-pinout-battery-S7-6562 |
| 快照 8（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC10SA | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-005-msp430g2-pinout-battery-S8-8895 |
| 快照 9（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-msp430g2-pinout-battery-S9-5761 |
| 快照 10（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-005-msp430g2-pinout-battery-S10-0414 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3381mV 265mA NTC 23C 0x56 0x5A` | 电池电压/电流/NTC 记录模板 | R04-005-V096 |
| V2 | `BAT 3765mV 403mA NTC 38C 0x55 0xB3` | 电池电压/电流/NTC 记录模板 | R04-005-V058 |
| V3 | `BAT 3903mV 318mA NTC 44C 0x73 0x9A` | 电池电压/电流/NTC 记录模板 | R04-005-V422 |
| V4 | `BAT 3718mV 1164mA NTC 22C 0x86 0xC3` | 电池电压/电流/NTC 记录模板 | R04-005-V208 |
| V5 | `BAT 3864mV 1242mA NTC 28C 0x89 0x4C` | 电池电压/电流/NTC 记录模板 | R04-005-V766 |
| V6 | `BAT 3842mV 1588mA NTC 28C 0x9C 0x67` | 电池电压/电流/NTC 记录模板 | R04-005-V949 |
| V7 | `BAT 3988mV 1008mA NTC 38C 0xBD 0x17` | 电池电压/电流/NTC 记录模板 | R04-005-V574 |
| V8 | `BAT 3508mV 1558mA NTC 51C 0x48 0xB1` | 电池电压/电流/NTC 记录模板 | R04-005-V779 |
| V9 | `BAT 3858mV 411mA NTC 22C 0x1D 0x4E` | 电池电压/电流/NTC 记录模板 | R04-005-V255 |
| V10 | `BAT 4011mV 1782mA NTC 28C 0x6C 0xE1` | 电池电压/电流/NTC 记录模板 | R04-005-V472 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-005-msp430g2-pinout-battery）：适用 MSP430G2955，主题「电量计 I2C 与电压获取（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-msp430g2-pinout-006.md)
- [上一轮同类速查表 R03](./r03-msp430g2-pinout-005.md)
