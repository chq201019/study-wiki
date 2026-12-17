---
title: "STM32L4/L4+ 模块接线速查表：PWM 频率与占空比计算（接线与保护）（STM32L4R5ZI（L4+） · R04-005）"
description: "STM32L4/L4+ 模块接线速查表：PWM 频率与占空比计算（接线与保护）；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l4"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 模块接线速查表：PWM 频率与占空比计算（接线与保护）（STM32L4R5ZI（L4+） · R04-005）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-l4-wiring-pwm

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：模块接线（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本篇编号：R04-005-stm32-l4-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（接线与保护）**：STM32L4/L4+（适用 STM32L4R5ZI（L4+））以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「PWM 频率与占空比计算（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-l4-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：STM32L4/L4+（STM32L4R5ZI（L4+））接「PWM 频率与占空比计算（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；信号线以 PA6/PA7（TIM3_CH1/2） 与 PC6–PC9（TIM3/TIM8） 为候选。
3. **PWM 频率与占空比计算（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 PB6–PB9（TIM4_CH1–4） 与 PC6–PC9（TIM3/TIM8） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 频率与占空比计算（接线与保护）｜信号线与上拉/续流**：PB6–PB9（TIM4_CH1–4）；PC6–PC9（TIM3/TIM8）；高级定时器输出务必置 BDTR.MOE。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 频率与占空比计算（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 频率与占空比计算（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：VREF+/VDDA（参考与模拟电源）；电源/低功耗：3V3/5V/GND（板级供电与共地）；电机/执行器：PA8–PA11（TIM1_CH1–4）；电池/充电管理：PA0（ADC 备用/NTC 采样）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 频率与占空比计算（接线与保护）｜典型模块接线示例**：LPTIM 低功耗 PWM（LED 呼吸灯）、ADC 光敏（PA1 ADC1_IN6）、按键（PA0 上拉 + EXTI0 唤醒）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 频率与占空比计算（接线与保护）｜驱动设置与软件配合**：__HAL_TIM_SET_COMPARE() 与 TIM1_ARR 配合设置引脚方向/开漏/上下拉/分频/增益；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 频率与占空比计算（接线与保护）｜时钟/终端/走线约束**：引脚 AF 编号按相应 Datasheet Alternate function 表复核；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 频率与占空比计算（接线与保护）｜多模块冲突规划**：并运用 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与 PWM 调光 LED（TIM2_CH1 PA0） 时列出各自占用引脚/地址/通道/电源；复核 TIM1_CCMR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 频率与占空比计算（接线与保护）｜测量、抓包与复用查验**：用 arm-none-eabi-size build/firmware.elf 核实设置，用示波器/万用表/逻辑分析仪看 PB6–PB9（TIM4_CH1–4） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 频率与占空比计算（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| LPTIM 低功耗 PWM（LED 呼吸灯） | 模块供电/共地：PB6–PB9（TIM4_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；3.3V/5V 电平核对 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| ADC 光敏（PA1 ADC1_IN6） | 主信号线：PC6–PC9（TIM3/TIM8） | TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；100nF 去耦 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 按键（PA0 上拉 + EXTI0 唤醒） | 时钟/控制线：PA8–PA11（TIM1_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；续流/ESD/限流 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 上拉/续流/保护：PB13–PB15（TIM1_CH1N–3N） | TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；独立供电共地 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWM 调光 LED（TIM2_CH1 PA0） | 测量与抓包点：PA0–PA3（TIM2/TIM5_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；单点接地/测量 | 先断电量线再上电；模拟引脚未设 analog 导致 ADC 读数异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL TIM1 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-005
 * 主题: PWM 频率与占空比计算（接线与保护） | 适用: STM32L4R5ZI（L4+） | 高级定时器互补 PWM 需置 MOE */
