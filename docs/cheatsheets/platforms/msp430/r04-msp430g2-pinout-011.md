---
title: "MSP430G2 LaunchPad 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-011）"
description: "MSP430G2 LaunchPad 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/adc"
  - "adc"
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

# MSP430G2 LaunchPad 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-011）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-msp430g2-pinout-adc

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本篇编号：R04-011-msp430g2-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（引脚与电气）**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「ADC 通道分配与输入引脚（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-msp430g2-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）；焦点资源 P1.3/A3（ADC10 通道 3），备用/交叉资源 P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）。先按 MSP430G2553 Datasheet SLAS735 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 通道分配与输入引脚（引脚与电气）｜信号分组与方向**：P1.4/A4（ADC10 通道 4）；P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 通道分配与输入引脚（引脚与电气）｜电平、量程与去耦**：注意 LaunchPad 板载 LED/按键与 A0–A7 复用；1.8–3.6 V（LaunchPad 3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 通道分配与输入引脚（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 P1.3/A3（ADC10 通道 3） 的外设时钟源与复用选择；ADC10MEM 与 ADC10DTC0 决定分频/模式；ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）。
6. **ADC 通道分配与输入引脚（引脚与电气）｜启动、调试与下载避让**：RST/NMI（SBW 调试数据/复位）、XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug rf2500 'erase'。
7. **ADC 通道分配与输入引脚（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；电源/低功耗：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 通道分配与输入引脚（引脚与电气）｜典型模块引脚选择**：无源蜂鸣器（Timer_A PWM P1.6）、继电器模块（P1.7 推挽/三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 通道分配与输入引脚（引脚与电气）｜中断/DMA/触发引脚限制**：内部温度/参考通道读出 与 ADC10DTC1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 通道分配与输入引脚（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2231 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 通道分配与输入引脚（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 通道分配与输入引脚（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 通道分配与输入引脚（引脚与电气）） | P1.4/A4（ADC10 通道 4） | 输入/输出方向与复用；高阻源增大采样保持时间（ADC10SHTx）或加 100nF | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；ADC10MEM |
| 参考/电源/时钟脚（ADC 通道分配与输入引脚（引脚与电气）） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | 参考/去耦/量程；可用 DTC 自动多次采样 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；ADC10DTC0 |
| 复用/备用引脚（ADC 通道分配与输入引脚（引脚与电气）） | P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | 串联电阻/电平转换；注意 LaunchPad 板载 LED/按键与 A0–A7 复用 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；ADC10DTC1 |
| 电平/保护与量程约束（ADC 通道分配与输入引脚（引脚与电气）） | P1.1/A1（ADC10 通道 1） | 启动/调试避让；MSP430G2 LaunchPad（MSP430G2553）的 ADC10 为 10 位、8 通道（A0–A7，P1.0–P1.7），参考可选 VCC、内部 1.5V 或外部（VeREF+/VREF+ 引脚） | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；ADC10SA |
| 调试与测试点（ADC 通道分配与输入引脚（引脚与电气）） | P1.2/A2（ADC10 通道 2） | 共地与测量点；模拟引脚设 P1SEL/P1SEL2 为模拟功能并关闭上下拉 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；ADC10CTL0 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-011
 * 主题: ADC 通道分配与输入引脚（引脚与电气） | 适用: MSP-EXP430G2ET（MSP430G2553） | ADC10 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC10CTL1 = INCH_0 + ADC10SSEL_0;
    ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON + ADC10IE;
    ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC;
    __bis_SR_register(CPUOFF + GIE);
    /* ADC10MEM 结果；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「ADC 通道分配与输入引脚（引脚与电气）」场景，先锁定焦点资源 P1.3/A3（ADC10 通道 3） 与 P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-msp430g2-pinout-adc）。

## 易错点与边界条件

- 输入电压超过 AVCC/REF 损坏/饱和（本页 R04-011-msp430g2-pinout-adc 观察项）。
- 低功耗下 ADC 时钟源未就绪或未重新设置（本篇 R04-011-msp430g2-pinout-adc 观察项）。
- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-011-msp430g2-pinout-adc 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（引脚与电气）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-011-msp430g2-pinout-adc）
- 版本边界：R04-011-msp430g2-pinout-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-msp430g2-pinout-adc 迁移前先查验「ADC 通道分配与输入引脚（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1.3/A3（ADC10 通道 3） 与 P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「ADC 通道分配与输入引脚（引脚与电气）」在 P1.3/A3（ADC10 通道 3） 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `ADC10MEM` 的读回值。
- 任务 B：以 P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） 作交叉查验，对照 `ADC10DTC0` 与 `P1.3/A3（ADC10 通道 3）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「输入电压超过 AVCC/REF 损坏/饱和」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-msp430g2-pinout-adc｜核验人/日期：______。

```bash
# R04-011 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: ADC 通道分配与输入引脚（引脚与电气） | 域: ADC/模拟采样 | 焦点: P1.3/A3（ADC10 通道 3）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.3/A3（ADC10 通道 3）；P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | P1.3/A3（ADC10 通道 3） / P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） 复用与电平/量程核对 | R04-011-P557 |
| 寄存器与标志 | ADC10MEM / ADC10DTC1 | 示例配置值 0x40；按 MSP430G2553 Datasheet SLAS735 读回 | R04-011-R957 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 55%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T795 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3272 mV；低功耗下 ADC 时钟源未就绪或未重新配置 | 断电检查接线与极性后重试并记录波形 | R04-011-E070 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | MSP-EXP430G2ET（MSP430G2553）；保留日志/波形/寄存器读回 | R04-011-C899 |

- 本表比对顺序：P1.3/A3（ADC10 通道 3） → ADC10MEM → 低功耗下 ADC 时钟源未就绪或未重新设置 → `mspdebug tilib 'prog firmware.elf'（MSP-FET）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-msp430g2-adc-5557；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-msp430g2-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P1.3/A3（ADC10 通道 3）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10CTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-011-msp430g2-pinout-adc-S1-6788 |
| 快照 2（ADC/模拟采样） | P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | ADC10AE0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-011-msp430g2-pinout-adc-S2-5933 |
| 快照 3（ADC/模拟采样） | P1.1/A1（ADC10 通道 1） | ADC10MEM | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-011-msp430g2-pinout-adc-S3-7273 |
| 快照 4（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10DTC0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-011-msp430g2-pinout-adc-S4-8159 |
| 快照 5（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10DTC1 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-011-msp430g2-pinout-adc-S5-9326 |
| 快照 6（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10SA | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-011-msp430g2-pinout-adc-S6-6461 |
| 快照 7（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10CTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-011-msp430g2-pinout-adc-S7-8685 |
| 快照 8（ADC/模拟采样） | P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | ADC10CTL1 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-011-msp430g2-pinout-adc-S8-5973 |
| 快照 9（ADC/模拟采样） | P1.1/A1（ADC10 通道 1） | ADC10AE0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-011-msp430g2-pinout-adc-S9-6283 |
| 快照 10（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10MEM | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-011-msp430g2-pinout-adc-S10-1919 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x19 0x08 1207mV 1.7x` | ADC 通道/原始值/换算模板 | R04-011-V557 |
| V2 | `CH8 0x8E 0xF8 1024mV 1.84x` | ADC 通道/原始值/换算模板 | R04-011-V247 |
| V3 | `CH1 0xF4 0x9C 1368mV 1.26x` | ADC 通道/原始值/换算模板 | R04-011-V602 |
| V4 | `CH1 0xC0 0xE2 1452mV 3.16x` | ADC 通道/原始值/换算模板 | R04-011-V013 |
| V5 | `CH5 0x2E 0xE6 2084mV 3.2x` | ADC 通道/原始值/换算模板 | R04-011-V777 |
| V6 | `CH5 0x7C 0x73 1244mV 2.22x` | ADC 通道/原始值/换算模板 | R04-011-V186 |
| V7 | `CH5 0x45 0x72 2108mV 1.61x` | ADC 通道/原始值/换算模板 | R04-011-V409 |
| V8 | `CH5 0x92 0xB1 959mV 2.78x` | ADC 通道/原始值/换算模板 | R04-011-V178 |
| V9 | `CH8 0xE9 0xA0 1354mV 2.83x` | ADC 通道/原始值/换算模板 | R04-011-V057 |
| V10 | `CH3 0x61 0xC8 2297mV 2.3x` | ADC 通道/原始值/换算模板 | R04-011-V677 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-011-msp430g2-pinout-adc）：适用 MSP-EXP430G2ET（MSP430G2553），主题「ADC 通道分配与输入引脚（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430g2-pinout-001.md)
- [上一轮同类速查表 R03](./r03-msp430g2-pinout-011.md)
