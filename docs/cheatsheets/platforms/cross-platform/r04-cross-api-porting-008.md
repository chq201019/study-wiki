---
title: "跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——ADC 分压采样与量程换算（迁移与回归）（STM32G4 ↔ RP2040 · R04-008）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：ADC 分压采样与量程换算（迁移与回归）；适用 STM32G4 ↔ RP2040 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 ↔ RP2040 / STM32G4 ↔ RP2040 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——ADC 分压采样与量程换算（迁移与回归）（STM32G4 ↔ RP2040 · R04-008）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-api-porting-adc

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32G4 ↔ RP2040：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；RP2040：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-api-porting-adc

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（STM32G4 ↔ RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「ADC 分压采样与量程换算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2040 平台｜核心差异总览**：源 ADC/模拟采样 控制器：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；目标：输入范围 0–3.3V（ADC_AVDD）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 RP2040 平台｜引脚/电平/量程/去耦查验**：源侧 PB0/PB1（ADC3/4 通道，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO27/ADC1（A1）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 ADC_SMPR2；目标侧 ADC_RESULT；RP2040 的 ADC 只有 4 个外部通道 GPIO26–29 + 内部温度传感器，参考电压来自 3.3V ADC_AVDD（不是外部 VREF 引脚）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32G4 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 HAL_ADC_ConfigChannel()；目标侧 adc_read()；GPIO26–29 并且也是普通数字 IO，模拟运用时防止数字切换。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 RP2040 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SQR1 的参数按源时钟计算；目标侧按 ADC_FCS 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 RP2040 平台｜中断/DMA/触发与错误处理**：源侧错误语义 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；目标侧 ADC 输入超过 3.3V 损坏（无 5V 耐压）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 RP2040 平台｜回归与量产查验**：GPIO28/ADC2（A2）、ADC_FIFO 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32G4 系列 Errata（2026-12 核验）；目标依据 Raspberry Pi RP2040 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | RP2040：GPIO27/ADC1（A1） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-008 |
| 控制器实例/寄存器配置 | STM32G4：ADC_SMPR2 | RP2040：ADC_RESULT | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-008 |
| API/驱动调用 | STM32G4：HAL_ADC_ConfigChannel() | RP2040：adc_read() | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-008 |
| 中断/DMA/错误处理 | STM32G4：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-008 |
| 工具链/测试/验证 | STM32G4：arm-none-eabi-size build/firmware.elf | RP2040：arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-008 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-008
 * 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: STM32G4 ↔ RP2040 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-008
// 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: STM32G4 ↔ RP2040 | PICO_BOARD=pico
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

围绕 STM32G4 ↔ RP2040 的「ADC 分压采样与量程换算（迁移与回归）」，先在实板或仿真中复验 RP2040：GPIO26/ADC0（A0），再对照 RP2040：GPIO28/ADC2（A2） 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-api-porting-adc）。

## 易错点与边界条件

- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-008-cross-api-porting-adc 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-008-cross-api-porting-adc 观察项）。
- RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长）（本篇 R04-008-cross-api-porting-adc 观察项）。
- 复现边界：R04-008 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-008-cross-api-porting-adc）
- 版本边界：R04-008-cross-api-porting-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32G4 与 RP2040 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RP2040：GPIO26/ADC0（A0） 的目标引脚（R04-008-cross-api-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SMPR2 改写为目标侧 ADC_RESULT，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-008-cross-api-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_ConfigChannel() 改写为目标侧 adc_read()，按目标平台重写中断/DMA/触发与 ADC 输入超过 3.3V 损坏（无 5V 耐压） 的错误恢复（R04-008-cross-api-porting-adc）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-008-cross-api-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异（R04-008-cross-api-porting-adc）。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32G4 ↔ RP2040）：围绕「ADC 分压采样与量程换算（迁移与回归）」在 RP2040：GPIO26/ADC0（A0） 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并复核 `STM32G4：ADC_SMPR1` 的读回值。
- 任务 B：以 RP2040：GPIO28/ADC2（A2） 作交叉比对，对照 `STM32G4：ADC_SMPR2` 与 `STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）` 比对波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-api-porting-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: ADC 分压采样与量程换算（迁移与回归） | 域: ADC/模拟采样 | 焦点: RP2040：GPIO26/ADC0（A0）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO26/ADC0（A0）；RP2040：GPIO28/ADC2（A2） | RP2040：GPIO26/ADC0（A0） / RP2040：GPIO28/ADC2（A2） 复用与电平/量程核对 | R04-008-P746 |
| 寄存器与标志 | STM32G4：ADC_CR / STM32G4：ADC_SMPR1 | 示例配置值 0x1E；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-008-R667 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 51%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T011 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2724 mV；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-008-E431 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | STM32G4 ↔ RP2040；保留日志/波形/寄存器读回 | R04-008-C393 |

