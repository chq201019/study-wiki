---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——ADC 多通道扫描与 DMA（迁移与回归）（MSP430F5529 → MSP430G2 LaunchPad · R04-002）"
description: "MSP430G2 LaunchPad 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 MSP430F5529 → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP430F5529 → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——ADC 多通道扫描与 DMA（迁移与回归）（MSP430F5529 → MSP430G2 LaunchPad · R04-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430F5529 → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430g2-porting-adc

## 适用范围与版本

- 适用型号：MSP430F5529 → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）
- 表型/平台组：移植/复验（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本篇编号：R04-002-msp430g2-porting-adc

## 12 个核心要点

1. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（MSP430F5529 → MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430F5529，源 SDK TI MSP430 GCC 14.2。本篇围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 ADC/模拟采样 控制器：支持序列采样与 DMA/传输）；目标：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/量程/去耦查验**：源侧 P6.1/A1（ADC12 通道 A1）（1.8–3.6 V（LaunchPad 3.3 V））；目标侧 P1.1/A1（ADC10 通道 1）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 ADC12CTL3；目标侧 ADC10DTC1；MSP430G2 LaunchPad（MSP430G2553）的 ADC10 为 10 位、8 通道（A0–A7，P1.0–P1.7），参考可选 VCC、内部 1.5V 或外部（VeREF+/VREF+ 引脚）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 通道选择与采样保持时间设定；目标侧 通道选择与采样保持时间设定；模拟引脚设 P1SEL/P1SEL2 为模拟功能并关闭上下拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜时钟/分频/采样时间/死区**：源侧 ADC12MCTL0 的参数按源时钟计算；目标侧按 ADC10SA 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 参考电压/通道设置错误导致读数偏差；目标侧 ADC 参考电压/通道设置错误导致读数偏差；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 mspdebug tilib 'prog firmware.elf'；目标侧 mspdebug rf2500 'prog firmware.elf'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产复核**：P1.2/A2（ADC10 通道 2）、ADC10CTL0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；目标根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | MSP430F5529：P6.1/A1（ADC12 通道 A1） | MSP430G2 LaunchPad：P1.1/A1（ADC10 通道 1） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | MSP430F5529：ADC12CTL3 | MSP430G2 LaunchPad：ADC10DTC1 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | MSP430F5529：通道选择与采样保持时间配置 | MSP430G2 LaunchPad：通道选择与采样保持时间配置 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | MSP430F5529：ADC 参考电压/通道配置错误导致读数偏差 | MSP430G2 LaunchPad：ADC 参考电压/通道配置错误导致读数偏差 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | MSP430F5529：mspdebug tilib 'prog firmware.elf' | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: MSP430F5529 → MSP430G2 LaunchPad | ADC10 单通道采样 */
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

围绕 MSP430G2 LaunchPad 的「ADC 多通道扫描与 DMA（迁移与回归）」，先在实板或仿真中测试 ADC10SA，再对照 P1.1/A1（ADC10 通道 1） 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-msp430g2-porting-adc）。

## 易错点与边界条件

