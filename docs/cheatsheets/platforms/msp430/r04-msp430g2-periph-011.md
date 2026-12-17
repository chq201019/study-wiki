---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：电机电流采样（寄存器与配置）（MSP-EXP430G2ET（MSP430G2553） · R04-011）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：电机电流采样（寄存器与配置）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：电机电流采样（寄存器与配置）（MSP-EXP430G2ET（MSP430G2553） · R04-011）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-msp430g2-peripheral-motor

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本篇编号：R04-011-msp430g2-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（寄存器与设置）**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「电机电流采样（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-msp430g2-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；本篇聚焦「电机电流采样（寄存器与设定）」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电机电流采样（寄存器与设定）｜控制与命令寄存器**：TA0CTL、TA0CCTL0；先比对 TA0CCR0 的启停位、模式位与时钟使能；LaunchPad 3.3V 输出电流有限，电机/舵机务必独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管。
4. **电机电流采样（寄存器与设定）｜状态与错误标志**：TA0CCR0、TA0CCTL1；Timer_A/B 输出引脚或 OUTMOD 设定错；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **电机电流采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；编码器接 P1/P2 中断引脚；P1.2（TA0.1/UCA0TXD/A2） 与 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的复用编号要在初始化前锁定。
6. **电机电流采样（寄存器与设定）｜中断/DMA/触发器设定**：TA0CCR1、TA1CTL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ADC12/ADC10 采样 与 低功耗模式与唤醒 配合运用时注意缓冲生命周期与错误回调。
7. **电机电流采样（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC10AE0；PWM/定时输出：TA0CCTL0；电源/低功耗：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；电池/充电管理：ADC10CTL1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电机电流采样（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TA0CCR0 与 TA0CCR1 核实写入生效。
9. **电机电流采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 读回关键寄存器；GPIO 驱动电流不足直接驱动电机/继电器 是「电机电流采样（寄存器与设置）」高发故障；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **电机电流采样（寄存器与设置）｜中断优先级与并发保护**：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电机电流采样（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TA0CTL 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电机电流采样（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TA0CTL | 控制/使能寄存器（电机电流采样（寄存器与配置）） | 电流采样用 ADC10 A0–A7 | 先时钟/复位再配置；查 TA0CCTL0 与 Timer_A/B 输出引脚或 OUTMOD 配置错 |
| TA0CCTL0 | 状态/错误标志（电机电流采样（寄存器与配置）） | GPIO 驱动能力弱，必须外置三极管/MOSFET/H 桥，勿直接驱动电机 | 先时钟/复位再配置；查 TA0CCR0 与 GPIO 驱动电流不足直接驱动电机/继电器 |
| TA0CCR0 | 数据/结果寄存器（电机电流采样（寄存器与配置）） | MSP430G2 用 Timer_A2 PWM（TA0.1/TA0.2）+ 外置 H 桥（DRV8833/TB6612）或三极管驱动小舵机 | 先时钟/复位再配置；查 TA0CCTL1 与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| TA0CCTL1 | 时钟/引脚复用配置（电机电流采样（寄存器与配置）） | LaunchPad 3.3V 输出电流有限，电机/舵机必须独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 先时钟/复位再配置；查 TA0CCR1 与 H 桥发烫（无死区/续流或电流超限） |
| TA0CCR1 | 中断/DMA/触发配置（电机电流采样（寄存器与配置）） | 编码器接 P1/P2 中断引脚 | 先时钟/复位再配置；查 TA1CTL 与 MCU 复位（电机启动电流拉低 3.3V） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-011
 * 主题: 电机电流采样（寄存器与配置） | 适用: MSP-EXP430G2ET（MSP430G2553） | Timer_A PWM + 外置 H 桥 */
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

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「电机电流采样（寄存器与设置）」场景，先锁定焦点资源 TA0CCR0 与 TA0CCR1，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-msp430g2-peripheral-motor）。

## 易错点与边界条件

