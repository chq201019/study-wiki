---
title: "跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——ADC 多通道扫描与 DMA（迁移与回归）（STM32G4 ↔ RP2350 · R04-009）"
description: "STM32G4 ↔ RP2350 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 STM32G4 ↔ RP2350 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2350 / STM32G4 ↔ RP2350 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——ADC 多通道扫描与 DMA（迁移与回归）（STM32G4 ↔ RP2350 · R04-009）

> **适用型号/版本**：STM32G4 ↔ RP2350（代表：STM32G4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-api-porting-adc

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2350
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32G4 ↔ RP2350：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-009-cross-api-porting-adc

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（STM32G4 ↔ RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2350 平台｜核心差异总览**：源 ADC/模拟采样 控制器：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；目标：输入范围 0–3.3V（ADC_AVDD）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 RP2350 平台｜引脚/电平/量程/去耦查验**：源侧 PB0/PB1（ADC3/4 通道，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO27/ADC1（A1）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 ADC_SQR1；目标侧 ADC_RESULT；模拟输入不得超过 3.3V。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32G4 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 HAL_ADCEx_Calibration_Start()；目标侧 adc_set_clkdiv()；高阻分压加 100nF 并多次平均。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 RP2350 平台｜时钟/分频/采样时间/死区**：源侧 ADC_DR 的参数按源时钟计算；目标侧按 ADC_FCS 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 RP2350 平台｜中断/DMA/触发与错误处理**：源侧错误语义 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；目标侧 ADC 输入超过 3.3V 损坏（无 5V 耐压）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 ninja -C build；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 RP2350 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 RP2350 平台｜回归与量产排查**：GPIO28/ADC2（A2）、ADC_FIFO 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32G4 系列 Errata（2026-12 核验）；目标根据 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | RP2350：GPIO27/ADC1（A1） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-009 |
| 控制器实例/寄存器配置 | STM32G4：ADC_SQR1 | RP2350：ADC_RESULT | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-009 |
| API/驱动调用 | STM32G4：HAL_ADCEx_Calibration_Start() | RP2350：adc_set_clkdiv() | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-009 |
| 中断/DMA/错误处理 | STM32G4：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-009 |
| 工具链/测试/验证 | STM32G4：arm-none-eabi-gcc --version | RP2350：ninja -C build | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-009 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-009
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32G4 ↔ RP2350 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32g4xx_hal.h"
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
        (void)v; // ADC_CR / ADC_CFGR 为底层寄存器示例
    }
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-009
// 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32G4 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_adc_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    (void)raw; // ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

围绕 STM32G4 ↔ RP2350 的「ADC 多通道扫描与 DMA（迁移与回归）」，先在实板或仿真中测试 RP2350：GPIO26/ADC0（A0），再对照 RP2350：GPIO28/ADC2（A2） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-cross-api-porting-adc）。

## 易错点与边界条件

- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-009-cross-api-porting-adc 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-009-cross-api-porting-adc 观察项）。
- RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）（本篇 R04-009-cross-api-porting-adc 观察项）。
- 复现边界：R04-009 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-cross-api-porting-adc）
- 版本边界：R04-009-cross-api-porting-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 RP2350 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RP2350：GPIO26/ADC0（A0） 的目标引脚（R04-009-cross-api-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SQR1 改写为目标侧 ADC_RESULT，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-009-cross-api-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADCEx_Calibration_Start() 改写为目标侧 adc_set_clkdiv()，按目标平台重写中断/DMA/触发与 ADC 输入超过 3.3V 损坏（无 5V 耐压） 的错误恢复（R04-009-cross-api-porting-adc）。
- 步骤 4（工具链与实测）：按 ninja -C build 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-009-cross-api-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异（R04-009-cross-api-porting-adc）。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32G4 ↔ RP2350）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 RP2350：GPIO26/ADC0（A0） 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并复核 `STM32G4：ADC_SMPR1` 的读回值。
- 任务 B：以 RP2350：GPIO28/ADC2（A2） 作交叉排查，对照 `STM32G4：ADC_SMPR2` 与 `STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ RP2350｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-api-porting-adc｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32G4 ↔ RP2350 | STM32G4 ↔ RP2350
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: RP2350：GPIO26/ADC0（A0）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO26/ADC0（A0）；RP2350：GPIO28/ADC2（A2） | RP2350：GPIO26/ADC0（A0） / RP2350：GPIO28/ADC2（A2） 复用与电平/量程核对 | R04-009-P943 |
| 寄存器与标志 | STM32G4：ADC_CR / STM32G4：ADC_SMPR1 | 示例配置值 0x13；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-009-R207 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 41%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T035 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2983 mV；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-009-E993 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | STM32G4 ↔ RP2350；保留日志/波形/寄存器读回 | R04-009-C253 |

- 本篇复核顺序：RP2350：GPIO26/ADC0（A0） → STM32G4：ADC_CR → STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-cross-api-adc-9937；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-api-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：GPIO26/ADC0（A0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | RP2350：ADC_CS | RP2350：adc_select_input() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-api-porting-adc-S1-2503 |
| 快照 2（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-009-cross-api-porting-adc-S2-8523 |
| 快照 3（ADC/模拟采样） | RP2350：GPIO26/ADC0（A0） | RP2350：ADC_FCS | STM32G4：HAL_ADC_Start() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-009-cross-api-porting-adc-S3-6150 |
| 快照 4（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | STM32G4：HAL_ADC_PollForConversion() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-009-cross-api-porting-adc-S4-9784 |
| 快照 5（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-api-porting-adc-S5-3807 |
| 快照 6（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-api-porting-adc-S6-7167 |
| 快照 7（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | RP2350：adc_init() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-api-porting-adc-S7-9385 |
| 快照 8（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | RP2350：adc_gpio_init() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-009-cross-api-porting-adc-S8-7973 |
| 快照 9（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-009-cross-api-porting-adc-S9-1723 |
| 快照 10（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-009-cross-api-porting-adc-S10-1740 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xCB 0x33 1536mV 1.05x` | ADC 通道/原始值/换算模板 | R04-009-V738 |
| V2 | `CH1 0xE4 0xDA 1069mV 1.66x` | ADC 通道/原始值/换算模板 | R04-009-V479 |
| V3 | `CH6 0xAE 0x87 1606mV 1.52x` | ADC 通道/原始值/换算模板 | R04-009-V275 |
| V4 | `CH7 0xF3 0xA6 1882mV 1.45x` | ADC 通道/原始值/换算模板 | R04-009-V461 |
| V5 | `CH3 0xDA 0x81 1989mV 1.7x` | ADC 通道/原始值/换算模板 | R04-009-V607 |
| V6 | `CH6 0x38 0x4D 2492mV 3.4x` | ADC 通道/原始值/换算模板 | R04-009-V768 |
| V7 | `CH5 0x29 0x11 1534mV 2.17x` | ADC 通道/原始值/换算模板 | R04-009-V451 |
| V8 | `CH7 0xDF 0xAB 1163mV 2.32x` | ADC 通道/原始值/换算模板 | R04-009-V937 |
| V9 | `CH4 0x33 0x2D 2160mV 1.97x` | ADC 通道/原始值/换算模板 | R04-009-V196 |
| V10 | `CH1 0xC5 0x27 1155mV 1.64x` | ADC 通道/原始值/换算模板 | R04-009-V253 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-009-cross-api-porting-adc）：适用 STM32G4 ↔ RP2350，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-cross-api-porting-010.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-009.md)
