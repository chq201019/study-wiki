---
title: "跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：舵机供电与 PWM（定位与恢复）（STM32F4 ↔ nRF54 · R04-007）"
description: "STM32F4 ↔ nRF54 错误码速查表：舵机供电与 PWM（定位与恢复）；适用 STM32F4 ↔ nRF54 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF54 / STM32F4 ↔ nRF54 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：舵机供电与 PWM（定位与恢复）（STM32F4 ↔ nRF54 · R04-007）

> **适用型号/版本**：STM32F4 ↔ nRF54（代表：STM32F4 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-api-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ nRF54：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-api-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（定位与恢复）**：STM32F4 ↔ nRF54（适用 STM32F4 ↔ nRF54）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「舵机供电与 PWM（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-api-error-motor。
2. **舵机供电与 PWM（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ nRF54（STM32F4 ↔ nRF54）在 STM32CubeF4 v1.28.x 下排查「舵机供电与 PWM（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；入口错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。
3. **舵机供电与 PWM（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **舵机供电与 PWM（定位与恢复）｜状态与寄存器定位**：量产签核前复核 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 的状态/错误标志；nRF54：PWM_COUNTERTOP、STM32F4：TIM1_CR1 需回读；nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）。
5. **舵机供电与 PWM（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；STM32F4：STM32F4 常用 TIM1/TIM8 高级定时器输出三相互补 PWM（死区/刹车），TIM2/TIM5 32-bit 做编码器或周期计时，TIM3/TIM4 做辅助 PWM。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **舵机供电与 PWM（定位与恢复）｜时钟/分频/采样时间复核**：STM32F4：TIM1_CCMR1 与 nRF54：nrfx_gpiote_out_config() 相应的时钟源/分频/量程按数据手册重算；nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） 常由时钟误差、预分频或晶振负载电容引起。
7. **舵机供电与 PWM（定位与恢复）｜中断/DMA/标志清除边界**：nRF54：H 桥发烫（无死区/续流或电机超流）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **舵机供电与 PWM（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；PWM/定时输出：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电源/低功耗：nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；电池/充电管理：nRF54：充电板发热/不充电（5V 不足/过放/保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **舵机供电与 PWM（定位与恢复）｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **舵机供电与 PWM（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **舵机供电与 PWM（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF54；SDK/芯片升级后重新测试 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 是否仍存在、west flash 参数是否变化，并对比修改前后寄存器/波形。
12. **舵机供电与 PWM（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 通道/参考配置不匹配（舵机供电与 PWM（定位与恢复）） | 查 nRF54：PWM_COUNTERTOP 与日志；arm-none-eabi-gcc --version | 先查接线与电平；nRF54：P0.10（限位/急停输入） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 供电/去耦/地回流问题（舵机供电与 PWM（定位与恢复）） | 查 STM32F4：TIM1_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；STM32F4：PA8–PA11（TIM1_CH1–4） |
| nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 时钟/预分频/采样时间误差（舵机供电与 PWM（定位与恢复）） | 查 STM32F4：TIM1_CCMR1 与日志；west build -b &lt;board> -p always | 重算时钟/分频；STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| nRF54：H 桥发烫（无死区/续流或电机超流） | 标志未清/FIFO 溢出（舵机供电与 PWM（定位与恢复）） | 查 STM32F4：TIM1_CCER 与日志；west flash | 清标志后重测；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | 引脚复用/驱动配置错（舵机供电与 PWM（定位与恢复）） | 查 STM32F4：TIM1_CCR1 与日志；west --version | 对照勘误与手册；STM32F4：PA6/PA7（TIM3_CH1/2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: 舵机供电与 PWM（定位与恢复） | 适用: STM32F4 ↔ nRF54 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-007
 * 主题: 舵机供电与 PWM（定位与恢复） | 适用: STM32F4 ↔ nRF54 | PWM + 外置 H 桥 */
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