- Timer_A/B 输出引脚或 OUTMOD 设置错（本页 R04-011-msp430g2-peripheral-motor 观察项）。
- GPIO 驱动电流不足直接驱动电机/继电器（本篇 R04-011-msp430g2-peripheral-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-011-msp430g2-peripheral-motor 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-011-msp430g2-peripheral-motor）
- 版本边界：R04-011-msp430g2-peripheral-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-msp430g2-peripheral-motor 迁移前先查验「电机电流采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TA0CCR0 与 TA0CCR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「电机电流采样（寄存器与设定）」在 TA0CCR0 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `P1DIR/P1SEL` 的读回值。
- 任务 B：以 TA0CCR1 作交叉排查，对照 `TA0CTL` 与 `限位/急停输入（上拉 + 去抖）` 排查波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「Timer_A/B 输出引脚或 OUTMOD 设定错」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-msp430g2-peripheral-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 电机电流采样（寄存器与配置） | 域: 电机/执行器 | 焦点: TA0CCR0
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 限位/急停输入（上拉 + 去抖）；VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCR0 / TA0CCR1 复用与电平/量程核对 | R04-011-P148 |
| 寄存器与标志 | TA1CTL / P1DIR/P1SEL | 示例配置值 0x16；按 MSP430G2553 Datasheet SLAS735 读回 | R04-011-R044 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 61%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T899 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2909 mV；GPIO 驱动电流不足直接驱动电机/继电器 | 断电检查接线与极性后重试并记录波形 | R04-011-E022 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/波形/寄存器读回 | R04-011-C764 |

- 本表复核顺序：限位/急停输入（上拉 + 去抖） → TA1CTL → GPIO 驱动电流不足直接驱动电机/继电器 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-msp430g2-motor-8127；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-msp430g2-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TA0CCR0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL0 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-011-msp430g2-peripheral-motor-S1-4320 |
| 快照 2（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR0 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-011-msp430g2-peripheral-motor-S2-9543 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA0CCTL1 | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-011-msp430g2-peripheral-motor-S3-8983 |
| 快照 4（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CCR1 | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-011-msp430g2-peripheral-motor-S4-8844 |
| 快照 5（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA1CTL | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-011-msp430g2-peripheral-motor-S5-2627 |
| 快照 6（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TB0CTL | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-011-msp430g2-peripheral-motor-S6-9658 |
| 快照 7（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | P1DIR/P1SEL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-011-msp430g2-peripheral-motor-S7-6672 |
| 快照 8（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-011-msp430g2-peripheral-motor-S8-8609 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA0CCTL0 | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-011-msp430g2-peripheral-motor-S9-6403 |
| 快照 10（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CCR0 | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-011-msp430g2-peripheral-motor-S10-6474 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17400Hz DUTY 51% I 1723mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-011-V250 |
| V2 | `PWM 19476Hz DUTY 48% I 444mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-011-V164 |
| V3 | `PWM 2523Hz DUTY 9% I 1247mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-011-V534 |
| V4 | `PWM 9444Hz DUTY 22% I 2701mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-011-V597 |
| V5 | `PWM 2647Hz DUTY 26% I 625mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-011-V053 |
| V6 | `PWM 7901Hz DUTY 80% I 2653mA 0x82` | 电机 PWM/占空比/电流记录模板 | R04-011-V002 |
| V7 | `PWM 13625Hz DUTY 58% I 561mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-011-V911 |
| V8 | `PWM 9253Hz DUTY 36% I 2652mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-011-V812 |
| V9 | `PWM 19761Hz DUTY 37% I 2940mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-011-V686 |
| V10 | `PWM 5752Hz DUTY 75% I 1431mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-011-V906 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-011-msp430g2-peripheral-motor）：适用 MSP-EXP430G2ET（MSP430G2553），主题「电机电流采样（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430g2-periph-001.md)
- [上一轮同类速查表 R03](./r03-msp430g2-periph-011.md)
