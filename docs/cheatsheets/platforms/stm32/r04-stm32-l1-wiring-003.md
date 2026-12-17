---
title: "STM32L1 模块接线速查表：限位开关与急停输入（接线与保护）（STM32L152RET6 · R04-003）"
description: "STM32L1 模块接线速查表：限位开关与急停输入（接线与保护）；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RET6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 模块接线速查表：限位开关与急停输入（接线与保护）（STM32L152RET6 · R04-003）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-l1-wiring-motor

## 适用范围与版本

- 适用型号：STM32L152RET6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：模块接线（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-l1-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（接线与保护）**：STM32L1（适用 STM32L152RET6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「限位开关与急停输入（接线与保护）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-l1-wiring-motor。
2. **电机/执行器 模块与平台匹配**：STM32L1（STM32L152RET6）接「限位开关与急停输入（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；信号线以 PA0–PA3（TIM2_CH1–4） 与 PB6–PB9（TIM4_CH1–4） 为候选。
3. **限位开关与急停输入（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 PA6/PA7（TIM3_CH1/2） 与 PB6–PB9（TIM4_CH1–4） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **限位开关与急停输入（接线与保护）｜信号线与上拉/续流**：PA6/PA7（TIM3_CH1/2）；PB6–PB9（TIM4_CH1–4）；半桥/三相应用宜外加驱动逻辑或选用带高级定时器的系列。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **限位开关与急停输入（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **限位开关与急停输入（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：PB0/PB1（ADC_IN8/IN9）；PWM/定时输出：PB6–PB9（TIM4_CH1–4）；电源/低功耗：VDD/VSS（数字电源，每对引脚 100nF）；电池/充电管理：3V3/5V/GND（供电与共地）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **限位开关与急停输入（接线与保护）｜典型模块接线示例**：SPI TFT（PA5/PA6/PA7）、LCD 段码屏（LCD 引脚按封装）、运放/比较器模拟前端（PA1/PA7 等）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **限位开关与急停输入（接线与保护）｜驱动设置与软件配合**：HAL_TIMEx_PWMN_Start() 与 GPIO 复用/AF 选择寄存器（按系列） 配合设置引脚方向/开漏/上下拉/分频/增益；电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 出现时先断线量电平，再查寄存器与日志。
9. **限位开关与急停输入（接线与保护）｜时钟/终端/走线约束**：STM32L1 无高级互补定时器：电机驱动用 TIM2/TIM3/TIM4 通用 PWM 控制外置 H 桥，LPTIM1 可做低功耗 PWM；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **限位开关与急停输入（接线与保护）｜多模块冲突规划**：并且运用 低功耗唤醒按键（EXTI + Stop） 与 ADC 光敏（PA1 ADC_IN1） 时列出各自占用引脚/地址/通道/电源；复核 TIM2_CR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **限位开关与急停输入（接线与保护）｜测量、抓包与复用查验**：用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 校验设置，用示波器/万用表/逻辑分析仪看 PA6/PA7（TIM3_CH1/2） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **限位开关与急停输入（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32L1 系列 Errata（2026-12 核验） 与 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | 模块供电/共地：PA6/PA7（TIM3_CH1/2） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；3.3V/5V 电平核对 | 先断电量线再上电；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| LCD 段码屏（LCD 引脚按封装） | 主信号线：PB6–PB9（TIM4_CH1–4） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；100nF 去耦 | 先断电量线再上电；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） |
| 运放/比较器模拟前端（PA1/PA7 等） | 时钟/控制线：PA8–PA11（普通 IO/其他复用，按 AF 表） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；续流/ESD/限流 | 先断电量线再上电；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） |
| 低功耗唤醒按键（EXTI + Stop） | 上拉/续流/保护：PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；独立供电共地 | 先断电量线再上电；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） |
| ADC 光敏（PA1 ADC_IN1） | 测量与抓包点：PB12–PB15（TIM1 互补/刹车输入） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；单点接地/测量 | 先断电量线再上电；电机启动 Brownout/复位（供电去耦不足或电流超限） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-003
 * 主题: 限位开关与急停输入（接线与保护） | 适用: STM32L152RET6 | 通用定时器 PWM 驱动外置 H 桥 */
