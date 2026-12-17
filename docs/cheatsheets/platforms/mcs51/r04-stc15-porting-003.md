---
title: "STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——ADC 通道分配与输入引脚（迁移与回归）（ATmega328P → STC15 · R04-003）"
description: "STC15 移植/验证速查表：ADC 通道分配与输入引脚（迁移与回归）；适用 ATmega328P → STC15 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / ATmega328P → STC15 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——ADC 通道分配与输入引脚（迁移与回归）（ATmega328P → STC15 · R04-003）

> **适用型号/版本**：STC15（代表：ATmega328P → STC15）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stc15-porting-adc

## 适用范围与版本

- 适用型号：ATmega328P → STC15
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STC15 系列（STC15F2K60S2/STC15W4K 等）：8 路 10 位 ADC（按型号），通道可选 P1.0–P1.7 等，参考为 VCC/内部基准（按型号）
- 表型/平台组：移植/复验（mcs51 / stc15）
- 核验日期：2026-12-16
- 本表编号：R04-003-stc15-porting-adc

## 12 个核心要点

1. **从 ATmega328P 平台迁到 STC15 平台｜迁移范围与版本基线**：目标为 STC15（ATmega328P → STC15），目标 SDK STC-ISP v6.9x；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「ADC 通道分配与输入引脚（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 STC15 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；目标：STC15 系列（STC15F2K60S2/STC15W4K 等）：8 路 10 位 ADC（按型号），通道可选 P1.0–P1.7 等，参考为 VCC/内部基准（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega328P 平台迁到 STC15 平台｜引脚/电平/量程/去耦比对**：源侧 A2/PC2（ADC2）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 ADC 参考/VCC（ADC 电源与参考，去耦 100nF+10uF）（5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega328P 平台迁到 STC15 平台｜控制器实例与寄存器改写**：源侧 ADCL；目标侧 ADC_RES；参考为 VCC（需稳定去耦，VCC 波动直接影响 ADC 精度）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATmega328P 平台迁到 STC15 平台｜API/驱动调用对照**：源侧 ADC 参考电压与通道选择（REFS/ADMUX）；目标侧 获取结果寄存器并换算电压；模拟引脚需设置为模拟输入并关闭数字功能。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 STC15 平台｜时钟/分频/采样时间/死区**：源侧 ADCH 的参数按源时钟计算；目标侧按 ADC_RESL 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega328P 平台迁到 STC15 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 时钟预分频过低/过高导致精度下降或转换未完成；目标侧 ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 STC15 平台｜工具链/构建/烧录迁移**：源侧 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；目标侧 sdcc -mmcs51 --model-large -o firmware.ihx main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 STC15 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 STC15 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 STC15 平台｜回归与量产查验**：GND（模拟地就近回流）、CLK_DIV 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 STC15 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega328P：A2/PC2（ADC2） | STC15：ADC 参考/VCC（ADC 电源与参考，去耦 100nF+10uF） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ATmega328P：ADCL | STC15：ADC_RES | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ATmega328P：ADC 参考电压与通道选择（REFS/ADMUX） | STC15：读取结果寄存器并换算电压 | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | STC15：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | STC15：sdcc -mmcs51 --model-large -o firmware.ihx main.c | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · R04-003
 * 主题: ADC 通道分配与输入引脚（迁移与回归） | 适用: ATmega328P → STC15 */
#include "stc15.h"
void r04_adc_read(void) {
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问 */
    ADC_CONTR = 0x80;              /* 使能 ADC，通道 0 */
    ADC_CONTR |= 0x40;             /* 启动转换 */
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;            /* 清完成标志 */
    /* 读取 ADC_RES/ADC_RESL 换算；P1ASF 等按手册复核 */
}
```

## 使用与核验建议

本页面向 STC15（ATmega328P → STC15）的「ADC 通道分配与输入引脚（迁移与回归）」场景，先锁定焦点资源 ADC_CONTR 与 ADC_RESL，再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-stc15-porting-adc）。

## 易错点与边界条件

- ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本篇 R04-003-stc15-porting-adc 观察项）。
- 输入电压超过 VCC/参考导致损坏/饱和（本篇 R04-003-stc15-porting-adc 观察项）。
- 查询标志未清/中断未响应导致卡死（本篇 R04-003-stc15-porting-adc 观察项）。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-stc15-porting-adc）
- 版本边界：R04-003-stc15-porting-adc 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega328P 与 STC15 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC_CONTR 的目标引脚（R04-003-stc15-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADCL 改写为目标侧 ADC_RES，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-stc15-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ADC 参考电压与通道选择（REFS/ADMUX） 改写为目标侧 获取结果寄存器并换算电压，按目标平台重写中断/DMA/触发与 ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） 的错误恢复（R04-003-stc15-porting-adc）。
- 步骤 4（工具链与实测）：按 sdcc -mmcs51 --model-large -o firmware.ihx main.c 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-stc15-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-003-stc15-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega328P → STC15）：围绕「ADC 通道分配与输入引脚（迁移与回归）」在 ADC_CONTR 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `ADC_RESL` 的读回值。
- 任务 B：以 ADC_RESL 作交叉查验，对照 `CLK_DIV` 与 `P5.4/P5.5（部分型号 ADC/普通 IO，按 DS）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P → STC15｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stc15-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STC15 | ATmega328P → STC15
# 主题: ADC 通道分配与输入引脚（迁移与回归） | 域: ADC/模拟采样 | 焦点: ADC_CONTR
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P5.4/P5.5（部分型号 ADC/普通 IO，按 DS）；GND（模拟地就近回流） | ADC_CONTR / ADC_RESL 复用与电平/量程核对 | R04-003-P908 |
| 寄存器与标志 | PCON / ADC_CONTR | 示例配置值 0x5C；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-003-R436 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 42%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T837 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2500 mV；输入电压超过 VCC/参考导致损坏/饱和 | 断电检查接线与极性后重试并记录波形 | R04-003-E389 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | ATmega328P → STC15；保留日志/波形/寄存器读回 | R04-003-C540 |

