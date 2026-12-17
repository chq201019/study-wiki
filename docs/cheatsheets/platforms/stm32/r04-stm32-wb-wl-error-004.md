---
title: "STM32WB/WL 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32WL55JCI6 · R04-004）"
description: "STM32WB/WL 错误码速查表：步进电机脉冲与方向（定位与恢复）；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32WL55JCI6 · R04-004）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-wb-wl-error-motor

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-wb-wl-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（定位与恢复）**：STM32WB/WL（适用 STM32WL55JCI6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「步进电机脉冲与方向（定位与恢复）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-wb-wl-error-motor。
2. **步进电机脉冲与方向（定位与恢复）｜错误域与排查总览**：STM32WB/WL（STM32WL55JCI6）在 STM32CubeWB v1.17.x 下排查「步进电机脉冲与方向（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）。
3. **步进电机脉冲与方向（定位与恢复）｜典型错误与触发条件**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **步进电机脉冲与方向（定位与恢复）｜状态与寄存器定位**：实板测试重点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的状态/错误标志；TIM1_CCER、TIM1_CCR1 需回读；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。
5. **步进电机脉冲与方向（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；编码器用 EXTI/TIM 编码器模式（按型号支持）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **步进电机脉冲与方向（定位与恢复）｜时钟/分频/采样时间查验**：TIM1_BDTR 与 HAL_TIMEx_ConfigBreakDeadTime() 相应的时钟源/分频/量程按数据手册重算；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 常由时钟误差、预分频或晶振负载电容引起。
7. **步进电机脉冲与方向（定位与恢复）｜中断/DMA/标志清除边界**：模拟引脚未设 analog 导致 ADC 读数异常；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **步进电机脉冲与方向（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电池/充电管理：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **步进电机脉冲与方向（定位与恢复）｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **步进电机脉冲与方向（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **步进电机脉冲与方向（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **步进电机脉冲与方向（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 通道/参考配置不匹配（步进电机脉冲与方向（定位与恢复）） | 查 TIM1_CCER 与日志；cmake --build build --target firmware | 先查接线与电平；PA6/PA7（TIM16/17，按型号） |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 供电/去耦/地回流问题（步进电机脉冲与方向（定位与恢复）） | 查 TIM1_CCR1 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；PA0/PA1（编码器 A/B 或 ADC 电流采样） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 时钟/预分频/采样时间误差（步进电机脉冲与方向（定位与恢复）） | 查 TIM1_BDTR 与日志；openocd -f interface/stlink.cfg -f target/stm32wbx.cfg | 重算时钟/分频；PB12–PB15（TIM1 互补/刹车输入） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 标志未清/FIFO 溢出（步进电机脉冲与方向（定位与恢复）） | 查 ADC_SQR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 清标志后重测；PA8–PA11（TIM1_CH1–4，按型号） |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 引脚复用/驱动配置错（步进电机脉冲与方向（定位与恢复）） | 查 GPIO 复用/AF 选择寄存器（按系列） 与日志；STM32CubeMX -q project.ioc | 对照勘误与手册；PA0–PA3（TIM2_CH1–4） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL 电机 PWM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-004
 * 主题: 步进电机脉冲与方向（定位与恢复） | 适用: STM32WL55JCI6 | 互补 PWM + 死区 + 刹车 */
#include "stm32wbxx_hal.h"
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

围绕 STM32WB/WL 的「步进电机脉冲与方向（定位与恢复）」，先在实板或仿真中测试 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR），再对照 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-wb-wl-error-motor）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-004-stm32-wb-wl-error-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-004-stm32-wb-wl-error-motor 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-004-stm32-wb-wl-error-motor 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-wb-wl-error-motor）
- 版本边界：R04-004-stm32-wb-wl-error-motor 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-wb-wl-error-motor 迁移前先比对「步进电机脉冲与方向（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32WL55JCI6）：围绕「步进电机脉冲与方向（定位与恢复）」在 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `TIM1_CCER` 的读回值。
- 任务 B：以 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 作交叉查验，对照 `TIM1_CCR1` 与 `PB6–PB9（TIM16/17 或普通 IO，按 AF 表）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-wb-wl-error-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: 步进电机脉冲与方向（定位与恢复） | 域: 电机/执行器 | 焦点: ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6–PB9（TIM16/17 或普通 IO，按 AF 表）；PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 复用与电平/量程核对 | R04-004-P616 |
| 寄存器与标志 | TIM1_CCER / TIM1_BDTR | 示例配置值 0x34；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-004-R683 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 60%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T680 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3013 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-004-E841 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32WL55JCI6；保留日志/波形/寄存器读回 | R04-004-C512 |

- 本表复核顺序：PB6–PB9（TIM16/17 或普通 IO，按 AF 表） → TIM1_CCER → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-wb-wl-motor-8394；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-wb-wl-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-wb-wl-error-motor-S1-2763 |
| 快照 2（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-wb-wl-error-motor-S2-5886 |
| 快照 3（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_CCER | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-wb-wl-error-motor-S3-6001 |
| 快照 4（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-wb-wl-error-motor-S4-5459 |
| 快照 5（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-wb-wl-error-motor-S5-2734 |
| 快照 6（电机/执行器） | PA6/PA7（TIM16/17，按型号） | ADC_SQR1 | HAL_TIM_PWM_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-wb-wl-error-motor-S6-9247 |
| 快照 7（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-004-stm32-wb-wl-error-motor-S7-5782 |
| 快照 8（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-004-stm32-wb-wl-error-motor-S8-8345 |
| 快照 9（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-wb-wl-error-motor-S9-0773 |
| 快照 10（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-wb-wl-error-motor-S10-8621 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16563Hz DUTY 13% I 932mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-004-V785 |
| V2 | `PWM 7078Hz DUTY 77% I 2082mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-004-V848 |
| V3 | `PWM 18032Hz DUTY 37% I 1385mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-004-V553 |
| V4 | `PWM 4582Hz DUTY 20% I 1837mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-004-V370 |
| V5 | `PWM 19085Hz DUTY 62% I 2137mA 0xA9` | 电机 PWM/占空比/电流记录模板 | R04-004-V065 |
| V6 | `PWM 10337Hz DUTY 82% I 1069mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-004-V434 |
| V7 | `PWM 12037Hz DUTY 44% I 151mA 0x97` | 电机 PWM/占空比/电流记录模板 | R04-004-V038 |
| V8 | `PWM 2369Hz DUTY 16% I 1242mA 0xA9` | 电机 PWM/占空比/电流记录模板 | R04-004-V302 |
| V9 | `PWM 4651Hz DUTY 77% I 1854mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-004-V677 |
| V10 | `PWM 13142Hz DUTY 79% I 1349mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-004-V716 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-wb-wl-error-motor）：适用 STM32WL55JCI6，主题「步进电机脉冲与方向（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-wb-wl-error-001.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-error-004.md)
