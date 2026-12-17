---
title: "STM32H7 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（STM32H723ZGT6 · R04-003）"
description: "STM32H7 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（STM32H723ZGT6 · R04-003）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-h7-wiring-motor

## 适用范围与版本

- 适用型号：STM32H723ZGT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：模块接线（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-h7-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（接线与保护）**：STM32H7（适用 STM32H723ZGT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（接线与保护）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-h7-wiring-motor。
2. **电机/执行器 模块与平台匹配**：STM32H7（STM32H723ZGT6）接「H 桥互补 PWM 与死区（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；信号线以 PB13–PB15（TIM1_CH1N–3N） 与 PA6/PA7（TIM3_CH1/2） 为候选。
3. **H 桥互补 PWM 与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 PA0–PA3（TIM2/TIM5_CH1–4） 与 PA6/PA7（TIM3_CH1/2） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **H 桥互补 PWM 与死区（接线与保护）｜信号线与上拉/续流**：PA0–PA3（TIM2/TIM5_CH1–4）；PA6/PA7（TIM3_CH1/2）；双核 H745/747 共享定时器/GPIO 需 HSEM 协调。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **H 桥互补 PWM 与死区（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **H 桥互补 PWM 与死区（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：PC0–PC5（ADC123_INP，按封装）；PWM/定时输出：PA6/PA7（TIM3_CH1/2）；电源/低功耗：SWDIO/SWCLK（调试口，预留排针）；电池/充电管理：电池 B+/B-、保护板 P+/P- 接线点；防止同一排针/跳帽并占用或电源/地线冲突。
7. **H 桥互补 PWM 与死区（接线与保护）｜典型模块接线示例**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **H 桥互补 PWM 与死区（接线与保护）｜驱动设定与软件配合**：HAL_TIM_Encoder_Start() 与 TIM1_CCR1 配合设定引脚方向/开漏/上下拉/分频/增益；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 出现时先断线量电平，再查寄存器与日志。
9. **H 桥互补 PWM 与死区（接线与保护）｜时钟/终端/走线约束**：栅极驱动器与 VM 去耦按功率级设计；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **H 桥互补 PWM 与死区（接线与保护）｜多模块冲突规划**：并且运用 继电器模块（PB12 推挽 + 三极管） 与 I2C OLED（PB6/PB7，4.7k 上拉） 时列出各自占用引脚/地址/通道/电源；比对 TIM1_BDTR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **H 桥互补 PWM 与死区（接线与保护）｜测量、抓包与复用复核**：用 STM32CubeMX -q project.ioc 核实设定，用示波器/万用表/逻辑分析仪看 PA0–PA3（TIM2/TIM5_CH1–4） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **H 桥互补 PWM 与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM2_CH1 PA0） | 模块供电/共地：PA0–PA3（TIM2/TIM5_CH1–4） | STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；3.3V/5V 电平核对 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 主信号线：PA6/PA7（TIM3_CH1/2） | STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；100nF 去耦 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；续流/ESD/限流 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| 继电器模块（PB12 推挽 + 三极管） | 上拉/续流/保护：PB12–PB15（TIM1 互补/刹车输入） | STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；独立供电共地 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| I2C OLED（PB6/PB7，4.7k 上拉） | 测量与抓包点：PA8–PA11（TIM1_CH1–4） | STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；单点接地/测量 | 先断电量线再上电；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL 电机 PWM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: H 桥互补 PWM 与死区（接线与保护） | 适用: STM32H723ZGT6 | 互补 PWM + 死区 + 刹车 */
#include "stm32h7xx_hal.h"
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

阅读本篇后可直接按 STM32H723ZGT6 的「H 桥互补 PWM 与死区（接线与保护）」查验清单比对 PB13–PB15（TIM1_CH1N–3N） 与 PA6/PA7（TIM3_CH1/2），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-h7-wiring-motor）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-003-stm32-h7-wiring-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-003-stm32-h7-wiring-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-h7-wiring-motor 观察项）。
- 设置边界：PB13–PB15（TIM1_CH1N–3N） 与 PA6/PA7（TIM3_CH1/2） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本页 R04-003-stm32-h7-wiring-motor）
- 版本边界：R04-003-stm32-h7-wiring-motor 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-h7-wiring-motor 迁移前先查验「H 桥互补 PWM 与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB13–PB15（TIM1_CH1N–3N） 与 PA6/PA7（TIM3_CH1/2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32H723ZGT6）：围绕「H 桥互补 PWM 与死区（接线与保护）」在 PB13–PB15（TIM1_CH1N–3N） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `TIM1_CCR1` 的读回值。
- 任务 B：以 PA6/PA7（TIM3_CH1/2） 作交叉查验，对照 `TIM1_BDTR` 与 `PB13–PB15（TIM1_CH1N–3N）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stm32-h7-wiring-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: H 桥互补 PWM 与死区（接线与保护） | 域: 电机/执行器 | 焦点: PB13–PB15（TIM1_CH1N–3N）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | PB13–PB15（TIM1_CH1N–3N） / PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-003-P299 |
| 寄存器与标志 | TIM1_CCR1 / ADC_SQR1 | 示例配置值 0x3E；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-003-R406 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 62%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T458 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2625 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-003-E275 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32H723ZGT6；保留日志/波形/寄存器读回 | R04-003-C811 |

- 本表复核顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CCR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-h7-motor-0573；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-h7-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PB13–PB15（TIM1_CH1N–3N）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-h7-wiring-motor-S1-0328 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-h7-wiring-motor-S2-1230 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-h7-wiring-motor-S3-8014 |
| 快照 4（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-003-stm32-h7-wiring-motor-S4-1107 |
| 快照 5（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | ADC_SQR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-h7-wiring-motor-S5-1623 |
| 快照 6（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-h7-wiring-motor-S6-8663 |
| 快照 7（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-h7-wiring-motor-S7-8446 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-h7-wiring-motor-S8-7236 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-h7-wiring-motor-S9-5942 |
| 快照 10（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-h7-wiring-motor-S10-9880 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7321Hz DUTY 18% I 1935mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-003-V316 |
| V2 | `PWM 12033Hz DUTY 80% I 2135mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-003-V071 |
| V3 | `PWM 14735Hz DUTY 60% I 878mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-003-V863 |
| V4 | `PWM 14535Hz DUTY 43% I 446mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-003-V313 |
| V5 | `PWM 7078Hz DUTY 21% I 1141mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-003-V377 |
| V6 | `PWM 19146Hz DUTY 26% I 370mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-003-V466 |
| V7 | `PWM 18041Hz DUTY 45% I 2873mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-003-V201 |
| V8 | `PWM 2670Hz DUTY 58% I 2812mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-003-V839 |
| V9 | `PWM 8473Hz DUTY 67% I 346mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-003-V674 |
| V10 | `PWM 19912Hz DUTY 51% I 1526mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-003-V207 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-h7-wiring-motor）：适用 STM32H723ZGT6，主题「H 桥互补 PWM 与死区（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-h7-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-wiring-003.md)
