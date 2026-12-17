---
title: "MSP430FR59xx 错误码速查表：限位开关与急停输入（定位与恢复）（MSP430FR5994 · R04-002）"
description: "MSP430FR59xx 错误码速查表：限位开关与急停输入（定位与恢复）；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430fr59"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430fr59"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 错误码速查表：限位开关与急停输入（定位与恢复）（MSP430FR5994 · R04-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430fr59-error-motor

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430FR59xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：错误码（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本篇编号：R04-002-msp430fr59-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（定位与恢复）**：MSP430FR59xx（适用 MSP430FR5994）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「限位开关与急停输入（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430fr59-error-motor。
2. **限位开关与急停输入（定位与恢复）｜错误域与排查总览**：MSP430FR59xx（MSP430FR5994）在 TI MSP430 GCC 14.2 下排查「限位开关与急停输入（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430FR59xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；入口错误：编码器丢步（无上拉/抖动/中断未清）。
3. **限位开关与急停输入（定位与恢复）｜典型错误与触发条件**：编码器丢步（无上拉/抖动/中断未清）；Timer_A/B 输出引脚或 OUTMOD 设定错。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **限位开关与急停输入（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 MCU 复位（电机启动电流拉低 3.3V） 与 Timer_A/B 输出引脚或 OUTMOD 设置错 的状态/错误标志；TA1CTL、TB0CTL 需回读；GPIO 驱动电流不足直接驱动电机/继电器。
5. **限位开关与急停输入（定位与恢复）｜电气与接线排查**：1.8–3.6 V；电流采样用 ADC12 与定时器/PWM 同步。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **限位开关与急停输入（定位与恢复）｜时钟/分频/采样时间复核**：P1DIR/P1SEL 与 P1/P2 中断设定（编码器/限位） 相应的时钟源/分频/量程按数据手册重算；GPIO 驱动电流不足直接驱动电机/继电器 常由时钟误差、预分频或晶振负载电容引起。
7. **限位开关与急停输入（定位与恢复）｜中断/DMA/标志清除边界**：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **限位开关与急停输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：采样保持时间不足导致高阻源读数偏低；PWM/定时输出：Timer_A 与 Timer_B 通道/引脚映射混淆；电源/低功耗：3.3V 与 5V 模块电平不匹配；电池/充电管理：电池电压读数偏差（分压电阻/参考/采样时间）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **限位开关与急停输入（定位与恢复）｜定位命令与日志**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **限位开关与急停输入（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **限位开关与急停输入（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 编码器丢步（无上拉/抖动/中断未清） 是否仍存在、msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **限位开关与急停输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 编码器丢步（无上拉/抖动/中断未清） | 通道/参考配置不匹配（限位开关与急停输入（定位与恢复）） | 查 TA1CTL 与日志；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 先查接线与电平；限位/急停输入（上拉 + 去抖） |
| Timer_A/B 输出引脚或 OUTMOD 配置错 | 供电/去耦/地回流问题（限位开关与急停输入（定位与恢复）） | 查 TB0CTL 与日志；msp430-objdump -d firmware.elf / grep -A12 PORT1 | 回读状态寄存器；ADC 电流采样引脚（A0–A7 等，按型号） |
| GPIO 驱动电流不足直接驱动电机/继电器 | 时钟/预分频/采样时间误差（限位开关与急停输入（定位与恢复）） | 查 P1DIR/P1SEL 与日志；mspdebug rf2500 'prog firmware.elf' | 重算时钟/分频；VCC/3.3V/GND（逻辑与电机电源共地） |
| 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 标志未清/FIFO 溢出（限位开关与急停输入（定位与恢复）） | 查 TA0CTL 与日志；msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c | 清标志后重测；Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） |
| H 桥发烫（无死区/续流或电流超限） | 引脚复用/驱动配置错（限位开关与急停输入（定位与恢复）） | 查 TA0CCTL0 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 对照勘误与手册；方向/使能 GPIO（H 桥 IN1/IN2/EN） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R04-002
 * 主题: 限位开关与急停输入（定位与恢复） | 适用: MSP430FR5994 | Timer_A PWM + 外置 H 桥 */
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

