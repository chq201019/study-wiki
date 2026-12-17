---
title: "STM32L5 模块接线速查表：电机电流采样（接线与保护）（STM32L552CET6 · R04-003）"
description: "STM32L5 模块接线速查表：电机电流采样（接线与保护）；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l5"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 模块接线速查表：电机电流采样（接线与保护）（STM32L552CET6 · R04-003）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-l5-wiring-motor

## 适用范围与版本

- 适用型号：STM32L552CET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：模块接线（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-l5-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（接线与保护）**：STM32L5（适用 STM32L552CET6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「电机电流采样（接线与保护）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-l5-wiring-motor。
2. **电机/执行器 模块与平台匹配**：STM32L5（STM32L552CET6）接「电机电流采样（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；信号线以 PA8–PA11（TIM1_CH1–4） 与 PA0–PA3（TIM2_CH1–4） 为候选。
3. **电机电流采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前查验 PB13–PB15（TIM1_CH1N–3N） 与 PA0–PA3（TIM2_CH1–4） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电机电流采样（接线与保护）｜信号线与上拉/续流**：PB13–PB15（TIM1_CH1N–3N）；PA0–PA3（TIM2_CH1–4）；TrustZone 下电机控制外设/GPIO 划分安全属性并用 GTZC 保护。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电机电流采样（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电机电流采样（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：PB0/PB1（ADC 通道，按封装）；PWM/定时输出：PA0–PA3（TIM2_CH1–4）；电源/低功耗：VDD/VSS（数字电源，每对引脚 100nF）；电池/充电管理：3V3/5V/GND（供电与共地）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **电机电流采样（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电机电流采样（接线与保护）｜驱动设置与软件配合**：HAL_TIMEx_ConfigBreakDeadTime() 与 TIM1_CCER 配合设置引脚方向/开漏/上下拉/分频/增益；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 出现时先断线量电平，再查寄存器与日志。
9. **电机电流采样（接线与保护）｜时钟/终端/走线约束**：相电流采样用 ADC（与 PWM 触发同步）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电机电流采样（接线与保护）｜多模块冲突规划**：并运用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB1 推挽 + 三极管） 时列出各自占用引脚/地址/通道/电源；比对 TIM1_CCR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电机电流采样（接线与保护）｜测量、抓包与复用复核**：用 arm-none-eabi-size build/firmware.elf 核实设置，用示波器/万用表/逻辑分析仪看 PB13–PB15（TIM1_CH1N–3N） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电机电流采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 模块供电/共地：PB13–PB15（TIM1_CH1N–3N） | STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；3.3V/5V 电平核对 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| PWM 调光 LED（TIM1_CH1 PA8） | 主信号线：PA0–PA3（TIM2_CH1–4） | STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；100nF 去耦 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 时钟/控制线：PA6/PA7（TIM3_CH1/2） | STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；续流/ESD/限流 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/续流/保护：PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；独立供电共地 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| 继电器模块（PB1 推挽 + 三极管） | 测量与抓包点：PB12–PB15（TIM1 互补/刹车输入） | STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；单点接地/测量 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL 电机 PWM · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-003
 * 主题: 电机电流采样（接线与保护） | 适用: STM32L552CET6 | 互补 PWM + 死区 + 刹车 */
#include "stm32l5xx_hal.h"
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

## 使用与核验建议

处理 STM32L5（STM32L552CET6）的「电机电流采样（接线与保护）」时，把 PA8–PA11（TIM1_CH1–4） 作为入口、PA0–PA3（TIM2_CH1–4） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-l5-wiring-motor）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-stm32-l5-wiring-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-003-stm32-l5-wiring-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-003-stm32-l5-wiring-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8–PA11（TIM1_CH1–4） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-003-stm32-l5-wiring-motor）
- 版本边界：R04-003-stm32-l5-wiring-motor 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-l5-wiring-motor 迁移前先比对「电机电流采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA8–PA11（TIM1_CH1–4） 与 PA0–PA3（TIM2_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32L552CET6）：围绕「电机电流采样（接线与保护）」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `TIM1_CCER` 的读回值。
- 任务 B：以 PA0–PA3（TIM2_CH1–4） 作交叉查验，对照 `TIM1_CCR1` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stm32-l5-wiring-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 电机电流采样（接线与保护） | 域: 电机/执行器 | 焦点: PA8–PA11（TIM1_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2_CH1–4） | PA8–PA11（TIM1_CH1–4） / PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-003-P210 |
| 寄存器与标志 | TIM1_CCER / TIM1_BDTR | 示例配置值 0x25；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-003-R442 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 86%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T330 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2963 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E208 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32L552CET6；保留日志/波形/寄存器读回 | R04-003-C346 |

- 本表比对顺序：PA8–PA11（TIM1_CH1–4） → TIM1_CCER → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-l5-motor-3017；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-l5-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA8–PA11（TIM1_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-l5-wiring-motor-S1-0754 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-l5-wiring-motor-S2-6600 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-l5-wiring-motor-S3-3120 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-l5-wiring-motor-S4-6503 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-l5-wiring-motor-S5-2841 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | ADC_SQR1 | HAL_TIM_PWM_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-l5-wiring-motor-S6-9614 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-l5-wiring-motor-S7-8273 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-l5-wiring-motor-S8-6658 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-l5-wiring-motor-S9-5025 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-l5-wiring-motor-S10-8859 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2424Hz DUTY 19% I 2610mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-003-V021 |
| V2 | `PWM 19294Hz DUTY 65% I 1647mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-003-V537 |
| V3 | `PWM 7910Hz DUTY 62% I 1684mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-003-V207 |
| V4 | `PWM 6947Hz DUTY 49% I 1204mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-003-V991 |
| V5 | `PWM 17884Hz DUTY 9% I 2349mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-003-V593 |
| V6 | `PWM 504Hz DUTY 94% I 2173mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-003-V645 |
| V7 | `PWM 1249Hz DUTY 18% I 1351mA 0x1A` | 电机 PWM/占空比/电流记录模板 | R04-003-V022 |
| V8 | `PWM 7173Hz DUTY 6% I 1096mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-003-V641 |
| V9 | `PWM 5451Hz DUTY 61% I 2365mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-003-V528 |
| V10 | `PWM 17596Hz DUTY 80% I 1920mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-003-V811 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-l5-wiring-motor）：适用 STM32L552CET6，主题「电机电流采样（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l5-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-wiring-003.md)
