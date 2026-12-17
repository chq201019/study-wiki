---
title: "跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ nRF52 · R04-005）"
description: "STM32F4 ↔ nRF52 错误码速查表：电机电流采样（定位与恢复）；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ nRF52 · R04-005）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-api-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F4 ↔ nRF52：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-api-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（定位与恢复）**：STM32F4 ↔ nRF52（适用 STM32F4 ↔ nRF52）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「电机电流采样（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-api-error-motor。
2. **电机电流采样（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）在 STM32CubeF4 v1.28.x 下排查「电机电流采样（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；入口错误：nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）。
3. **电机电流采样（定位与恢复）｜典型错误与触发条件**：nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；nRF52：H 桥发烫（无死区/续流或电机超流）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电机电流采样（定位与恢复）｜状态与寄存器定位**：设定前排查 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 nRF52：H 桥发烫（无死区/续流或电机超流） 的状态/错误标志；STM32F4：TIM1_CCMR1、STM32F4：TIM1_CCER 需回读；nRF52：系统复位/Brownout（电机启动电流拉低 VDD）。
5. **电机电流采样（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；栅极驱动器需外部供电、自举电容与死区按 MOSFET 参数整定。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电机电流采样（定位与恢复）｜时钟/分频/采样时间查验**：STM32F4：TIM1_CCR1 与 STM32F4：HAL_TIMEx_PWMN_Start() 相应的时钟源/分频/量程按数据手册重算；nRF52：系统复位/Brownout（电机启动电流拉低 VDD） 常由时钟误差、预分频或晶振负载电容引起。
7. **电机电流采样（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电机电流采样（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；PWM/定时输出：nRF52：PWM 无输出（引脚未设置或序列未加载）；电源/低功耗：nRF52：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常；电池/充电管理：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电机电流采样（定位与恢复）｜定位命令与日志**：west build -b &lt;board> -p always；west flash；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电机电流采样（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电机电流采样（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF52；SDK/芯片升级后重新复验 nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） 是否仍存在、STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 参数是否变化，并对比修改前后寄存器/波形。
12. **电机电流采样（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 通道/参考配置不匹配（电机电流采样（定位与恢复）） | 查 STM32F4：TIM1_CCMR1 与日志；west build -b &lt;board> -p always | 先查接线与电平；STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| nRF52：H 桥发烫（无死区/续流或电机超流） | 供电/去耦/地回流问题（电机电流采样（定位与恢复）） | 查 STM32F4：TIM1_CCER 与日志；west flash | 回读状态寄存器；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | 时钟/预分频/采样时间误差（电机电流采样（定位与恢复）） | 查 STM32F4：TIM1_CCR1 与日志；west --version | 重算时钟/分频；STM32F4：PA6/PA7（TIM3_CH1/2） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 标志未清/FIFO 溢出（电机电流采样（定位与恢复）） | 查 nRF52：PWM_ENABLE 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 清标志后重测；nRF52：VDD（1.7–3.6V 主电源） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 引脚复用/驱动配置错（电机电流采样（定位与恢复）） | 查 nRF52：PWM_MODE 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；nRF52：VDDH（nRF52840 高压模式最高 5.5V） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-005
 * 主题: 电机电流采样（定位与恢复） | 适用: STM32F4 ↔ nRF52 | 互补 PWM + 死区 + 刹车 */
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-005
 * 主题: 电机电流采样（定位与恢复） | 适用: STM32F4 ↔ nRF52 | PWM + 外置 H 桥 */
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

处理 STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）的「电机电流采样（定位与恢复）」时，把 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 作为入口、nRF52：H 桥发烫（无死区/续流或电机超流） 作为交叉排查项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 STM32F4 与 nRF52；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-api-error-motor）。

## 易错点与边界条件

- nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-005-cross-api-error-motor 观察项）。
- nRF52：H 桥发烫（无死区/续流或电机超流）（本篇 R04-005-cross-api-error-motor 观察项）。
- nRF52：系统复位/Brownout（电机启动电流拉低 VDD）（本页 R04-005-cross-api-error-motor 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-cross-api-error-motor）
- 版本边界：R04-005-cross-api-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF52；本表 R04-005-cross-api-error-motor 迁移前先复核「电机电流采样（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 nRF52：H 桥发烫（无死区/续流或电机超流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F4 ↔ nRF52）：围绕「电机电流采样（定位与恢复）」在 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并查验 `STM32F4：TIM1_CR1` 的读回值。
- 任务 B：以 nRF52：H 桥发烫（无死区/续流或电机超流） 作交叉排查，对照 `STM32F4：TIM1_CCMR1` 与 `nRF52：VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-api-error-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: 电机电流采样（定位与恢复） | 域: 电机/执行器 | 焦点: STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
west flash
west --version
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）；nRF52：VDD（1.7–3.6V 主电源） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / nRF52：H 桥发烫（无死区/续流或电机超流） 复用与电平/量程核对 | R04-005-P747 |
| 寄存器与标志 | nRF52：PWM_PRESCALER / STM32F4：TIM1_CR1 | 示例配置值 0x19；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-005-R423 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 44%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T972 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3053 mV；nRF52：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-005-E392 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F4 ↔ nRF52；保留日志/波形/寄存器读回 | R04-005-C645 |

- 本表查验顺序：STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） → nRF52：PWM_PRESCALER → nRF52：H 桥发烫（无死区/续流或电机超流） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-api-motor-7127；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-api-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | nRF52：nrfx_pwm_init() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-api-error-motor-S1-0312 |
| 快照 2（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | nRF52：nrfx_pwm_simple_playback() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-cross-api-error-motor-S2-8131 |
| 快照 3（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-api-error-motor-S3-1986 |
| 快照 4（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-api-error-motor-S4-7198 |
| 快照 5（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-api-error-motor-S5-3150 |
| 快照 6（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | STM32F4：HAL_TIMEx_PWMN_Start() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-005-cross-api-error-motor-S6-1701 |
| 快照 7（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-api-error-motor-S7-7790 |
| 快照 8（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-cross-api-error-motor-S8-7702 |
| 快照 9（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | nRF52：nrfx_pwm_init() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-api-error-motor-S9-9123 |
| 快照 10（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | nRF52：nrfx_pwm_simple_playback() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-api-error-motor-S10-9587 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15110Hz DUTY 13% I 2687mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-005-V572 |
| V2 | `PWM 628Hz DUTY 92% I 917mA 0x9C` | 电机 PWM/占空比/电流记录模板 | R04-005-V392 |
| V3 | `PWM 18887Hz DUTY 22% I 116mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-005-V096 |
| V4 | `PWM 12817Hz DUTY 41% I 606mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-005-V257 |
| V5 | `PWM 9416Hz DUTY 81% I 732mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-005-V742 |
| V6 | `PWM 17706Hz DUTY 7% I 450mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-005-V692 |
| V7 | `PWM 11932Hz DUTY 25% I 113mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-005-V477 |
| V8 | `PWM 5350Hz DUTY 28% I 2303mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-005-V001 |
| V9 | `PWM 3013Hz DUTY 48% I 2814mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-005-V717 |
| V10 | `PWM 15603Hz DUTY 19% I 984mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-005-V810 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-005-cross-api-error-motor）：适用 STM32F4 ↔ nRF52，主题「电机电流采样（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-api-error-006.md)
- [上一轮同类速查表 R03](./r03-cross-api-error-005.md)