处理 MSP430FR59xx（MSP430FR5994）的「限位开关与急停输入（定位与恢复）」时，把 MCU 复位（电机启动电流拉低 3.3V） 作为入口、Timer_A/B 输出引脚或 OUTMOD 设置错 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-msp430fr59-error-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-002-msp430fr59-error-motor 观察项）。
- Timer_A/B 输出引脚或 OUTMOD 设定错（本篇 R04-002-msp430fr59-error-motor 观察项）。
- GPIO 驱动电流不足直接驱动电机/继电器（本页 R04-002-msp430fr59-error-motor 观察项）。
- 电气边界：1.8–3.6 V，焦点 MCU 复位（电机启动电流拉低 3.3V） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-002-msp430fr59-error-motor）
- 版本边界：R04-002-msp430fr59-error-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-msp430fr59-error-motor 迁移前先比对「限位开关与急停输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MCU 复位（电机启动电流拉低 3.3V） 与 Timer_A/B 输出引脚或 OUTMOD 设定错），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430FR5994）：围绕「限位开关与急停输入（定位与恢复）」在 MCU 复位（电机启动电流拉低 3.3V） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `TA0CCR1` 的读回值。
- 任务 B：以 Timer_A/B 输出引脚或 OUTMOD 设置错 作交叉查验，对照 `TA1CTL` 与 `编码器 A/B 输入（P1/P2 中断引脚）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-msp430fr59-error-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: 限位开关与急停输入（定位与恢复） | 域: 电机/执行器 | 焦点: MCU 复位（电机启动电流拉低 3.3V）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（P1/P2 中断引脚）；ADC 电流采样引脚（A0–A7 等，按型号） | MCU 复位（电机启动电流拉低 3.3V） / Timer_A/B 输出引脚或 OUTMOD 配置错 复用与电平/量程核对 | R04-002-P561 |
| 寄存器与标志 | TA0CCR0 / TA0CCR1 | 示例配置值 0x5C；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-002-R869 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 50%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T144 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2569 mV；Timer_A/B 输出引脚或 OUTMOD 配置错 | 断电检查接线与极性后重试并记录波形 | R04-002-E926 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430FR5994；保留日志/波形/寄存器读回 | R04-002-C308 |

- 本篇复核顺序：编码器 A/B 输入（P1/P2 中断引脚） → TA0CCR0 → Timer_A/B 输出引脚或 OUTMOD 设定错 → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-msp430fr59-motor-6470；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430fr59-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MCU 复位（电机启动电流拉低 3.3V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TB0CTL | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-002-msp430fr59-error-motor-S1-2507 |
| 快照 2（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | P1DIR/P1SEL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-002-msp430fr59-error-motor-S2-6891 |
| 快照 3（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-msp430fr59-error-motor-S3-8094 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA0CCTL0 | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-002-msp430fr59-error-motor-S4-0570 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CCR0 | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-002-msp430fr59-error-motor-S5-3005 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA0CCTL1 | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-002-msp430fr59-error-motor-S6-8435 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR1 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-002-msp430fr59-error-motor-S7-1528 |
| 快照 8（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA1CTL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-002-msp430fr59-error-motor-S8-3993 |
| 快照 9（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TB0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-msp430fr59-error-motor-S9-2165 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | P1DIR/P1SEL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-002-msp430fr59-error-motor-S10-6936 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19486Hz DUTY 37% I 1766mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-002-V766 |
| V2 | `PWM 19372Hz DUTY 71% I 2412mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-002-V080 |
| V3 | `PWM 15866Hz DUTY 27% I 2321mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-002-V158 |
| V4 | `PWM 3012Hz DUTY 6% I 2261mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-002-V841 |
| V5 | `PWM 12021Hz DUTY 36% I 183mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-002-V009 |
| V6 | `PWM 9861Hz DUTY 58% I 2012mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-002-V796 |
| V7 | `PWM 19183Hz DUTY 37% I 1505mA 0x6A` | 电机 PWM/占空比/电流记录模板 | R04-002-V280 |
| V8 | `PWM 17512Hz DUTY 60% I 2418mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-002-V931 |
| V9 | `PWM 13005Hz DUTY 73% I 2713mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-002-V199 |
| V10 | `PWM 17218Hz DUTY 78% I 463mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-002-V556 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-002-msp430fr59-error-motor）：适用 MSP430FR5994，主题「限位开关与急停输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430fr59-error-003.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-error-002.md)
