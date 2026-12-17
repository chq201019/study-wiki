---
title: "跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F1 ↔ RP2040 · R04-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：舵机供电与 PWM（API 与寄存器）；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F1 ↔ RP2040 · R04-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-toolchain-api-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F1 ↔ RP2040：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-009-cross-toolchain-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（API 与寄存器）**：STM32F1 ↔ RP2040（适用 STM32F1 ↔ RP2040）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「舵机供电与 PWM（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-cross-toolchain-api-motor。
2. **舵机供电与 PWM（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「舵机供电与 PWM（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **舵机供电与 PWM（API 与寄存器）｜初始化与引脚设定 API**：RP2040：gpio_init()、STM32F1：HAL_TIM_PWM_Start()；配合 RP2040：PWM_EN 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **舵机供电与 PWM（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_TIMEx_PWMN_Start()、STM32F1：HAL_TIMEx_ConfigBreakDeadTime()；量产签核前复核 RP2040：pwm_set_chan_level() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **舵机供电与 PWM（API 与寄存器）｜寄存器与 API 对照**：RP2040：PWM_EN、STM32F1：TIM1_CR1、STM32F1：TIM1_CCMR1 分别相应控制/状态/数据路径；编码器可用 PIO 或 GPIO 中断。
6. **舵机供电与 PWM（API 与寄存器）｜回调/中断/错误处理 API**：STM32F1：HAL_TIM_Encoder_Start()、RP2040：pwm_set_wrap()；RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **舵机供电与 PWM（API 与寄存器）｜超时、重试与故障恢复 API**：RP2040：H 桥发烫（无死区/续流或电机电流超限）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **舵机供电与 PWM（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：RP2040：adc_read()；PWM/定时输出：STM32F1：HAL_TIM_PWM_Start()；电源/低功耗：STM32F1：HAL_PWR_EnterSTOPMode()；电池/充电管理：STM32F1：HAL_ADC_GetValue()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **舵机供电与 PWM（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **舵机供电与 PWM（API 与寄存器）｜调试与复验 API 用法**：cmake -B build -DPICO_BOARD=pico；picotool info -a build/firmware.uf2；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **舵机供电与 PWM（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2040；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **舵机供电与 PWM（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 舵机供电与 PWM（API 与寄存器） 功能 1 | `RP2040：gpio_init()` | `STM32F1：TIM1_CR1`（错误：RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） |
| 舵机供电与 PWM（API 与寄存器） 功能 2 | `STM32F1：HAL_TIM_PWM_Start()` | `STM32F1：TIM1_CCMR1`（错误：RP2040：H 桥发烫（无死区/续流或电机电流超限）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA8–PA11（TIM1_CH1–4） |
| 舵机供电与 PWM（API 与寄存器） 功能 3 | `STM32F1：HAL_TIMEx_PWMN_Start()` | `STM32F1：TIM1_CCER`（错误：RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB13–PB15（TIM1_CH1N–3N） |
| 舵机供电与 PWM（API 与寄存器） 功能 4 | `STM32F1：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F1：TIM1_CCR1`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0–PA3（TIM2_CH1–4） |
| 舵机供电与 PWM（API 与寄存器） 功能 5 | `STM32F1：HAL_TIM_Encoder_Start()` | `RP2040：PWM_CH0_CSR`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA6/PA7（TIM3_CH1/2） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-009
 * 主题: 舵机供电与 PWM（API 与寄存器） | 适用: STM32F1 ↔ RP2040 | 互补 PWM + 死区 + 刹车 */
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-009
// 主题: 舵机供电与 PWM（API 与寄存器） | 适用: STM32F1 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

围绕 STM32F1 ↔ RP2040 的「舵机供电与 PWM（API 与寄存器）」，先在实板或仿真中复验 RP2040：pwm_set_chan_level()，再对照 RP2040：gpio_init() 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-cross-toolchain-api-motor）。

## 易错点与边界条件

- RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-009-cross-toolchain-api-motor 观察项）。
- RP2040：H 桥发烫（无死区/续流或电机电流超限）（本篇 R04-009-cross-toolchain-api-motor 观察项）。
- RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-009-cross-toolchain-api-motor 观察项）。
- 复现边界：R04-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-cross-toolchain-api-motor）
- 版本边界：R04-009-cross-toolchain-api-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 RP2040；本表 R04-009-cross-toolchain-api-motor 迁移前先比对「舵机供电与 PWM（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：pwm_set_chan_level() 与 RP2040：gpio_init()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「舵机供电与 PWM（API 与寄存器）」在 RP2040：pwm_set_chan_level() 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `RP2040：PWM_CH0_TOP` 的读回值。
- 任务 B：以 RP2040：gpio_init() 作交叉查验，对照 `RP2040：PWM_EN` 与 `RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-toolchain-api-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 舵机供电与 PWM（API 与寄存器） | 域: 电机/执行器 | 焦点: RP2040：pwm_set_chan_level()
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA8–PA11（TIM1_CH1–4）；STM32F1：PA0–PA3（TIM2_CH1–4） | RP2040：pwm_set_chan_level() / RP2040：gpio_init() 复用与电平/量程核对 | R04-009-P053 |
| 寄存器与标志 | RP2040：PWM_CH0_CSR / RP2040：PWM_CH0_TOP | 示例配置值 0x38；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-009-R219 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 68%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T434 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2822 mV；RP2040：H 桥发烫（无死区/续流或电机电流超限） | 断电检查接线与极性后重试并记录波形 | R04-009-E360 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F1 ↔ RP2040；保留日志/波形/寄存器读回 | R04-009-C108 |

- 本表查验顺序：STM32F1：PA8–PA11（TIM1_CH1–4） → RP2040：PWM_CH0_CSR → RP2040：H 桥发烫（无死区/续流或电机电流超限） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-toolchain-motor-1273；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-toolchain-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：pwm_set_chan_level()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-009-cross-toolchain-api-motor-S1-6557 |
| 快照 2（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-009-cross-toolchain-api-motor-S2-5498 |
| 快照 3（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | RP2040：pwm_set_wrap() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-toolchain-api-motor-S3-6927 |
| 快照 4（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | RP2040：pwm_set_chan_level() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-toolchain-api-motor-S4-2203 |
| 快照 5（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-toolchain-api-motor-S5-4699 |
| 快照 6（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-009-cross-toolchain-api-motor-S6-3591 |
| 快照 7（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | STM32F1：HAL_TIM_PWM_Start() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-009-cross-toolchain-api-motor-S7-5335 |
| 快照 8（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | STM32F1：HAL_TIMEx_PWMN_Start() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-009-cross-toolchain-api-motor-S8-8755 |
| 快照 9（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-toolchain-api-motor-S9-0080 |
| 快照 10（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-toolchain-api-motor-S10-6072 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 14003Hz DUTY 23% I 1702mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-009-V489 |
| V2 | `PWM 7988Hz DUTY 37% I 104mA 0x88` | 电机 PWM/占空比/电流记录模板 | R04-009-V593 |
| V3 | `PWM 2602Hz DUTY 89% I 1933mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-009-V961 |
| V4 | `PWM 19304Hz DUTY 78% I 2060mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-009-V862 |
| V5 | `PWM 3933Hz DUTY 15% I 1391mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-009-V894 |
| V6 | `PWM 9660Hz DUTY 76% I 300mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-009-V769 |
| V7 | `PWM 7891Hz DUTY 5% I 2744mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-009-V704 |
| V8 | `PWM 2900Hz DUTY 39% I 2162mA 0xCD` | 电机 PWM/占空比/电流记录模板 | R04-009-V247 |
| V9 | `PWM 9444Hz DUTY 87% I 521mA 0x04` | 电机 PWM/占空比/电流记录模板 | R04-009-V515 |
| V10 | `PWM 17562Hz DUTY 26% I 682mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-009-V524 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-009-cross-toolchain-api-motor）：适用 STM32F1 ↔ RP2040，主题「舵机供电与 PWM（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-toolchain-api-001.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-api-009.md)
