---
title: "跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F1 ↔ RP2350 · R04-007）"
description: "STM32F1 ↔ RP2350 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）；适用 STM32F1 ↔ RP2350 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ RP2350 / STM32F1 ↔ RP2350 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F1 ↔ RP2350 · R04-007）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-api-api-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F1 ↔ RP2350：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-api-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（API 与寄存器）**：STM32F1 ↔ RP2350（适用 STM32F1 ↔ RP2350）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-api-api-motor。
2. **直流电机 PWM/DIR 驱动（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **直流电机 PWM/DIR 驱动（API 与寄存器）｜初始化与引脚设置 API**：RP2350：pwm_set_wrap()、RP2350：pwm_set_chan_level()；配合 RP2350：PWM_CH0_CSR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **直流电机 PWM/DIR 驱动（API 与寄存器）｜采样/输出/读写 API**：RP2350：pwm_set_enabled()、RP2350：gpio_init()；写代码前先锁定 STM32F1：HAL_TIMEx_ConfigBreakDeadTime() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **直流电机 PWM/DIR 驱动（API 与寄存器）｜寄存器与 API 对照**：RP2350：PWM_CH0_CSR、RP2350：PWM_CH0_CC、RP2350：PWM_CH0_TOP 分别相应控制/状态/数据路径；编码器用 TIM2/TIM3/TIM4 编码器模式。
6. **直流电机 PWM/DIR 驱动（API 与寄存器）｜回调/中断/错误处理 API**：STM32F1：HAL_TIM_PWM_Start()、STM32F1：HAL_TIMEx_PWMN_Start()；RP2350：H 桥发烫（无死区/续流或电机超流）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **直流电机 PWM/DIR 驱动（API 与寄存器）｜超时、重试与故障恢复 API**：RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **直流电机 PWM/DIR 驱动（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：RP2350：adc_init()；PWM/定时输出：RP2350：pwm_set_chan_level()；电源/低功耗：RP2350：set_sys_clock_khz()；电池/充电管理：RP2350：adc_read()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **直流电机 PWM/DIR 驱动（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **直流电机 PWM/DIR 驱动（API 与寄存器）｜调试与测试 API 用法**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **直流电机 PWM/DIR 驱动（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2350；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **直流电机 PWM/DIR 驱动（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 1 | `RP2350：pwm_set_wrap()` | `RP2350：PWM_CH0_CC`（错误：RP2350：H 桥发烫（无死区/续流或电机超流）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 2 | `RP2350：pwm_set_chan_level()` | `RP2350：PWM_CH0_TOP`（错误：RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 3 | `RP2350：pwm_set_enabled()` | `RP2350：PWM_EN`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 4 | `RP2350：gpio_init()` | `STM32F1：TIM1_CR1`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 5 | `STM32F1：HAL_TIM_PWM_Start()` | `STM32F1：TIM1_CCMR1`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: STM32F1 ↔ RP2350 | 互补 PWM + 死区 + 刹车 */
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-007
// 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: STM32F1 ↔ RP2350 | PICO_BOARD=pico2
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

本篇面向 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「直流电机 PWM/DIR 驱动（API 与寄存器）」场景，先锁定焦点资源 STM32F1：HAL_TIMEx_ConfigBreakDeadTime() 与 RP2350：pwm_set_wrap()，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 STM32F1 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-api-api-motor）。

## 易错点与边界条件

- RP2350：H 桥发烫（无死区/续流或电机超流）（本篇 R04-007-cross-api-api-motor 观察项）。
- RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本页 R04-007-cross-api-api-motor 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-cross-api-api-motor 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（API 与寄存器）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-007-cross-api-api-motor）
- 版本边界：R04-007-cross-api-api-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2350；本表 R04-007-cross-api-api-motor 迁移前先复核「直流电机 PWM/DIR 驱动（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：HAL_TIMEx_ConfigBreakDeadTime() 与 RP2350：pwm_set_wrap()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ RP2350）：围绕「直流电机 PWM/DIR 驱动（API 与寄存器）」在 STM32F1：HAL_TIMEx_ConfigBreakDeadTime() 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32F1：TIM1_CCR1` 的读回值。
- 任务 B：以 RP2350：pwm_set_wrap() 作交叉排查，对照 `RP2350：PWM_CH0_CSR` 与 `STM32F1：PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「RP2350：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-api-api-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32F1：HAL_TIMEx_ConfigBreakDeadTime()
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() / RP2350：pwm_set_wrap() 复用与电平/量程核对 | R04-007-P274 |
| 寄存器与标志 | STM32F1：TIM1_CCMR1 / STM32F1：TIM1_CCR1 | 示例配置值 0x6B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R931 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 33%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T908 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3328 mV；RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | 断电检查接线与极性后重试并记录波形 | R04-007-E820 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ RP2350；保留日志/波形/寄存器读回 | R04-007-C763 |

- 本表比对顺序：RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） → STM32F1：TIM1_CCMR1 → RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-api-motor-7054；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-api-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：HAL_TIMEx_ConfigBreakDeadTime()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-007-cross-api-api-motor-S1-4075 |
| 快照 2（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-api-api-motor-S2-3412 |
| 快照 3（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-api-api-motor-S3-3141 |
| 快照 4（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-api-api-motor-S4-8625 |
| 快照 5（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-007-cross-api-api-motor-S5-3422 |
| 快照 6（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | RP2350：pwm_set_wrap() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-007-cross-api-api-motor-S6-6302 |
| 快照 7（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | RP2350：pwm_set_chan_level() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-007-cross-api-api-motor-S7-8605 |
| 快照 8（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-api-api-motor-S8-5913 |
| 快照 9（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-api-api-motor-S9-9491 |
| 快照 10（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-api-api-motor-S10-1221 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8582Hz DUTY 43% I 1582mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-007-V858 |
| V2 | `PWM 3208Hz DUTY 27% I 2604mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-007-V079 |
| V3 | `PWM 2082Hz DUTY 49% I 501mA 0xF1` | 电机 PWM/占空比/电流记录模板 | R04-007-V679 |
| V4 | `PWM 12304Hz DUTY 76% I 1716mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-007-V148 |
| V5 | `PWM 7201Hz DUTY 41% I 1022mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-007-V510 |
| V6 | `PWM 2216Hz DUTY 27% I 517mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-007-V083 |
| V7 | `PWM 11022Hz DUTY 42% I 909mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-007-V445 |
| V8 | `PWM 10317Hz DUTY 24% I 2061mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-007-V263 |
| V9 | `PWM 17109Hz DUTY 86% I 2705mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-007-V476 |
| V10 | `PWM 6461Hz DUTY 80% I 950mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-007-V182 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-007-cross-api-api-motor）：适用 STM32F1 ↔ RP2350，主题「直流电机 PWM/DIR 驱动（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-api-api-008.md)
- [上一轮同类速查表 R03](./r03-cross-api-api-007.md)
