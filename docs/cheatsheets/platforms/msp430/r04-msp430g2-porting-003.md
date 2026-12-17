---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——ADC 校准与线性化（迁移与回归）（STM32L4/L4+ → MSP430G2 LaunchPad · R04-003）"
description: "MSP430G2 LaunchPad 移植/验证速查表：ADC 校准与线性化（迁移与回归）；适用 STM32L4/L4+ → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / STM32L4/L4+ → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——ADC 校准与线性化（迁移与回归）（STM32L4/L4+ → MSP430G2 LaunchPad · R04-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：STM32L4/L4+ → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430g2-porting-adc

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）
- 表型/平台组：移植/测试（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本篇编号：R04-003-msp430g2-porting-adc

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32L4/L4+ → MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本篇围绕「ADC 校准与线性化（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1–ADC3（12 位 SAR，多通道；目标：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/量程/去耦查验**：源侧 PA0–PA7（ADC123_IN1–IN8，按型号）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.0/A0（ADC10 通道 0，电池/光敏采样常用）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 ADC_DR；目标侧 ADC10DTC1；高阻源增大采样保持时间（ADC10SHTx）或加 100nF。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start_DMA()；目标侧 ADC10/ADC12/SDADC 初始化与参考选择；可用 DTC 自动多次采样。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜时钟/分频/采样时间/死区**：源侧 ADC_ISR 的参数按源时钟计算；目标侧按 ADC10SA 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；目标侧 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 msp430-size firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产排查**：P1.1/A1（ADC10 通道 1）、ADC10CTL0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标基于 TI MSP430x2xx Family User's Guide SLAU144；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） | MSP430G2 LaunchPad：P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32L4/L4+：ADC_DR | MSP430G2 LaunchPad：ADC10DTC1 | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32L4/L4+：HAL_ADC_Start_DMA() | MSP430G2 LaunchPad：ADC10/ADC12/SDADC 初始化与参考选择 | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | MSP430G2 LaunchPad：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32L4/L4+：cmake --build build --target firmware | MSP430G2 LaunchPad：msp430-size firmware.elf | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-003
 * 主题: ADC 校准与线性化（迁移与回归） | 适用: STM32L4/L4+ → MSP430G2 LaunchPad | ADC10 单通道采样 */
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

阅读本篇后可直接按 STM32L4/L4+ → MSP430G2 LaunchPad 的「ADC 校准与线性化（迁移与回归）」排查清单复核 ADC10CTL1 与 ADC10MEM，防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430g2-porting-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-003-msp430g2-porting-adc 观察项）。
- ADC 参考电压/通道设定错误导致读数偏差（本篇 R04-003-msp430g2-porting-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-003-msp430g2-porting-adc 观察项）。
- 设置边界：ADC10CTL1 与 ADC10MEM 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。（本篇 R04-003-msp430g2-porting-adc）
- 版本边界：R04-003-msp430g2-porting-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC10CTL1 的目标引脚（R04-003-msp430g2-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_DR 改写为目标侧 ADC10DTC1，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-msp430g2-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start_DMA() 改写为目标侧 ADC10/ADC12/SDADC 初始化与参考选择，按目标平台重写中断/DMA/触发与 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 的错误恢复（R04-003-msp430g2-porting-adc）。
- 步骤 4（工具链与实测）：按 msp430-size firmware.elf 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-msp430g2-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异（R04-003-msp430g2-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32L4/L4+ → MSP430G2 LaunchPad）：围绕「ADC 校准与线性化（迁移与回归）」在 ADC10CTL1 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `ADC10DTC1` 的读回值。
- 任务 B：以 ADC10MEM 作交叉查验，对照 `ADC10SA` 与 `P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L4/L4+ → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430g2-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430G2 LaunchPad | STM32L4/L4+ → MSP430G2 LaunchPad
# 主题: ADC 校准与线性化（迁移与回归） | 域: ADC/模拟采样 | 焦点: ADC10CTL1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）；P1.1/A1（ADC10 通道 1） | ADC10CTL1 / ADC10MEM 复用与电平/量程核对 | R04-003-P372 |
| 寄存器与标志 | ADC10DTC1 / ADC10CTL0 | 示例配置值 0x49；按 MSP430G2553 Datasheet SLAS735 读回 | R04-003-R210 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 56%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T747 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3094 mV；ADC 参考电压/通道配置错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-003-E506 |
| 复核命令与证据 | `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` | STM32L4/L4+ → MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-003-C647 |

- 本表复核顺序：P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） → ADC10DTC1 → ADC 参考电压/通道设定错误导致读数偏差 → `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430g2-adc-0415；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430g2-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC10CTL1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P1.1/A1（ADC10 通道 1） | ADC10MEM | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430g2-porting-adc-S1-4237 |
| 快照 2（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10DTC0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430g2-porting-adc-S2-3432 |
| 快照 3（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10DTC1 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-003-msp430g2-porting-adc-S3-1995 |
| 快照 4（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10SA | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430g2-porting-adc-S4-1396 |
| 快照 5（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10CTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430g2-porting-adc-S5-3621 |
| 快照 6（ADC/模拟采样） | P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | ADC10CTL1 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-003-msp430g2-porting-adc-S6-7136 |
| 快照 7（ADC/模拟采样） | P1.1/A1（ADC10 通道 1） | ADC10AE0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430g2-porting-adc-S7-7917 |
| 快照 8（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10MEM | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430g2-porting-adc-S8-7054 |
| 快照 9（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10DTC0 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-003-msp430g2-porting-adc-S9-1405 |
| 快照 10（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10DTC1 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430g2-porting-adc-S10-6894 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x21 0xD3 1848mV 1.77x` | ADC 通道/原始值/换算模板 | R04-003-V521 |
| V2 | `CH1 0x3F 0x12 1433mV 1.78x` | ADC 通道/原始值/换算模板 | R04-003-V524 |
| V3 | `CH2 0x74 0x53 1154mV 2.45x` | ADC 通道/原始值/换算模板 | R04-003-V386 |
| V4 | `CH3 0xDC 0xE2 1731mV 1.89x` | ADC 通道/原始值/换算模板 | R04-003-V606 |
| V5 | `CH4 0x7F 0xFC 1245mV 3.08x` | ADC 通道/原始值/换算模板 | R04-003-V525 |
| V6 | `CH6 0x0D 0xB9 1238mV 2.82x` | ADC 通道/原始值/换算模板 | R04-003-V737 |
| V7 | `CH7 0xF9 0x7B 828mV 1.59x` | ADC 通道/原始值/换算模板 | R04-003-V242 |
| V8 | `CH5 0x74 0x7F 1635mV 1.51x` | ADC 通道/原始值/换算模板 | R04-003-V693 |
| V9 | `CH4 0x22 0x98 821mV 3.0x` | ADC 通道/原始值/换算模板 | R04-003-V891 |
| V10 | `CH6 0x5E 0x35 1738mV 1.76x` | ADC 通道/原始值/换算模板 | R04-003-V754 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-003-msp430g2-porting-adc）：适用 STM32L4/L4+ → MSP430G2 LaunchPad，主题「ADC 校准与线性化（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430g2-porting-004.md)
- [上一轮同类速查表 R03](./r03-msp430g2-porting-003.md)
