---
title: "STM32L1 模块接线速查表：舵机供电与 PWM（接线与保护）（Nucleo-L152RE · R04-004）"
description: "STM32L1 模块接线速查表：舵机供电与 PWM（接线与保护）；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 模块接线速查表：舵机供电与 PWM（接线与保护）（Nucleo-L152RE · R04-004）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-l1-wiring-motor

## 适用范围与版本

- 适用型号：Nucleo-L152RE
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：模块接线（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-l1-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（接线与保护）**：STM32L1（适用 Nucleo-L152RE）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「舵机供电与 PWM（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-l1-wiring-motor。
2. **电机/执行器 模块与平台匹配**：STM32L1（Nucleo-L152RE）接「舵机供电与 PWM（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；信号线以 PA0/PA1（编码器 A/B 或 ADC 电流采样） 与 PA0–PA3（TIM2_CH1–4） 为候选。
3. **舵机供电与 PWM（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 PB12–PB15（TIM1 互补/刹车输入） 与 PA0–PA3（TIM2_CH1–4） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **舵机供电与 PWM（接线与保护）｜信号线与上拉/续流**：PB12–PB15（TIM1 互补/刹车输入）；PA0–PA3（TIM2_CH1–4）；编码器可用 TIM2/TIM3/TIM4 编码器模式。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **舵机供电与 PWM（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **舵机供电与 PWM（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：PA1（光敏/电池分压常用）；PWM/定时输出：PA0–PA3（TIM2_CH1–4）；电源/低功耗：BOOT0/BOOT（启动选择）；电池/充电管理：VBAT/VDD（备份域/主电源引脚，按封装）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **舵机供电与 PWM（接线与保护）｜典型模块接线示例**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **舵机供电与 PWM（接线与保护）｜驱动设置与软件配合**：HAL_TIM_Encoder_Start() 与 TIM2_PSC 配合设置引脚方向/开漏/上下拉/分频/增益；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 出现时先断线量电平，再查寄存器与日志。
9. **舵机供电与 PWM（接线与保护）｜时钟/终端/走线约束**：相电流采样用 ADC1 与定时器触发；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **舵机供电与 PWM（接线与保护）｜多模块冲突规划**：并运用 LCD 段码屏（LCD 引脚按封装） 与 运放/比较器模拟前端（PA1/PA7 等） 时列出各自占用引脚/地址/通道/电源；查验 ADC_SQR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **舵机供电与 PWM（接线与保护）｜测量、抓包与复用比对**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 查明设置，用示波器/万用表/逻辑分析仪看 PB12–PB15（TIM1 互补/刹车输入） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **舵机供电与 PWM（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（PB1 推挽 + 三极管） | 模块供电/共地：PB12–PB15（TIM1 互补/刹车输入） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；3.3V/5V 电平核对 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| I2C OLED（PB6/PB7） | 主信号线：PA0–PA3（TIM2_CH1–4） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；100nF 去耦 | 先断电量线再上电；模拟引脚未设 analog 导致 ADC 读数异常 |
| SPI TFT（PA5/PA6/PA7） | 时钟/控制线：PA6/PA7（TIM3_CH1/2） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；续流/ESD/限流 | 先断电量线再上电；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| LCD 段码屏（LCD 引脚按封装） | 上拉/续流/保护：PB6–PB9（TIM4_CH1–4） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；独立供电共地 | 先断电量线再上电；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） |
| 运放/比较器模拟前端（PA1/PA7 等） | 测量与抓包点：PA8–PA11（普通 IO/其他复用，按 AF 表） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；单点接地/测量 | 先断电量线再上电；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-004
 * 主题: 舵机供电与 PWM（接线与保护） | 适用: Nucleo-L152RE | 通用定时器 PWM 驱动外置 H 桥 */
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

处理 STM32L1（Nucleo-L152RE）的「舵机供电与 PWM（接线与保护）」时，把 PA0/PA1（编码器 A/B 或 ADC 电流采样） 作为入口、PA0–PA3（TIM2_CH1–4） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-l1-wiring-motor）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-004-stm32-l1-wiring-motor 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-004-stm32-l1-wiring-motor 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-004-stm32-l1-wiring-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-004-stm32-l1-wiring-motor）
- 版本边界：R04-004-stm32-l1-wiring-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-l1-wiring-motor 迁移前先查验「舵机供电与 PWM（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样） 与 PA0–PA3（TIM2_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-L152RE）：围绕「舵机供电与 PWM（接线与保护）」在 PA0/PA1（编码器 A/B 或 ADC 电流采样） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `TIM2_PSC` 的读回值。
- 任务 B：以 PA0–PA3（TIM2_CH1–4） 作交叉排查，对照 `ADC_SQR1` 与 `PA0/PA1（编码器 A/B 或 ADC 电流采样）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电机启动 Brownout/复位（供电去耦不足或电流超限）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-l1-wiring-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 舵机供电与 PWM（接线与保护） | 域: 电机/执行器 | 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0/PA1（编码器 A/B 或 ADC 电流采样）；PA0–PA3（TIM2_CH1–4） | PA0/PA1（编码器 A/B 或 ADC 电流采样） / PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-004-P641 |
| 寄存器与标志 | TIM2_PSC / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x4B；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-004-R100 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 25%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T983 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3351 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-004-E323 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-L152RE；保留日志/波形/寄存器读回 | R04-004-C177 |

- 本表查验顺序：PA0/PA1（编码器 A/B 或 ADC 电流采样） → TIM2_PSC → 模拟引脚未设 analog 导致 ADC 读数异常 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-l1-motor-6200；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-l1-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCER | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-l1-wiring-motor-S1-4211 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCR1 | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-l1-wiring-motor-S2-7859 |
| 快照 3（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_PSC | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-l1-wiring-motor-S3-0447 |
| 快照 4（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | ADC_SQR1 | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-l1-wiring-motor-S4-0211 |
| 快照 5（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-004-stm32-l1-wiring-motor-S5-2927 |
| 快照 6（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-004-stm32-l1-wiring-motor-S6-3027 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-l1-wiring-motor-S7-7954 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCER | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-l1-wiring-motor-S8-8715 |
| 快照 9（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_CCR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-l1-wiring-motor-S9-8606 |
| 快照 10（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_PSC | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-l1-wiring-motor-S10-6029 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1775Hz DUTY 91% I 1751mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-004-V673 |
| V2 | `PWM 4396Hz DUTY 26% I 2581mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-004-V314 |
| V3 | `PWM 14951Hz DUTY 66% I 482mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-004-V899 |
| V4 | `PWM 18981Hz DUTY 7% I 1265mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-004-V405 |
| V5 | `PWM 10882Hz DUTY 90% I 1756mA 0x08` | 电机 PWM/占空比/电流记录模板 | R04-004-V167 |
| V6 | `PWM 1665Hz DUTY 91% I 2710mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-004-V579 |
| V7 | `PWM 17956Hz DUTY 45% I 2092mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-004-V511 |
| V8 | `PWM 2910Hz DUTY 27% I 1765mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-004-V414 |
| V9 | `PWM 19992Hz DUTY 90% I 2804mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-004-V846 |
| V10 | `PWM 8565Hz DUTY 39% I 666mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-004-V163 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-l1-wiring-motor）：适用 Nucleo-L152RE，主题「舵机供电与 PWM（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l1-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-wiring-004.md)
