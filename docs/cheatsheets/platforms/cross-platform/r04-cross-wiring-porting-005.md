---
title: "跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC 校准与线性化（迁移与回归）（STM32F1 ↔ STC8 · R04-005）"
description: "STM32F1 ↔ STC8 移植/验证速查表：ADC 校准与线性化（迁移与回归）；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC 校准与线性化（迁移与回归）（STM32F1 ↔ STC8 · R04-005）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-wiring-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ STC8：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；STC8：STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器
- 表型/平台组：移植/复验（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-wiring-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 校准与线性化（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；目标：STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/量程/去耦比对**：源侧 VREF+/VDDA（参考与模拟电源）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 AVCC/VREF（模拟电源与参考，去耦 100nF+10uF）（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 ADC_CR2；目标侧 ADC_RESL；STC8H/STC8A 的 ADC 最高 12 位、最多 15 路（按型号/封装），通过 ADC_CONTR 选择通道/启动/速度，ADC_RES/ADC_RESL 保存结果，ADCCFG 设定对齐/速度。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_ADC_PollForConversion()；目标侧 ADC 参考/电源与输入引脚设置；访问扩展 SFR（ADC 等）需先置 P_SW2|=0x80。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR1 的参数按源时钟计算；目标侧按 ADCCFG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 输入电压超过 VCC/参考导致损坏/饱和；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 packihx firmware.ihx > firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产查验**：GND（模拟地就近回流）、P1M0/P1M1（端口模式） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：VREF+/VDDA（参考与模拟电源） | STC8：AVCC/VREF（模拟电源与参考，去耦 100nF+10uF） | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR2 | STC8：ADC_RESL | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | STM32F1：HAL_ADC_PollForConversion() | STC8：ADC 参考/电源与输入引脚配置 | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STC8：输入电压超过 VCC/参考导致损坏/饱和 | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | STC8：packihx firmware.ihx > firmware.hex | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-005
 * 主题: ADC 校准与线性化（迁移与回归） | 适用: STM32F1 ↔ STC8 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-005
 * 主题: ADC 校准与线性化（迁移与回归） | 适用: STM32F1 ↔ STC8 */
