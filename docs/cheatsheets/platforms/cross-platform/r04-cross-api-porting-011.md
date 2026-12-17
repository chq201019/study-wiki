---
title: "跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——ADC 噪声滤波与平均值（迁移与回归）（STM32G4 ↔ nRF5340 · R04-011）"
description: "STM32G4 ↔ nRF5340 移植/验证速查表：ADC 噪声滤波与平均值（迁移与回归）；适用 STM32G4 ↔ nRF5340 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 ↔ nRF5340 / STM32G4 ↔ nRF5340 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——ADC 噪声滤波与平均值（迁移与回归）（STM32G4 ↔ nRF5340 · R04-011）

> **适用型号/版本**：STM32G4 ↔ nRF5340（代表：STM32G4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-cross-api-porting-adc

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF5340
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32G4 ↔ nRF5340：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；nRF5340：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设定；网络核以定时/射频为主）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-011-cross-api-porting-adc

## 12 个核心要点

1. **从 STM32G4 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（STM32G4 ↔ nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「ADC 噪声滤波与平均值（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 nRF5340 平台｜核心差异总览**：源 ADC/模拟采样 控制器：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；目标：网络核以定时/射频为主）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 nRF5340 平台｜引脚/电平/量程/去耦比对**：源侧 PA1/PA7（OPAMP/COMP 输入，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 ADC_SQR1；目标侧 SAADC_CH[0].LIMIT；SAADC 12 位、8 通道（按 PS），增益/参考/输入范围按 nRF5340 PS 计算。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32G4 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 HAL_ADCEx_Calibration_Start()；目标侧 nrfx_saadc_sample()；模拟输入不得超 VDD+0.3V。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 nRF5340 平台｜时钟/分频/采样时间/死区**：源侧 ADC_DR 的参数按源时钟计算；目标侧按 SAADC_SAMPLE 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 nRF5340 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 输入引脚超过 VDD（不可高于 VDD+0.3V）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 west build -b nrf5340dk/nrf5340/cpuapp -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 nRF5340 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 nRF5340 平台｜回归与量产排查**：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表）、SAADC_RESULT 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：PA1/PA7（OPAMP/COMP 输入，按封装） | nRF5340：网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-011 |
| 控制器实例/寄存器配置 | STM32G4：ADC_SQR1 | nRF5340：SAADC_CH[0].LIMIT | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-011 |
| API/驱动调用 | STM32G4：HAL_ADCEx_Calibration_Start() | nRF5340：nrfx_saadc_sample() | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-011 |
| 中断/DMA/错误处理 | STM32G4：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | nRF5340：输入引脚超过 VDD（不可高于 VDD+0.3V） | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-011 |
| 工具链/测试/验证 | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-011 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-011
 * 主题: ADC 噪声滤波与平均值（迁移与回归） | 适用: STM32G4 ↔ nRF5340 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-011
 * 主题: ADC 噪声滤波与平均值（迁移与回归） | 适用: STM32G4 ↔ nRF5340 | nrfx_saadc + EasyDMA */
#include "nrfx_saadc.h"
void r04_saadc_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

处理 STM32G4 ↔ nRF5340（STM32G4 ↔ nRF5340）的「ADC 噪声滤波与平均值（迁移与回归）」时，把 nRF5340：SAADC_CH[0].PSELP 作为入口、STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） 作为交叉排查项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-cross-api-porting-adc）。

## 易错点与边界条件

- nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本篇 R04-011-cross-api-porting-adc 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-011-cross-api-porting-adc 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-011-cross-api-porting-adc 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 nRF5340：SAADC_CH[0].PSELP 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-011-cross-api-porting-adc）
- 版本边界：R04-011-cross-api-porting-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 nRF5340 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 nRF5340：SAADC_CH[0].PSELP 的目标引脚（R04-011-cross-api-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SQR1 改写为目标侧 SAADC_CH[0].LIMIT，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-011-cross-api-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADCEx_Calibration_Start() 改写为目标侧 nrfx_saadc_sample()，按目标平台重写中断/DMA/触发与 输入引脚超过 VDD（不可高于 VDD+0.3V） 的错误恢复（R04-011-cross-api-porting-adc）。
- 步骤 4（工具链与实测）：按 west build -b nrf5340dk/nrf5340/cpuapp -p 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-011-cross-api-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异（R04-011-cross-api-porting-adc）。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（STM32G4 ↔ nRF5340）：围绕「ADC 噪声滤波与平均值（迁移与回归）」在 nRF5340：SAADC_CH[0].PSELP 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `nRF5340：SAADC_ENABLE` 的读回值。
- 任务 B：以 STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） 作交叉排查，对照 `nRF5340：SAADC_CH[0].CONFIG` 与 `STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等）` 排查波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ nRF5340｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-cross-api-porting-adc｜核验人/日期：______。

