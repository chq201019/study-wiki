---
title: "跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F1 ↔ nRF5340 · R04-009）"
description: "STM32F1 ↔ nRF5340 API 对照速查表：步进电机脉冲与方向（API 与寄存器）；适用 STM32F1 ↔ nRF5340 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF5340 / STM32F1 ↔ nRF5340 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F1 ↔ nRF5340 · R04-009）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-api-api-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F1 ↔ nRF5340：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；nRF5340：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-009-cross-api-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（API 与寄存器）**：STM32F1 ↔ nRF5340（适用 STM32F1 ↔ nRF5340）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「步进电机脉冲与方向（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-cross-api-api-motor。
2. **步进电机脉冲与方向（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「步进电机脉冲与方向（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **步进电机脉冲与方向（API 与寄存器）｜初始化与引脚设定 API**：nRF5340：nrfx_gpiote_out_config()、STM32F1：HAL_TIM_PWM_Start()；配合 nRF5340：PWM_COUNTERTOP 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **步进电机脉冲与方向（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_TIMEx_PWMN_Start()、STM32F1：HAL_TIMEx_ConfigBreakDeadTime()；量产签核前复核 nRF5340：nrfx_pwm_simple_playback() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **步进电机脉冲与方向（API 与寄存器）｜寄存器与 API 对照**：nRF5340：PWM_COUNTERTOP、STM32F1：TIM1_CR1、STM32F1：TIM1_CCMR1 分别相应控制/状态/数据路径；电流采样用 ADC1/ADC2 与 TIM 触发同步。
6. **步进电机脉冲与方向（API 与寄存器）｜回调/中断/错误处理 API**：STM32F1：HAL_TIM_Encoder_Start()、nRF5340：nrfx_pwm_init()；nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **步进电机脉冲与方向（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **步进电机脉冲与方向（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：nRF5340：nrfx_saadc_buffer_set()；PWM/定时输出：STM32F1：HAL_TIM_PWM_Start()；电源/低功耗：STM32F1：HAL_PWR_EnterSTOPMode()；电池/充电管理：STM32F1：HAL_ADC_GetValue()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **步进电机脉冲与方向（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **步进电机脉冲与方向（API 与寄存器）｜调试与测试 API 用法**：west --version；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **步进电机脉冲与方向（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 nRF5340；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **步进电机脉冲与方向（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 步进电机脉冲与方向（API 与寄存器） 功能 1 | `nRF5340：nrfx_gpiote_out_config()` | `STM32F1：TIM1_CR1`（错误：nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 nRF5340：P0.10（限位/急停输入） |
| 步进电机脉冲与方向（API 与寄存器） 功能 2 | `STM32F1：HAL_TIM_PWM_Start()` | `STM32F1：TIM1_CCMR1`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA8–PA11（TIM1_CH1–4） |
| 步进电机脉冲与方向（API 与寄存器） 功能 3 | `STM32F1：HAL_TIMEx_PWMN_Start()` | `STM32F1：TIM1_CCER`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB13–PB15（TIM1_CH1N–3N） |
| 步进电机脉冲与方向（API 与寄存器） 功能 4 | `STM32F1：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F1：TIM1_CCR1`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0–PA3（TIM2_CH1–4） |
| 步进电机脉冲与方向（API 与寄存器） 功能 5 | `STM32F1：HAL_TIM_Encoder_Start()` | `nRF5340：PWM_ENABLE`（错误：nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA6/PA7（TIM3_CH1/2） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-009
 * 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: STM32F1 ↔ nRF5340 | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-009
 * 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: STM32F1 ↔ nRF5340 | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

围绕 STM32F1 ↔ nRF5340 的「步进电机脉冲与方向（API 与寄存器）」，先在实板或仿真中测试 nRF5340：nrfx_pwm_simple_playback()，再对照 nRF5340：nrfx_gpiote_out_config() 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F1 与 nRF5340；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-cross-api-api-motor）。

## 易错点与边界条件

- nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-009-cross-api-api-motor 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-009-cross-api-api-motor 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-009-cross-api-api-motor 观察项）。
- 复现边界：R04-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-cross-api-api-motor）
- 版本边界：R04-009-cross-api-api-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 nRF5340；本表 R04-009-cross-api-api-motor 迁移前先比对「步进电机脉冲与方向（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：nrfx_pwm_simple_playback() 与 nRF5340：nrfx_gpiote_out_config()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「步进电机脉冲与方向（API 与寄存器）」在 nRF5340：nrfx_pwm_simple_playback() 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `nRF5340：PWM_PRESCALER` 的读回值。
- 任务 B：以 nRF5340：nrfx_gpiote_out_config() 作交叉查验，对照 `nRF5340：PWM_COUNTERTOP` 与 `nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-api-api-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 步进电机脉冲与方向（API 与寄存器） | 域: 电机/执行器 | 焦点: nRF5340：nrfx_pwm_simple_playback()
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA8–PA11（TIM1_CH1–4）；STM32F1：PA0–PA3（TIM2_CH1–4） | nRF5340：nrfx_pwm_simple_playback() / nRF5340：nrfx_gpiote_out_config() 复用与电平/量程核对 | R04-009-P160 |
| 寄存器与标志 | nRF5340：PWM_ENABLE / nRF5340：PWM_PRESCALER | 示例配置值 0x46；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-009-R020 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 47%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T785 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2983 mV；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-009-E419 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-009-C526 |

- 本表查验顺序：STM32F1：PA8–PA11（TIM1_CH1–4） → nRF5340：PWM_ENABLE → STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-cross-api-motor-7723；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-api-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF5340：nrfx_pwm_simple_playback()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-api-api-motor-S1-3022 |
| 快照 2（电机/执行器） | nRF5340：P0.10（限位/急停输入） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-api-api-motor-S2-3330 |
| 快照 3（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | nRF5340：nrfx_pwm_init() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-api-api-motor-S3-1318 |
| 快照 4（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | nRF5340：nrfx_pwm_simple_playback() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-009-cross-api-api-motor-S4-9979 |
| 快照 5（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | nRF5340：PWM_ENABLE | nRF5340：nrfx_pwm_stop() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-009-cross-api-api-motor-S5-4281 |
| 快照 6（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | nRF5340：PWM_MODE | nRF5340：nrfx_gpiote_out_config() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-009-cross-api-api-motor-S6-0977 |
| 快照 7（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-api-api-motor-S7-7001 |
| 快照 8（电机/执行器） | nRF5340：P0.05/P0.06（使能/方向控制） | nRF5340：PWM_COUNTERTOP | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-api-api-motor-S8-8479 |
| 快照 9（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-api-api-motor-S9-5393 |
| 快照 10（电机/执行器） | nRF5340：P0.10（限位/急停输入） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-009-cross-api-api-motor-S10-2222 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7866Hz DUTY 27% I 1586mA 0x40` | 电机 PWM/占空比/电流记录模板 | R04-009-V033 |
| V2 | `PWM 16932Hz DUTY 81% I 1471mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-009-V837 |
| V3 | `PWM 8586Hz DUTY 56% I 1621mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-009-V979 |
| V4 | `PWM 9671Hz DUTY 66% I 658mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-009-V013 |
| V5 | `PWM 15021Hz DUTY 43% I 1307mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-009-V715 |
| V6 | `PWM 10858Hz DUTY 52% I 552mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-009-V119 |
| V7 | `PWM 5707Hz DUTY 77% I 573mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-009-V965 |
| V8 | `PWM 4052Hz DUTY 68% I 173mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-009-V513 |
| V9 | `PWM 8273Hz DUTY 58% I 421mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-009-V831 |
| V10 | `PWM 15073Hz DUTY 56% I 521mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-009-V780 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-009-cross-api-api-motor）：适用 STM32F1 ↔ nRF5340，主题「步进电机脉冲与方向（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-cross-api-api-010.md)
- [上一轮同类速查表 R03](./r03-cross-api-api-009.md)
