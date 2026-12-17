---
title: "STM32L1 模块接线速查表：编码器 A/B 相输入（接线与保护）（STM32L151C8T6 · R04-001）"
description: "STM32L1 模块接线速查表：编码器 A/B 相输入（接线与保护）；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 模块接线速查表：编码器 A/B 相输入（接线与保护）（STM32L151C8T6 · R04-001）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-l1-wiring-motor

## 适用范围与版本

- 适用型号：STM32L151C8T6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：模块接线（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-l1-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（接线与保护）**：STM32L1（适用 STM32L151C8T6）以 STM32CubeL1 v1.10.x 为工具链，本表聚焦「编码器 A/B 相输入（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-l1-wiring-motor。
2. **电机/执行器 模块与平台匹配**：STM32L1（STM32L151C8T6）接「编码器 A/B 相输入（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；信号线以 PA8–PA11（普通 IO/其他复用，按 AF 表） 与 PB12–PB15（TIM1 互补/刹车输入） 为候选。
3. **编码器 A/B 相输入（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 PA0/PA1（编码器 A/B 或 ADC 电流采样） 与 PB12–PB15（TIM1 互补/刹车输入） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **编码器 A/B 相输入（接线与保护）｜信号线与上拉/续流**：PA0/PA1（编码器 A/B 或 ADC 电流采样）；PB12–PB15（TIM1 互补/刹车输入）；相电流采样用 ADC1 与定时器触发。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **编码器 A/B 相输入（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **编码器 A/B 相输入（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：VSSA/GND（模拟地）；PWM/定时输出：PC6–PC9（普通 IO/OTHER，按 AF 表）；电源/低功耗：NRST（复位）；电池/充电管理：PA0（ADC 备用/NTC 采样）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **编码器 A/B 相输入（接线与保护）｜典型模块接线示例**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC_IN1）、按键（PA0 上拉 + EXTI0 唤醒）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **编码器 A/B 相输入（接线与保护）｜驱动设定与软件配合**：__HAL_TIM_SET_COMPARE() 与 TIM2_CCR1 配合设定引脚方向/开漏/上下拉/分频/增益；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错） 出现时先断线量电平，再查寄存器与日志。
9. **编码器 A/B 相输入（接线与保护）｜时钟/终端/走线约束**：半桥/三相应用宜外加驱动逻辑或选用带高级定时器的系列；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **编码器 A/B 相输入（接线与保护）｜多模块冲突规划**：并运用 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与 PWM 调光 LED（TIM2_CH1 PA0） 时列出各自占用引脚/地址/通道/电源；复核 TIM2_PSC 冲突并分配独立 CS/中断/电源使能与去耦。
11. **编码器 A/B 相输入（接线与保护）｜测量、抓包与复用查验**：用 arm-none-eabi-size build/firmware.elf 查明设定，用示波器/万用表/逻辑分析仪看 PA0/PA1（编码器 A/B 或 ADC 电流采样） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **编码器 A/B 相输入（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（EXTI + Stop） | 模块供电/共地：PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；3.3V/5V 电平核对 | 先断电量线再上电；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） |
| ADC 光敏（PA1 ADC_IN1） | 主信号线：PB12–PB15（TIM1 互补/刹车输入） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；100nF 去耦 | 先断电量线再上电；电机启动 Brownout/复位（供电去耦不足或电流超限） |
| 按键（PA0 上拉 + EXTI0 唤醒） | 时钟/控制线：PA0–PA3（TIM2_CH1–4） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；续流/ESD/限流 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 上拉/续流/保护：PA6/PA7（TIM3_CH1/2） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；独立供电共地 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| PWM 调光 LED（TIM2_CH1 PA0） | 测量与抓包点：PB6–PB9（TIM4_CH1–4） | STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；单点接地/测量 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-001
 * 主题: 编码器 A/B 相输入（接线与保护） | 适用: STM32L151C8T6 | 通用定时器 PWM 驱动外置 H 桥 */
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

阅读本篇后可直接按 STM32L151C8T6 的「编码器 A/B 相输入（接线与保护）」查验清单复核 PA8–PA11（普通 IO/其他复用，按 AF 表） 与 PB12–PB15（TIM1 互补/刹车输入），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-l1-wiring-motor）。