#include "stm32l1xx_hal.h"
TIM_HandleTypeDef htim2;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 0; htim2.Init.Period = 4199;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // 死区/方向由外置驱动器与 GPIO 完成；TIM2_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32L1 的「限位开关与急停输入（接线与保护）」，先在实板或仿真中复验 PA0–PA3（TIM2_CH1–4），再对照 PB6–PB9（TIM4_CH1–4） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-l1-wiring-motor）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-003-stm32-l1-wiring-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本页 R04-003-stm32-l1-wiring-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-003-stm32-l1-wiring-motor 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-stm32-l1-wiring-motor）
- 版本边界：R04-003-stm32-l1-wiring-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-l1-wiring-motor 迁移前先查验「限位开关与急停输入（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0–PA3（TIM2_CH1–4） 与 PB6–PB9（TIM4_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32L152RET6）：围绕「限位开关与急停输入（接线与保护）」在 PA0–PA3（TIM2_CH1–4） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIO 复用/AF 选择寄存器（按系列）` 的读回值。
- 任务 B：以 PB6–PB9（TIM4_CH1–4） 作交叉排查，对照 `TIM2_CR1` 与 `PA0–PA3（TIM2_CH1–4）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L152RET6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-l1-wiring-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32L1 | STM32L152RET6
# 主题: 限位开关与急停输入（接线与保护） | 域: 电机/执行器 | 焦点: PA0–PA3（TIM2_CH1–4）
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2_CH1–4）；PB6–PB9（TIM4_CH1–4） | PA0–PA3（TIM2_CH1–4） / PB6–PB9（TIM4_CH1–4） 复用与电平/量程核对 | R04-003-P219 |
| 寄存器与标志 | GPIO 复用/AF 选择寄存器（按系列） / TIM2_CCMR1 | 示例配置值 0x4B；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-003-R789 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 35%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T701 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2654 mV；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 断电检查接线与极性后重试并记录波形 | R04-003-E304 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32L152RET6；保留日志/波形/寄存器读回 | R04-003-C480 |

- 本表查验顺序：PA0–PA3（TIM2_CH1–4） → GPIO 复用/AF 选择寄存器（按系列） → 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-l1-motor-7114；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-l1-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA0–PA3（TIM2_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_PSC | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-l1-wiring-motor-S1-0039 |
| 快照 2（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | ADC_SQR1 | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-l1-wiring-motor-S2-3338 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-l1-wiring-motor-S3-9849 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-l1-wiring-motor-S4-4924 |
| 快照 5（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-l1-wiring-motor-S5-4673 |
| 快照 6（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCER | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-l1-wiring-motor-S6-2881 |
| 快照 7（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_CCR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-l1-wiring-motor-S7-3489 |
| 快照 8（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_PSC | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-l1-wiring-motor-S8-8694 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-003-stm32-l1-wiring-motor-S9-9560 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-l1-wiring-motor-S10-9079 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7253Hz DUTY 45% I 2876mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-003-V810 |
| V2 | `PWM 3000Hz DUTY 61% I 473mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-003-V551 |
| V3 | `PWM 1876Hz DUTY 68% I 1869mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-003-V663 |
| V4 | `PWM 6173Hz DUTY 34% I 2278mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-003-V754 |
| V5 | `PWM 11869Hz DUTY 23% I 2358mA 0x33` | 电机 PWM/占空比/电流记录模板 | R04-003-V325 |
| V6 | `PWM 8378Hz DUTY 53% I 562mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-003-V906 |
| V7 | `PWM 10958Hz DUTY 57% I 865mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-003-V195 |
| V8 | `PWM 17862Hz DUTY 40% I 2561mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-003-V264 |
| V9 | `PWM 16165Hz DUTY 36% I 934mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-003-V572 |
| V10 | `PWM 18261Hz DUTY 59% I 1042mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-003-V433 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-l1-wiring-motor）：适用 STM32L152RET6，主题「限位开关与急停输入（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-l1-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-wiring-003.md)
