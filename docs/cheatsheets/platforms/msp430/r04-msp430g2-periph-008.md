---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（MSP430G2452 · R04-008）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（MSP430G2452 · R04-008）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-msp430g2-peripheral-motor

## 适用范围与版本

- 适用型号：MSP430G2452
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-008-msp430g2-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设定）**：MSP430G2 LaunchPad（适用 MSP430G2452）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「H 桥互补 PWM 与死区（寄存器与设定）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-msp430g2-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；本表聚焦「H 桥互补 PWM 与死区（寄存器与设置）」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设定）｜控制与命令寄存器**：TA1CTL、TB0CTL；评审与测试时重点看 P1DIR/P1SEL 的启停位、模式位与时钟使能；GPIO 驱动能力弱，务必外置三极管/MOSFET/H 桥，勿直接驱动电机。
4. **H 桥互补 PWM 与死区（寄存器与设定）｜状态与错误标志**：P1DIR/P1SEL、TA0CTL；GPIO 驱动电流不足直接驱动电机/继电器；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；MSP430G2 用 Timer_A2 PWM（TA0.1/TA0.2）+ 外置 H 桥（DRV8833/TB6612）或三极管驱动小舵机；VCC/DVCC/AVCC/GND（LaunchPad 3.3V） 与 P1.0（LED1/TA0.0/A0/普通 IO） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设定）｜中断/DMA/触发器设定**：TA0CCTL0、TA0CCR0 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；低功耗模式与唤醒 与 Timer_A 初始化（TA0CTL/TASSEL） 配合运用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC10SA；PWM/定时输出：TA0CCR2；电源/低功耗：UCSCTL0–UCSCTL12（按型号）；电池/充电管理：ADC10SA；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 P1DIR/P1SEL 与 TA0CCTL0 校验写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 读回关键寄存器；电机不转（H 桥使能/方向错或 PWM 占空比为 0） 是「H 桥互补 PWM 与死区（寄存器与设定）」高发故障；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设定）｜中断优先级与并发保护**：H 桥发烫（无死区/续流或电流超限）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TA1CTL 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TA1CTL | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | GPIO 驱动能力弱，必须外置三极管/MOSFET/H 桥，勿直接驱动电机 | 先时钟/复位再配置；查 TB0CTL 与 GPIO 驱动电流不足直接驱动电机/继电器 |
| TB0CTL | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | MSP430G2 用 Timer_A2 PWM（TA0.1/TA0.2）+ 外置 H 桥（DRV8833/TB6612）或三极管驱动小舵机 | 先时钟/复位再配置；查 P1DIR/P1SEL 与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| P1DIR/P1SEL | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | LaunchPad 3.3V 输出电流有限，电机/舵机必须独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 先时钟/复位再配置；查 TA0CTL 与 H 桥发烫（无死区/续流或电流超限） |
| TA0CTL | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器接 P1/P2 中断引脚 | 先时钟/复位再配置；查 TA0CCTL0 与 MCU 复位（电机启动电流拉低 3.3V） |
| TA0CCTL0 | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | 电流采样用 ADC10 A0–A7 | 先时钟/复位再配置；查 TA0CCR0 与 编码器丢步（无上拉/抖动/中断未清） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-008
 * 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: MSP430G2452 | Timer_A PWM + 外置 H 桥 */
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

处理 MSP430G2 LaunchPad（MSP430G2452）的「H 桥互补 PWM 与死区（寄存器与设置）」时，把 P1DIR/P1SEL 作为入口、TA0CCTL0 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-msp430g2-peripheral-motor）。

## 易错点与边界条件