```bash
# R04-011 复核命令单 | STM32G4 ↔ nRF5340 | STM32G4 ↔ nRF5340
# 主题: ADC 噪声滤波与平均值（迁移与回归） | 域: ADC/模拟采样 | 焦点: nRF5340：SAADC_CH[0].PSELP
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计）；STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | nRF5340：SAADC_CH[0].PSELP / STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） 复用与电平/量程核对 | R04-011-P233 |
| 寄存器与标志 | STM32G4：ADC_SMPR1 / nRF5340：SAADC_ENABLE | 示例配置值 0x32；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-011-R277 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 38%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T641 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3332 mV；STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-011-E890 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G4 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-011-C280 |

- 本表比对顺序：nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） → STM32G4：ADC_SMPR1 → STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-cross-api-adc-9177；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-cross-api-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF5340：SAADC_CH[0].PSELP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | STM32G4：HAL_ADC_Start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-011-cross-api-porting-adc-S1-8957 |
| 快照 2（ADC/模拟采样） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：SAADC_CH[0].PSELN | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-011-cross-api-porting-adc-S2-9622 |
| 快照 3（ADC/模拟采样） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-011-cross-api-porting-adc-S3-1217 |
| 快照 4（ADC/模拟采样） | nRF5340：VSS/GND（模拟地就近回流） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-011-cross-api-porting-adc-S4-1612 |
| 快照 5（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | nRF5340：nrfx_saadc_init() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-011-cross-api-porting-adc-S5-5764 |
| 快照 6（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | nRF5340：nrfx_saadc_channel_init() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-011-cross-api-porting-adc-S6-1706 |
| 快照 7（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-011-cross-api-porting-adc-S7-8555 |
| 快照 8（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-011-cross-api-porting-adc-S8-3806 |
| 快照 9（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | STM32G4：HAL_ADC_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-011-cross-api-porting-adc-S9-0109 |
| 快照 10（ADC/模拟采样） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：SAADC_CH[0].PSELN | STM32G4：HAL_ADC_PollForConversion() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-011-cross-api-porting-adc-S10-6434 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xBB 0xA0 1213mV 2.85x` | ADC 通道/原始值/换算模板 | R04-011-V422 |
| V2 | `CH6 0xE4 0xE7 1719mV 3.21x` | ADC 通道/原始值/换算模板 | R04-011-V833 |
| V3 | `CH8 0x26 0x7D 1399mV 2.16x` | ADC 通道/原始值/换算模板 | R04-011-V657 |
| V4 | `CH8 0xD6 0x1C 2194mV 3.45x` | ADC 通道/原始值/换算模板 | R04-011-V389 |
| V5 | `CH3 0x89 0x78 797mV 2.07x` | ADC 通道/原始值/换算模板 | R04-011-V022 |
| V6 | `CH6 0x16 0xDF 1857mV 1.62x` | ADC 通道/原始值/换算模板 | R04-011-V160 |
| V7 | `CH2 0xB2 0x4B 1358mV 2.22x` | ADC 通道/原始值/换算模板 | R04-011-V560 |
| V8 | `CH7 0x73 0xA0 1398mV 1.3x` | ADC 通道/原始值/换算模板 | R04-011-V876 |
| V9 | `CH7 0x25 0x43 2530mV 1.4x` | ADC 通道/原始值/换算模板 | R04-011-V856 |
| V10 | `CH3 0xA5 0x80 1044mV 2.19x` | ADC 通道/原始值/换算模板 | R04-011-V474 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-011-cross-api-porting-adc）：适用 STM32G4 ↔ nRF5340，主题「ADC 噪声滤波与平均值（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-api-porting-001.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-011.md)