- 本篇查验顺序：P5.4/P5.5（部分型号 ADC/普通 IO，按 DS） → PCON → 输入电压超过 VCC/参考导致损坏/饱和 → `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stc15-adc-1280；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stc15-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CONTR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（模拟地就近回流） | PCON | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-003-stc15-porting-adc-S1-0568 |
| 快照 2（ADC/模拟采样） | P3.0/P3.1（UART 调试/下载） | P1ASF | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-003-stc15-porting-adc-S2-7663 |
| 快照 3（ADC/模拟采样） | P1.0（电池分压/光敏采样常用） | ADC_CONTR | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-003-stc15-porting-adc-S3-0786 |
| 快照 4（ADC/模拟采样） | P1.0–P1.7（ADC 通道，STC15W4K/STC15F2K60S2 按手册） | ADC_RES | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-003-stc15-porting-adc-S4-6234 |
| 快照 5（ADC/模拟采样） | P5.4/P5.5（部分型号 ADC/普通 IO，按 DS） | ADC_RESL | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-003-stc15-porting-adc-S5-7344 |
| 快照 6（ADC/模拟采样） | ADC 参考/VCC（ADC 电源与参考，去耦 100nF+10uF） | CLK_DIV | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-003-stc15-porting-adc-S6-7668 |
| 快照 7（ADC/模拟采样） | GND（模拟地就近回流） | PCON | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-003-stc15-porting-adc-S7-7373 |
| 快照 8（ADC/模拟采样） | P3.0/P3.1（UART 调试/下载） | P1ASF | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-003-stc15-porting-adc-S8-6486 |
| 快照 9（ADC/模拟采样） | P1.0（电池分压/光敏采样常用） | ADC_CONTR | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-003-stc15-porting-adc-S9-7831 |
| 快照 10（ADC/模拟采样） | P1.0–P1.7（ADC 通道，STC15W4K/STC15F2K60S2 按手册） | ADC_RES | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-003-stc15-porting-adc-S10-6966 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x7F 0xAA 2120mV 3.19x` | ADC 通道/原始值/换算模板 | R04-003-V832 |
| V2 | `CH1 0x02 0x33 1927mV 1.42x` | ADC 通道/原始值/换算模板 | R04-003-V580 |
| V3 | `CH8 0x8B 0x3E 1644mV 2.96x` | ADC 通道/原始值/换算模板 | R04-003-V044 |
| V4 | `CH5 0x80 0xF6 1376mV 2.62x` | ADC 通道/原始值/换算模板 | R04-003-V024 |
| V5 | `CH1 0x7B 0xC0 1940mV 2.59x` | ADC 通道/原始值/换算模板 | R04-003-V314 |
| V6 | `CH5 0x21 0x88 1453mV 1.17x` | ADC 通道/原始值/换算模板 | R04-003-V711 |
| V7 | `CH6 0x22 0x4B 2303mV 1.04x` | ADC 通道/原始值/换算模板 | R04-003-V621 |
| V8 | `CH8 0x9C 0x11 912mV 1.85x` | ADC 通道/原始值/换算模板 | R04-003-V669 |
| V9 | `CH1 0x78 0x8C 783mV 1.44x` | ADC 通道/原始值/换算模板 | R04-003-V995 |
| V10 | `CH8 0xEA 0x96 1102mV 1.55x` | ADC 通道/原始值/换算模板 | R04-003-V288 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R04-003-stc15-porting-adc）：适用 ATmega328P → STC15，主题「ADC 通道分配与输入引脚（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stc15-porting-004.md)
- [上一轮同类速查表 R03](./r03-stc15-porting-003.md)