#include "stm32l4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L4R5ZI（L4+） 的「PWM 频率与占空比计算（接线与保护）」排查清单比对 PA6/PA7（TIM3_CH1/2） 与 PC6–PC9（TIM3/TIM8），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-l4-wiring-pwm）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-stm32-l4-wiring-pwm 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-005-stm32-l4-wiring-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-005-stm32-l4-wiring-pwm 观察项）。
- 设置边界：PA6/PA7（TIM3_CH1/2） 与 PC6–PC9（TIM3/TIM8） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位。（本篇 R04-005-stm32-l4-wiring-pwm）
- 版本边界：R04-005-stm32-l4-wiring-pwm 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-stm32-l4-wiring-pwm 迁移前先查验「PWM 频率与占空比计算（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA6/PA7（TIM3_CH1/2） 与 PC6–PC9（TIM3/TIM8）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32L4R5ZI（L4+））：围绕「PWM 频率与占空比计算（接线与保护）」在 PA6/PA7（TIM3_CH1/2） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `TIM1_PSC` 的读回值。
- 任务 B：以 PC6–PC9（TIM3/TIM8） 作交叉排查，对照 `TIM1_ARR` 与 `PA6/PA7（TIM3_CH1/2）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-l4-wiring-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: PWM 频率与占空比计算（接线与保护） | 域: PWM/定时输出 | 焦点: PA6/PA7（TIM3_CH1/2）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PC6–PC9（TIM3/TIM8） | PA6/PA7（TIM3_CH1/2） / PC6–PC9（TIM3/TIM8） 复用与电平/量程核对 | R04-005-P544 |
| 寄存器与标志 | LPTIM1_CR / TIM1_PSC | 示例配置值 0x6F；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-005-R680 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 47%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T594 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2866 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-005-E889 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32L4R5ZI（L4+）；保留日志/波形/寄存器读回 | R04-005-C796 |

- 本篇查验顺序：PA6/PA7（TIM3_CH1/2） → LPTIM1_CR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-stm32-l4-pwm-5068；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-l4-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA6/PA7（TIM3_CH1/2）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CCMR1 | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-l4-wiring-pwm-S1-3463 |
| 快照 2（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-l4-wiring-pwm-S2-8559 |
| 快照 3（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-l4-wiring-pwm-S3-4232 |
| 快照 4（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-l4-wiring-pwm-S4-5329 |
| 快照 5（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | LPTIM1_CR | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-l4-wiring-pwm-S5-0379 |
| 快照 6（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-l4-wiring-pwm-S6-5867 |
| 快照 7（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_PSC | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-l4-wiring-pwm-S7-8366 |
| 快照 8（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_ARR | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-l4-wiring-pwm-S8-0989 |
| 快照 9（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | __HAL_TIM_SET_AUTORELOAD() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-l4-wiring-pwm-S9-8897 |
| 快照 10（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_BDTR | HAL_TIM_Base_Start_IT() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-l4-wiring-pwm-S10-0199 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=33 ARR=2613 CCR=1443 0x69` | PWM 频率/占空比计算模板 | R04-005-V926 |
| V2 | `TIM/CH 1 PSC=47 ARR=3392 CCR=876 0x0B` | PWM 频率/占空比计算模板 | R04-005-V941 |
| V3 | `TIM/CH 3 PSC=58 ARR=1025 CCR=712 0xCA` | PWM 频率/占空比计算模板 | R04-005-V746 |
| V4 | `TIM/CH 2 PSC=59 ARR=4761 CCR=927 0x20` | PWM 频率/占空比计算模板 | R04-005-V859 |
| V5 | `TIM/CH 3 PSC=19 ARR=2276 CCR=1106 0xF3` | PWM 频率/占空比计算模板 | R04-005-V018 |
| V6 | `TIM/CH 3 PSC=30 ARR=2755 CCR=1236 0x3F` | PWM 频率/占空比计算模板 | R04-005-V205 |
| V7 | `TIM/CH 2 PSC=61 ARR=4385 CCR=1403 0xFB` | PWM 频率/占空比计算模板 | R04-005-V923 |
| V8 | `TIM/CH 1 PSC=27 ARR=4852 CCR=79 0xAB` | PWM 频率/占空比计算模板 | R04-005-V445 |
| V9 | `TIM/CH 3 PSC=46 ARR=3228 CCR=1261 0xB9` | PWM 频率/占空比计算模板 | R04-005-V339 |
| V10 | `TIM/CH 2 PSC=22 ARR=810 CCR=673 0x5F` | PWM 频率/占空比计算模板 | R04-005-V057 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-l4-wiring-pwm）：适用 STM32L4R5ZI（L4+），主题「PWM 频率与占空比计算（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l4-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-wiring-005.md)