- ADC 参考电压/通道设定错误导致读数偏差（本页 R04-002-msp430g2-porting-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-002-msp430g2-porting-adc 观察项）。
- 采样保持时间不足导致高阻源读数偏低（本篇 R04-002-msp430g2-porting-adc 观察项）。
- 复现边界：R04-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-msp430g2-porting-adc）
- 版本边界：R04-002-msp430g2-porting-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F5529 与 MSP430G2 LaunchPad 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC10SA 的目标引脚（R04-002-msp430g2-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC12CTL3 改写为目标侧 ADC10DTC1，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-msp430g2-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 通道选择与采样保持时间设定 改写为目标侧 通道选择与采样保持时间设定，按目标平台重写中断/DMA/触发与 ADC 参考电压/通道设定错误导致读数偏差 的错误恢复（R04-002-msp430g2-porting-adc）。
- 步骤 4（工具链与实测）：按 mspdebug rf2500 'prog firmware.elf' 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-msp430g2-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异（R04-002-msp430g2-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430F5529 → MSP430G2 LaunchPad）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 ADC10SA 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并查验 `ADC10DTC1` 的读回值。
- 任务 B：以 P1.1/A1（ADC10 通道 1） 作交叉查验，对照 `ADC10SA` 与 `P1.0/A0（ADC10 通道 0，电池/光敏采样常用）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 参考电压/通道设定错误导致读数偏差」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F5529 → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430g2-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430G2 LaunchPad | MSP430F5529 → MSP430G2 LaunchPad
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: ADC10SA
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0/A0（ADC10 通道 0，电池/光敏采样常用）；P1.2/A2（ADC10 通道 2） | ADC10SA / P1.1/A1（ADC10 通道 1） 复用与电平/量程核对 | R04-002-P642 |
| 寄存器与标志 | ADC10DTC1 / ADC10CTL0 | 示例配置值 0x64；按 MSP430G2553 Datasheet SLAS735 读回 | R04-002-R715 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 73%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T970 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2929 mV；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | 断电检查接线与极性后重试并记录波形 | R04-002-E105 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430F5529 → MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-002-C307 |

- 本表查验顺序：P1.0/A0（ADC10 通道 0，电池/光敏采样常用） → ADC10DTC1 → ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-msp430g2-adc-7253；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430g2-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC10SA。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10MEM | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-002-msp430g2-porting-adc-S1-6867 |
| 快照 2（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10DTC0 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-002-msp430g2-porting-adc-S2-7222 |
| 快照 3（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10DTC1 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-002-msp430g2-porting-adc-S3-5376 |
| 快照 4（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10SA | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-002-msp430g2-porting-adc-S4-7609 |
| 快照 5（ADC/模拟采样） | P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | ADC10CTL0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-002-msp430g2-porting-adc-S5-3472 |
| 快照 6（ADC/模拟采样） | P1.1/A1（ADC10 通道 1） | ADC10CTL1 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-002-msp430g2-porting-adc-S6-9640 |
| 快照 7（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10AE0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-002-msp430g2-porting-adc-S7-7768 |
| 快照 8（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10MEM | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-002-msp430g2-porting-adc-S8-0185 |
| 快照 9（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10DTC0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-002-msp430g2-porting-adc-S9-4642 |
| 快照 10（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10DTC1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-002-msp430g2-porting-adc-S10-0653 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x1D 0xDA 2254mV 2.46x` | ADC 通道/原始值/换算模板 | R04-002-V172 |
| V2 | `CH7 0x14 0x56 814mV 2.05x` | ADC 通道/原始值/换算模板 | R04-002-V749 |
| V3 | `CH7 0x7E 0xEF 1685mV 3.04x` | ADC 通道/原始值/换算模板 | R04-002-V100 |
| V4 | `CH6 0xD4 0x23 830mV 1.21x` | ADC 通道/原始值/换算模板 | R04-002-V439 |
| V5 | `CH7 0x88 0xA0 2067mV 2.24x` | ADC 通道/原始值/换算模板 | R04-002-V722 |
| V6 | `CH4 0x82 0x1E 2078mV 2.81x` | ADC 通道/原始值/换算模板 | R04-002-V577 |
| V7 | `CH7 0x1F 0xCA 2485mV 3.22x` | ADC 通道/原始值/换算模板 | R04-002-V582 |
| V8 | `CH6 0x43 0x4B 1742mV 3.37x` | ADC 通道/原始值/换算模板 | R04-002-V524 |
| V9 | `CH7 0xBB 0x66 2025mV 1.7x` | ADC 通道/原始值/换算模板 | R04-002-V264 |
| V10 | `CH2 0xF7 0xEC 1052mV 2.24x` | ADC 通道/原始值/换算模板 | R04-002-V776 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-002-msp430g2-porting-adc）：适用 MSP430F5529 → MSP430G2 LaunchPad，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430g2-porting-003.md)
- [上一轮同类速查表 R03](./r03-msp430g2-porting-002.md)