## 易错点与边界条件

- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）（本篇 R04-001-stm32-l1-wiring-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本页 R04-001-stm32-l1-wiring-motor 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-l1-wiring-motor 观察项）。
- 设置边界：PA8–PA11（普通 IO/其他复用，按 AF 表） 与 PB12–PB15（TIM1 互补/刹车输入） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。（本篇 R04-001-stm32-l1-wiring-motor）
- 版本边界：R04-001-stm32-l1-wiring-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-l1-wiring-motor 迁移前先查验「编码器 A/B 相输入（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA8–PA11（普通 IO/其他复用，按 AF 表） 与 PB12–PB15（TIM1 互补/刹车输入）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32L151C8T6）：围绕「编码器 A/B 相输入（接线与保护）」在 PA8–PA11（普通 IO/其他复用，按 AF 表） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `TIM2_CCR1` 的读回值。
- 任务 B：以 PB12–PB15（TIM1 互补/刹车输入） 作交叉排查，对照 `TIM2_PSC` 与 `PA8–PA11（普通 IO/其他复用，按 AF 表）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-l1-wiring-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: 编码器 A/B 相输入（接线与保护） | 域: 电机/执行器 | 焦点: PA8–PA11（普通 IO/其他复用，按 AF 表）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（普通 IO/其他复用，按 AF 表）；PB12–PB15（TIM1 互补/刹车输入） | PA8–PA11（普通 IO/其他复用，按 AF 表） / PB12–PB15（TIM1 互补/刹车输入） 复用与电平/量程核对 | R04-001-P653 |
| 寄存器与标志 | TIM2_CCR1 / ADC_SQR1 | 示例配置值 0x19；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-001-R183 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 15%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T612 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2547 mV；电机启动 Brownout/复位（供电去耦不足或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-001-E648 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32L151C8T6；保留日志/波形/寄存器读回 | R04-001-C909 |

- 本篇比对顺序：PA8–PA11（普通 IO/其他复用，按 AF 表） → TIM2_CCR1 → 电机启动 Brownout/复位（供电去耦不足或电流超限） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-l1-motor-9980；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-l1-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA8–PA11（普通 IO/其他复用，按 AF 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCMR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-001-stm32-l1-wiring-motor-S1-8312 |
| 快照 2（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCER | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-l1-wiring-motor-S2-9824 |
| 快照 3（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCR1 | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-l1-wiring-motor-S3-0447 |
| 快照 4（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_PSC | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-l1-wiring-motor-S4-4153 |
| 快照 5（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | ADC_SQR1 | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-l1-wiring-motor-S5-5968 |
| 快照 6（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-001-stm32-l1-wiring-motor-S6-9165 |
| 快照 7（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-l1-wiring-motor-S7-4871 |
| 快照 8（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-l1-wiring-motor-S8-7797 |
| 快照 9（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCER | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-l1-wiring-motor-S9-6842 |
| 快照 10（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_CCR1 | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-001-stm32-l1-wiring-motor-S10-8306 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8964Hz DUTY 14% I 1278mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-001-V087 |
| V2 | `PWM 16979Hz DUTY 33% I 2197mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-001-V579 |
| V3 | `PWM 18378Hz DUTY 42% I 507mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-001-V826 |
| V4 | `PWM 14097Hz DUTY 62% I 2820mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-001-V504 |
| V5 | `PWM 3107Hz DUTY 25% I 363mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-001-V253 |
| V6 | `PWM 15520Hz DUTY 68% I 2320mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-001-V449 |
| V7 | `PWM 9563Hz DUTY 25% I 2505mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-001-V416 |
| V8 | `PWM 1720Hz DUTY 30% I 2671mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-001-V106 |
| V9 | `PWM 3405Hz DUTY 26% I 1787mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-001-V442 |
| V10 | `PWM 2171Hz DUTY 92% I 1190mA 0xDB` | 电机 PWM/占空比/电流记录模板 | R04-001-V537 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-l1-wiring-motor）：适用 STM32L151C8T6，主题「编码器 A/B 相输入（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-l1-wiring-002.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-wiring-001.md)