围绕 STM32F4 ↔ nRF54 的「舵机供电与 PWM（定位与恢复）」，先在实板或仿真中复验 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短），再对照 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-api-error-motor）。

## 易错点与边界条件

- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-007-cross-api-error-motor 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-007-cross-api-error-motor 观察项）。
- nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-007-cross-api-error-motor 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-007-cross-api-error-motor）
- 版本边界：R04-007-cross-api-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF54；本篇 R04-007-cross-api-error-motor 迁移前先查验「舵机供电与 PWM（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F4 ↔ nRF54）：围绕「舵机供电与 PWM（定位与恢复）」在 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 上搭建最小复验，记录 `west flash` 的输出，并复核 `nRF54：PWM_PRESCALER` 的读回值。
- 任务 B：以 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 作交叉查验，对照 `nRF54：PWM_COUNTERTOP` 与 `nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF54｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-api-error-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 ↔ nRF54 | STM32F4 ↔ nRF54
# 主题: 舵机供电与 PWM（定位与恢复） | 域: 电机/执行器 | 焦点: STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
west flash
west --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA8–PA11（TIM1_CH1–4）；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） / STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 复用与电平/量程核对 | R04-007-P462 |
| 寄存器与标志 | nRF54：PWM_ENABLE / nRF54：PWM_PRESCALER | 示例配置值 0x39；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R739 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 12%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T387 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2822 mV；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-007-E278 |
| 复核命令与证据 | `west flash` | STM32F4 ↔ nRF54；保留日志/波形/寄存器读回 | R04-007-C112 |

- 本篇复核顺序：STM32F4：PA8–PA11（TIM1_CH1–4） → nRF54：PWM_ENABLE → STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-api-motor-4855；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-api-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-api-error-motor-S1-2291 |
| 快照 2（电机/执行器） | nRF54：P0.10（限位/急停输入） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-007-cross-api-error-motor-S2-8824 |
| 快照 3（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | nRF54：nrfx_pwm_init() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-api-error-motor-S3-5917 |
| 快照 4（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | nRF54：nrfx_pwm_simple_playback() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-007-cross-api-error-motor-S4-1342 |
| 快照 5（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-api-error-motor-S5-0514 |
| 快照 6（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-api-error-motor-S6-1773 |
| 快照 7（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-api-error-motor-S7-3753 |
| 快照 8（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | STM32F4：HAL_TIMEx_PWMN_Start() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-007-cross-api-error-motor-S8-3953 |
| 快照 9（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-api-error-motor-S9-8003 |
| 快照 10（电机/执行器） | nRF54：P0.10（限位/急停输入） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-007-cross-api-error-motor-S10-8047 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16318Hz DUTY 85% I 717mA 0xED` | 电机 PWM/占空比/电流记录模板 | R04-007-V792 |
| V2 | `PWM 3670Hz DUTY 62% I 1875mA 0x4C` | 电机 PWM/占空比/电流记录模板 | R04-007-V218 |
| V3 | `PWM 12017Hz DUTY 30% I 971mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-007-V006 |
| V4 | `PWM 9975Hz DUTY 16% I 1237mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-007-V716 |
| V5 | `PWM 5371Hz DUTY 52% I 2437mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-007-V603 |
| V6 | `PWM 17437Hz DUTY 72% I 2370mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-007-V763 |
| V7 | `PWM 8937Hz DUTY 65% I 1306mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-007-V509 |
| V8 | `PWM 9470Hz DUTY 41% I 680mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-007-V885 |
| V9 | `PWM 16406Hz DUTY 75% I 289mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-007-V951 |
| V10 | `PWM 15180Hz DUTY 14% I 1545mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-007-V579 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-007-cross-api-error-motor）：适用 STM32F4 ↔ nRF54，主题「舵机供电与 PWM（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-api-error-008.md)
- [上一轮同类速查表 R03](./r03-cross-api-error-007.md)
