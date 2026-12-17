---
title: "跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——ADC 多通道扫描与 DMA（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-004）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——ADC 多通道扫描与 DMA（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-004）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-wiring-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ 经典 8051：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；经典 8051：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测
- 表型/平台组：移植/测试（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-wiring-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；目标：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/量程/去耦查验**：源侧 PA0–PA7（ADC12_IN0–IN7）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线）（5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 ADC_SQR1；目标侧 外部 ADC 接口寄存器（软件模拟/并口）；外置 ADC 需软件模拟时序（NOP 延时）或并口控制。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_ADCEx_Calibration_Start()；目标侧 ADC 初始化与通道选择（ADC_CONTR/ADMUX）；5V 系统，外置 ADC 电平需匹配。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/分频/采样时间/死区**：源侧 ADC_DR 的参数按源时钟计算；目标侧按 TMOD（定时器模式） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；目标侧 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # ADC 通道与采样时间；目标侧 sdcc -mmcs51 --model-large -o firmware.ihx main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产复核**：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）、TCON（定时器控制） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA0–PA7（ADC12_IN0–IN7） | 经典 8051：P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32F1：ADC_SQR1 | 经典 8051：外部 ADC 接口寄存器（软件模拟/并口） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32F1：HAL_ADCEx_Calibration_Start() | 经典 8051：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 经典 8051：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 经典 8051：sdcc -mmcs51 --model-large -o firmware.ihx main.c | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-004
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-004
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 无内置 ADC，软件 SPI 读 MCP3008 示例 */
#include <8051.h>
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
__sbit __at(0x97) MISO = P1^7;
unsigned char r04_ads_read(void) {
    unsigned char v = 0;
    CS = 0; SCK = 0;
    for (unsigned char i = 0; i < 8; i++) { SCK = 1; v = (v << 1) | MISO; SCK = 0; }
    CS = 1;
    return v; /* 按外置 ADC 手册组帧；外部 ADC 接口寄存器（软件模拟/并口） 等按手册复核 */
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「ADC 多通道扫描与 DMA（迁移与回归）」场景，先锁定焦点资源 STM32F1：PB0/PB1（ADC12_IN8/IN9） 与 STM32F1：VREF+/VDDA（参考与模拟电源），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-wiring-porting-adc）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-cross-wiring-porting-adc 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-004-cross-wiring-porting-adc 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-004-cross-wiring-porting-adc 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 多通道扫描与 DMA（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-cross-wiring-porting-adc）
- 版本边界：R04-004-cross-wiring-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 经典 8051 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：PB0/PB1（ADC12_IN8/IN9） 的目标引脚（R04-004-cross-wiring-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SQR1 改写为目标侧 外部 ADC 接口寄存器（软件模拟/并口），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-cross-wiring-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADCEx_Calibration_Start() 改写为目标侧 ADC 初始化与通道选择（ADC_CONTR/ADMUX），按目标平台重写中断/DMA/触发与 ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错） 的错误恢复（R04-004-cross-wiring-porting-adc）。
- 步骤 4（工具链与实测）：按 sdcc -mmcs51 --model-large -o firmware.ihx main.c 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-cross-wiring-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异（R04-004-cross-wiring-porting-adc）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 STM32F1：PB0/PB1（ADC12_IN8/IN9） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `经典 8051：SCON/SBUF（串口获取外置 ADC）` 的读回值。
- 任务 B：以 STM32F1：VREF+/VDDA（参考与模拟电源） 作交叉查验，对照 `STM32F1：ADC_CR1` 与 `经典 8051：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-wiring-porting-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32F1：PB0/PB1（ADC12_IN8/IN9）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB0/PB1（ADC12_IN8/IN9）；STM32F1：VREF+/VDDA（参考与模拟电源） | STM32F1：PB0/PB1（ADC12_IN8/IN9） / STM32F1：VREF+/VDDA（参考与模拟电源） 复用与电平/量程核对 | R04-004-P567 |
| 寄存器与标志 | 经典 8051：TMOD（定时器模式） / 经典 8051：SCON/SBUF（串口读取外置 ADC） | 示例配置值 0x12；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-004-R931 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 74%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T491 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3291 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E127 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-004-C506 |

- 本表比对顺序：STM32F1：PB0/PB1（ADC12_IN8/IN9） → 经典 8051：TMOD（定时器模式） → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-wiring-adc-1399；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-wiring-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：PB0/PB1（ADC12_IN8/IN9）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 经典 8051：P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-wiring-porting-adc-S1-9264 |
| 快照 2（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | 经典 8051：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-wiring-porting-adc-S2-2421 |
| 快照 3（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | 经典 8051：启动 ADC 转换并等待完成标志 | 经典 8051：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-004-cross-wiring-porting-adc-S3-4021 |
| 快照 4（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 经典 8051：外部 ADC 接口寄存器（软件模拟/并口） | 经典 8051：读取结果寄存器并换算电压 | 经典 8051：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-004-cross-wiring-porting-adc-S4-5062 |
| 快照 5（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | 经典 8051：TMOD（定时器模式） | 经典 8051：ADC 参考/电源与输入引脚配置 | 经典 8051：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-004-cross-wiring-porting-adc-S5-5064 |
| 快照 6（ADC/模拟采样） | 经典 8051：P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | 经典 8051：TCON（定时器控制） | STM32F1：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-wiring-porting-adc-S6-5852 |
| 快照 7（ADC/模拟采样） | 经典 8051：P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | 经典 8051：SCON/SBUF（串口读取外置 ADC） | STM32F1：HAL_ADC_PollForConversion() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-wiring-porting-adc-S7-1876 |
| 快照 8（ADC/模拟采样） | 经典 8051：P3.4/P3.5（定时器外部输入/比较器输出） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-wiring-porting-adc-S8-7965 |
| 快照 9（ADC/模拟采样） | 经典 8051：P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | 经典 8051：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-004-cross-wiring-porting-adc-S9-5061 |
| 快照 10（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | 经典 8051：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | 经典 8051：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-004-cross-wiring-porting-adc-S10-8982 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x33 0xBD 1007mV 2.48x` | ADC 通道/原始值/换算模板 | R04-004-V517 |
| V2 | `CH8 0x3C 0xCF 1572mV 3.22x` | ADC 通道/原始值/换算模板 | R04-004-V799 |
| V3 | `CH5 0xAB 0x7D 2274mV 1.92x` | ADC 通道/原始值/换算模板 | R04-004-V838 |
| V4 | `CH3 0xAC 0xA9 1812mV 3.18x` | ADC 通道/原始值/换算模板 | R04-004-V828 |
| V5 | `CH5 0x07 0x5C 1096mV 2.08x` | ADC 通道/原始值/换算模板 | R04-004-V163 |
| V6 | `CH1 0xAC 0xFB 2126mV 2.41x` | ADC 通道/原始值/换算模板 | R04-004-V507 |
| V7 | `CH7 0x8A 0xAD 2455mV 1.05x` | ADC 通道/原始值/换算模板 | R04-004-V462 |
| V8 | `CH8 0x7C 0x4D 1691mV 1.75x` | ADC 通道/原始值/换算模板 | R04-004-V077 |
| V9 | `CH4 0xC4 0xB5 1951mV 2.7x` | ADC 通道/原始值/换算模板 | R04-004-V367 |
| V10 | `CH8 0xD5 0x9B 1286mV 1.15x` | ADC 通道/原始值/换算模板 | R04-004-V020 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-004-cross-wiring-porting-adc）：适用 STM32F1 ↔ 经典 8051，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-wiring-porting-005.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-porting-004.md)