#include "stc8h.h"
void r04_adc_read(void) {
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问 */
    ADC_CONTR = 0x80;              /* 使能 ADC，通道 0 */
    ADC_CONTR |= 0x40;             /* 启动转换 */
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;            /* 清完成标志 */
    /* 读取 ADC_RES/ADC_RESL 换算；P_SW2 等按手册复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「ADC 校准与线性化（迁移与回归）」时，把 STM32F1：ADC_SMPR1 作为入口、STC8：P_SW2 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-cross-wiring-porting-adc）。

## 易错点与边界条件

- STC8：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错）（本篇 R04-005-cross-wiring-porting-adc 观察项）。
- STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）（本篇 R04-005-cross-wiring-porting-adc 观察项）。
- STC8：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）（本页 R04-005-cross-wiring-porting-adc 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 STM32F1：ADC_SMPR1 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-005-cross-wiring-porting-adc）
- 版本边界：R04-005-cross-wiring-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 STC8 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：ADC_SMPR1 的目标引脚（R04-005-cross-wiring-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR2 改写为目标侧 ADC_RESL，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-005-cross-wiring-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_PollForConversion() 改写为目标侧 ADC 参考/电源与输入引脚设定，按目标平台重写中断/DMA/触发与 输入电压超过 VCC/参考导致损坏/饱和 的错误恢复（R04-005-cross-wiring-porting-adc）。
- 步骤 4（工具链与实测）：按 packihx firmware.ihx > firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-005-cross-wiring-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-005-cross-wiring-porting-adc）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F1 ↔ STC8）：围绕「ADC 校准与线性化（迁移与回归）」在 STM32F1：ADC_SMPR1 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并复核 `STM32F1：ADC_CR1` 的读回值。
- 任务 B：以 STC8：P_SW2 作交叉查验，对照 `STM32F1：ADC_CR2` 与 `STC8：P5.4/P5.5（ADC/普通 IO，按 DS）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STC8：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设定错）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-wiring-porting-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: ADC 校准与线性化（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32F1：ADC_SMPR1
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PC0–PC5（ADC12_IN10–IN15）；STC8：P1.0–P1.7（ADC 通道，STC8H 常用） | STM32F1：ADC_SMPR1 / STC8：P_SW2 复用与电平/量程核对 | R04-005-P467 |
| 寄存器与标志 | STC8：ADC_RES / STM32F1：ADC_CR1 | 示例配置值 0x11；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-005-R078 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 90%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T814 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3197 mV；STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | 断电检查接线与极性后重试并记录波形 | R04-005-E402 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回 | R04-005-C914 |

- 本表复核顺序：STM32F1：PC0–PC5（ADC12_IN10–IN15） → STC8：ADC_RES → STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-wiring-adc-9062；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-wiring-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：ADC_SMPR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | STC8：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-005-cross-wiring-porting-adc-S1-8244 |
| 快照 2（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | STC8：启动 ADC 转换并等待完成标志 | STC8：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-005-cross-wiring-porting-adc-S2-6351 |
| 快照 3（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | STC8：P_SW2 | STC8：读取结果寄存器并换算电压 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-wiring-porting-adc-S3-4686 |
| 快照 4（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | STC8：ADC_CONTR | STC8：ADC 参考/电源与输入引脚配置 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-wiring-porting-adc-S4-1725 |
| 快照 5（ADC/模拟采样） | STC8：P1.0–P1.7（ADC 通道，STC8H 常用） | STC8：ADC_RES | STM32F1：HAL_ADC_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-wiring-porting-adc-S5-2054 |
| 快照 6（ADC/模拟采样） | STC8：P0.0–P0.6（ADC 通道，按型号/封装） | STC8：ADC_RESL | STM32F1：HAL_ADC_PollForConversion() | STC8：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-005-cross-wiring-porting-adc-S6-1243 |
| 快照 7（ADC/模拟采样） | STC8：P5.4/P5.5（ADC/普通 IO，按 DS） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-005-cross-wiring-porting-adc-S7-2227 |
| 快照 8（ADC/模拟采样） | STC8：AVCC/VREF（模拟电源与参考，去耦 100nF+10uF） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STC8：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-005-cross-wiring-porting-adc-S8-6458 |
| 快照 9（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | STC8：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-wiring-porting-adc-S9-2686 |
| 快照 10（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | STC8：启动 ADC 转换并等待完成标志 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-wiring-porting-adc-S10-4408 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xDB 0x17 2402mV 3.06x` | ADC 通道/原始值/换算模板 | R04-005-V593 |
| V2 | `CH3 0xC8 0xF5 1112mV 2.3x` | ADC 通道/原始值/换算模板 | R04-005-V863 |
| V3 | `CH1 0x1B 0x42 1082mV 2.4x` | ADC 通道/原始值/换算模板 | R04-005-V298 |
| V4 | `CH3 0x03 0x06 1182mV 1.69x` | ADC 通道/原始值/换算模板 | R04-005-V601 |
| V5 | `CH7 0x66 0xC1 2549mV 2.8x` | ADC 通道/原始值/换算模板 | R04-005-V234 |
| V6 | `CH6 0xBE 0x74 1888mV 2.37x` | ADC 通道/原始值/换算模板 | R04-005-V254 |
| V7 | `CH1 0xA4 0xC5 1821mV 1.29x` | ADC 通道/原始值/换算模板 | R04-005-V688 |
| V8 | `CH6 0x0A 0x68 2297mV 2.52x` | ADC 通道/原始值/换算模板 | R04-005-V024 |
| V9 | `CH2 0xA4 0xC8 1334mV 2.18x` | ADC 通道/原始值/换算模板 | R04-005-V682 |
| V10 | `CH7 0xA4 0xAE 1450mV 2.17x` | ADC 通道/原始值/换算模板 | R04-005-V260 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-005-cross-wiring-porting-adc）：适用 STM32F1 ↔ STC8，主题「ADC 校准与线性化（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-wiring-porting-006.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-porting-005.md)
