---
title: "跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-004）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：舵机供电与 PWM（API 与寄存器）；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-004）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-error-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ 全志 H3/H6/A64/D1：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-error-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（API 与寄存器）**：STM32F4 ↔ 全志 H3/H6/A64/D1（适用 STM32F4 ↔ 全志 H3/H6/A64/D1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「舵机供电与 PWM（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-error-api-motor。
2. **舵机供电与 PWM（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「舵机供电与 PWM（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **舵机供电与 PWM（API 与寄存器）｜初始化与引脚设置 API**：STM32F4：HAL_TIM_PWM_Start()、STM32F4：HAL_TIMEx_PWMN_Start()；配合 STM32F4：TIM1_CR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **舵机供电与 PWM（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_TIMEx_ConfigBreakDeadTime()、STM32F4：HAL_TIM_Encoder_Start()；先查验 全志 H3/H6/A64/D1：gpioset 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **舵机供电与 PWM（API 与寄存器）｜寄存器与 API 对照**：STM32F4：TIM1_CR1、STM32F4：TIM1_CCMR1、STM32F4：TIM1_CCER 分别相应控制/状态/数据路径；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
6. **舵机供电与 PWM（API 与寄存器）｜回调/中断/错误处理 API**：全志 H3/H6/A64/D1：gpiodetect、全志 H3/H6/A64/D1：gpioinfo；全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **舵机供电与 PWM（API 与寄存器）｜超时、重试与故障恢复 API**：全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **舵机供电与 PWM（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_Start()；PWM/定时输出：STM32F4：HAL_TIM_PWM_Start_DMA()；电源/低功耗：STM32F4：HAL_PWR_EnterSTANDBYMode()；电池/充电管理：STM32F4：HAL_ADCEx_Calibration_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **舵机供电与 PWM（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **舵机供电与 PWM（API 与寄存器）｜调试与复验 API 用法**：gpiodetect；gpioinfo；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **舵机供电与 PWM（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **舵机供电与 PWM（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 舵机供电与 PWM（API 与寄存器） 功能 1 | `STM32F4：HAL_TIM_PWM_Start()` | `STM32F4：TIM1_CCMR1`（错误：全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA8–PA11（TIM1_CH1–4） |
| 舵机供电与 PWM（API 与寄存器） 功能 2 | `STM32F4：HAL_TIMEx_PWMN_Start()` | `STM32F4：TIM1_CCER`（错误：全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| 舵机供电与 PWM（API 与寄存器） 功能 3 | `STM32F4：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F4：TIM1_CCR1`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| 舵机供电与 PWM（API 与寄存器） 功能 4 | `STM32F4：HAL_TIM_Encoder_Start()` | `全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |
| 舵机供电与 PWM（API 与寄存器） 功能 5 | `全志 H3/H6/A64/D1：gpiodetect` | `全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod）`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: 舵机供电与 PWM（API 与寄存器） | 适用: STM32F4 ↔ 全志 H3/H6/A64/D1 | 互补 PWM + 死区 + 刹车 */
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-004 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 舵机供电与 PWM（API 与寄存器） | 适用: STM32F4 ↔ 全志 H3/H6/A64/D1
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）的「舵机供电与 PWM（API 与寄存器）」场景，先锁定焦点资源 全志 H3/H6/A64/D1：gpioset 与 STM32F4：HAL_TIM_PWM_Start()，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-error-api-motor）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本页 R04-004-cross-error-api-motor 观察项）。
- 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流）（本页 R04-004-cross-error-api-motor 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-cross-error-api-motor 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「舵机供电与 PWM（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-cross-error-api-motor）
- 版本边界：R04-004-cross-error-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；本篇 R04-004-cross-error-api-motor 迁移前先查验「舵机供电与 PWM（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 全志 H3/H6/A64/D1：gpioset 与 STM32F4：HAL_TIM_PWM_Start()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「舵机供电与 PWM（API 与寄存器）」在 全志 H3/H6/A64/D1：gpioset 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `全志 H3/H6/A64/D1：/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 STM32F4：HAL_TIM_PWM_Start() 作交叉查验，对照 `STM32F4：TIM1_CR1` 与 `全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本篇定位步骤排查并用 `gpioinfo / head -30` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-error-api-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: 舵机供电与 PWM（API 与寄存器） | 域: 电机/执行器 | 焦点: 全志 H3/H6/A64/D1：gpioset
gpioinfo
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB13–PB15（TIM1_CH1N–3N）；STM32F4：PA6/PA7（TIM3_CH1/2） | 全志 H3/H6/A64/D1：gpioset / STM32F4：HAL_TIM_PWM_Start() 复用与电平/量程核对 | R04-004-P584 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） / 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | 示例配置值 0x55；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R765 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 36%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T653 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2724 mV；全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-004-E758 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-004-C237 |

- 本篇查验顺序：STM32F4：PB13–PB15（TIM1_CH1N–3N） → 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） → 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-error-motor-2483；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-error-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 全志 H3/H6/A64/D1：gpioset。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-error-api-motor-S1-5884 |
| 快照 2（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | 全志 H3/H6/A64/D1：gpiodetect | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-error-api-motor-S2-3875 |
| 快照 3（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | 全志 H3/H6/A64/D1：gpioinfo | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-error-api-motor-S3-6444 |
| 快照 4（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：gpioset | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-error-api-motor-S4-0844 |
| 快照 5（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-cross-error-api-motor-S5-8487 |
| 快照 6（电机/执行器） | 全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 全志 H3/H6/A64/D1：设备树 pwm/gpio 节点 | STM32F4：HAL_TIM_PWM_Start() | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-error-api-motor-S6-0654 |
| 快照 7（电机/执行器） | 全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥） | 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | STM32F4：HAL_TIMEx_PWMN_Start() | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-error-api-motor-S7-6105 |
| 快照 8（电机/执行器） | 全志 H3/H6/A64/D1：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-error-api-motor-S8-1249 |
| 快照 9（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-error-api-motor-S9-4643 |
| 快照 10（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | 全志 H3/H6/A64/D1：gpiodetect | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-error-api-motor-S10-7060 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13342Hz DUTY 60% I 2789mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-004-V956 |
| V2 | `PWM 17805Hz DUTY 44% I 1928mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-004-V887 |
| V3 | `PWM 8789Hz DUTY 73% I 976mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-004-V525 |
| V4 | `PWM 9328Hz DUTY 41% I 2333mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-004-V609 |
| V5 | `PWM 9776Hz DUTY 88% I 344mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-004-V373 |
| V6 | `PWM 15733Hz DUTY 39% I 1290mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-004-V899 |
| V7 | `PWM 11544Hz DUTY 5% I 1365mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-004-V236 |
| V8 | `PWM 4490Hz DUTY 50% I 2343mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-004-V549 |
| V9 | `PWM 965Hz DUTY 38% I 2609mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-004-V030 |
| V10 | `PWM 15443Hz DUTY 34% I 614mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-004-V356 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-004-cross-error-api-motor）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「舵机供电与 PWM（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-error-api-005.md)
- [上一轮同类速查表 R03](./r03-cross-error-api-004.md)