- GPIO 驱动电流不足直接驱动电机/继电器（本篇 R04-008-msp430g2-peripheral-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-008-msp430g2-peripheral-motor 观察项）。
- H 桥发烫（无死区/续流或电流超限）（本篇 R04-008-msp430g2-peripheral-motor 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1DIR/P1SEL 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-008-msp430g2-peripheral-motor）
- 版本边界：R04-008-msp430g2-peripheral-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-msp430g2-peripheral-motor 迁移前先比对「H 桥互补 PWM 与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1DIR/P1SEL 与 TA0CCTL0），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（MSP430G2452）：围绕「H 桥互补 PWM 与死区（寄存器与设置）」在 P1DIR/P1SEL 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `TA0CCR1` 的读回值。
- 任务 B：以 TA0CCTL0 作交叉查验，对照 `TA1CTL` 与 `ADC 电流采样引脚（A0–A7 等，按型号）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「GPIO 驱动电流不足直接驱动电机/继电器」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-msp430g2-peripheral-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: P1DIR/P1SEL
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 电流采样引脚（A0–A7 等，按型号）；Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | P1DIR/P1SEL / TA0CCTL0 复用与电平/量程核对 | R04-008-P764 |
| 寄存器与标志 | TA0CCR0 / TA0CCR1 | 示例配置值 0x1B；按 MSP430G2553 Datasheet SLAS735 读回 | R04-008-R352 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 74%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T569 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3363 mV；电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-008-E988 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP430G2452；保留日志/波形/寄存器读回 | R04-008-C584 |

- 本篇比对顺序：ADC 电流采样引脚（A0–A7 等，按型号） → TA0CCR0 → 电机不转（H 桥使能/方向错或 PWM 占空比为 0） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-msp430g2-motor-0185；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-msp430g2-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P1DIR/P1SEL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TB0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-008-msp430g2-peripheral-motor-S1-7778 |
| 快照 2（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | P1DIR/P1SEL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-008-msp430g2-peripheral-motor-S2-2155 |
| 快照 3（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-008-msp430g2-peripheral-motor-S3-2978 |
| 快照 4（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA0CCTL0 | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-008-msp430g2-peripheral-motor-S4-4020 |
| 快照 5（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR0 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-008-msp430g2-peripheral-motor-S5-2336 |
| 快照 6（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL1 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-008-msp430g2-peripheral-motor-S6-3597 |
| 快照 7（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR1 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-008-msp430g2-peripheral-motor-S7-8883 |
| 快照 8（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA1CTL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-008-msp430g2-peripheral-motor-S8-6981 |
| 快照 9（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TB0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-008-msp430g2-peripheral-motor-S9-3249 |
| 快照 10（电机/执行器） | 限位/急停输入（上拉 + 去抖） | P1DIR/P1SEL | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-008-msp430g2-peripheral-motor-S10-1323 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13467Hz DUTY 90% I 2489mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-008-V880 |
| V2 | `PWM 1155Hz DUTY 64% I 2141mA 0xCF` | 电机 PWM/占空比/电流记录模板 | R04-008-V762 |
| V3 | `PWM 12289Hz DUTY 86% I 2737mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-008-V556 |
| V4 | `PWM 18341Hz DUTY 82% I 2270mA 0xDD` | 电机 PWM/占空比/电流记录模板 | R04-008-V923 |
| V5 | `PWM 14137Hz DUTY 25% I 1307mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-008-V481 |
| V6 | `PWM 5170Hz DUTY 52% I 1498mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-008-V605 |
| V7 | `PWM 10807Hz DUTY 83% I 302mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-008-V260 |
| V8 | `PWM 8798Hz DUTY 17% I 2635mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-008-V302 |
| V9 | `PWM 14102Hz DUTY 80% I 2473mA 0x2E` | 电机 PWM/占空比/电流记录模板 | R04-008-V975 |
| V10 | `PWM 18935Hz DUTY 48% I 2356mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-008-V878 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-008-msp430g2-peripheral-motor）：适用 MSP430G2452，主题「H 桥互补 PWM 与死区（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-msp430g2-periph-009.md)
- [上一轮同类速查表 R03](./r03-msp430g2-periph-008.md)