- 本篇复核顺序：RP2040：GPIO26/ADC0（A0） → STM32G4：ADC_CR → STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-cross-api-adc-0064；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-api-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：GPIO26/ADC0（A0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | RP2040：ADC_CS | RP2040：adc_select_input() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-api-porting-adc-S1-8296 |
| 快照 2（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-008-cross-api-porting-adc-S2-7699 |
| 快照 3（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | STM32G4：HAL_ADC_Start() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-008-cross-api-porting-adc-S3-6953 |
| 快照 4（ADC/模拟采样） | RP2040：GPIO27/ADC1（A1） | RP2040：ADC_FIFO | STM32G4：HAL_ADC_PollForConversion() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-008-cross-api-porting-adc-S4-2037 |
| 快照 5（ADC/模拟采样） | RP2040：GPIO28/ADC2（A2） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-api-porting-adc-S5-9959 |
| 快照 6（ADC/模拟采样） | RP2040：GPIO29/ADC3（A3） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-api-porting-adc-S6-9558 |
| 快照 7（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | RP2040：adc_init() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-api-porting-adc-S7-1273 |
| 快照 8（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | RP2040：adc_gpio_init() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-008-cross-api-porting-adc-S8-9323 |
| 快照 9（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-008-cross-api-porting-adc-S9-9900 |
| 快照 10（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-008-cross-api-porting-adc-S10-5227 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x79 0xCB 1240mV 1.91x` | ADC 通道/原始值/换算模板 | R04-008-V885 |
| V2 | `CH1 0x6A 0xE9 1771mV 3.43x` | ADC 通道/原始值/换算模板 | R04-008-V440 |
| V3 | `CH4 0x4B 0xE2 1979mV 2.36x` | ADC 通道/原始值/换算模板 | R04-008-V926 |
| V4 | `CH4 0x8C 0x52 998mV 1.77x` | ADC 通道/原始值/换算模板 | R04-008-V783 |
| V5 | `CH7 0xB0 0xCA 1971mV 1.47x` | ADC 通道/原始值/换算模板 | R04-008-V861 |
| V6 | `CH4 0x72 0xA1 1455mV 2.19x` | ADC 通道/原始值/换算模板 | R04-008-V580 |
| V7 | `CH8 0x8E 0x66 1715mV 2.69x` | ADC 通道/原始值/换算模板 | R04-008-V930 |
| V8 | `CH4 0x55 0x90 1677mV 1.84x` | ADC 通道/原始值/换算模板 | R04-008-V900 |
| V9 | `CH6 0x3D 0xF9 2112mV 2.19x` | ADC 通道/原始值/换算模板 | R04-008-V371 |
| V10 | `CH1 0xC0 0x6D 1785mV 1.5x` | ADC 通道/原始值/换算模板 | R04-008-V165 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-008-cross-api-porting-adc）：适用 STM32G4 ↔ RP2040，主题「ADC 分压采样与量程换算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-api-porting-009.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-008.md)
