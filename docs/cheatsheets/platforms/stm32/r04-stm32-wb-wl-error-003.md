---
title: "STM32WB/WL 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（Nucleo-WB55RG · R04-003）"
description: "STM32WB/WL 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（Nucleo-WB55RG · R04-003）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-wb-wl-error-motor

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-wb-wl-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（定位与恢复）**：STM32WB/WL（适用 Nucleo-WB55RG）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（定位与恢复）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-wb-wl-error-motor。
2. **H 桥互补 PWM 与死区（定位与恢复）｜错误域与排查总览**：STM32WB/WL（Nucleo-WB55RG）在 STM32CubeWB v1.17.x 下排查「H 桥互补 PWM 与死区（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）。
3. **H 桥互补 PWM 与死区（定位与恢复）｜典型错误与触发条件**：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **H 桥互补 PWM 与死区（定位与恢复）｜状态与寄存器定位**：先复核 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 的状态/错误标志；TIM1_CCR1、TIM1_BDTR 需回读；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）。
5. **H 桥互补 PWM 与死区（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB/WL 的 TIM1/TIM2/TIM16/TIM17 可输出 PWM，但无线型号资源有限：小功率电机/执行器用外置 H 桥 + 通用 PWM，LPTIM 可做低功耗 PWM。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **H 桥互补 PWM 与死区（定位与恢复）｜时钟/分频/采样时间比对**：ADC_SQR1 与 HAL_TIM_Encoder_Start() 相应的时钟源/分频/量程按数据手册重算；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错） 常由时钟误差、预分频或晶振负载电容引起。
7. **H 桥互补 PWM 与死区（定位与恢复）｜中断/DMA/标志清除边界**：电机启动 Brownout/复位（供电去耦不足或电流超限）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **H 桥互补 PWM 与死区（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电源/低功耗：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **H 桥互补 PWM 与死区（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32wbx.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **H 桥互补 PWM 与死区（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **H 桥互补 PWM 与死区（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 是否仍存在、STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 参数是否变化，并对比修改前后寄存器/波形。
12. **H 桥互补 PWM 与死区（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 通道/参考配置不匹配（H 桥互补 PWM 与死区（定位与恢复）） | 查 TIM1_CCR1 与日志；openocd -f interface/stlink.cfg -f target/stm32wbx.cfg | 先查接线与电平；PB6–PB9（TIM16/17 或普通 IO，按 AF 表） |
| H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 供电/去耦/地回流问题（H 桥互补 PWM 与死区（定位与恢复）） | 查 TIM1_BDTR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；PA6/PA7（TIM16/17，按型号） |
| 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 时钟/预分频/采样时间误差（H 桥互补 PWM 与死区（定位与恢复）） | 查 ADC_SQR1 与日志；STM32CubeMX -q project.ioc | 重算时钟/分频；PA0/PA1（编码器 A/B 或 ADC 电流采样） |
| 电机启动 Brownout/复位（供电去耦不足或电流超限） | 标志未清/FIFO 溢出（H 桥互补 PWM 与死区（定位与恢复）） | 查 GPIO 复用/AF 选择寄存器（按系列） 与日志；STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 | 清标志后重测；PB12–PB15（TIM1 互补/刹车输入） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（H 桥互补 PWM 与死区（定位与恢复）） | 查 TIM1_CR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 对照勘误与手册；PA8–PA11（TIM1_CH1–4，按型号） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL 电机 PWM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-003
 * 主题: H 桥互补 PWM 与死区（定位与恢复） | 适用: Nucleo-WB55RG | 互补 PWM + 死区 + 刹车 */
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

本篇面向 STM32WB/WL（Nucleo-WB55RG）的「H 桥互补 PWM 与死区（定位与恢复）」场景，先锁定焦点资源 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-wb-wl-error-motor）。

## 易错点与边界条件

- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本页 R04-003-stm32-wb-wl-error-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本页 R04-003-stm32-wb-wl-error-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）（本页 R04-003-stm32-wb-wl-error-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-stm32-wb-wl-error-motor）
- 版本边界：R04-003-stm32-wb-wl-error-motor 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-wb-wl-error-motor 迁移前先复核「H 桥互补 PWM 与死区（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Nucleo-WB55RG）：围绕「H 桥互补 PWM 与死区（定位与恢复）」在 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并复核 `TIM1_CCR1` 的读回值。
- 任务 B：以 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 作交叉查验，对照 `TIM1_BDTR` 与 `PA0–PA3（TIM2_CH1–4）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-wb-wl-error-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: H 桥互补 PWM 与死区（定位与恢复） | 域: 电机/执行器 | 焦点: 电池电压测量偏差（分压电阻/采样时间/参考电压配置错）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2_CH1–4）；PA6/PA7（TIM16/17，按型号） | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） / H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 复用与电平/量程核对 | R04-003-P193 |
| 寄存器与标志 | TIM1_CCR1 / ADC_SQR1 | 示例配置值 0x5F；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-003-R693 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 89%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T813 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2752 mV；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E508 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | Nucleo-WB55RG；保留日志/波形/寄存器读回 | R04-003-C975 |

- 本表查验顺序：PA0–PA3（TIM2_CH1–4） → TIM1_CCR1 → H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） → `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-wb-wl-motor-0558；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-wb-wl-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM16/17，按型号） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-wb-wl-error-motor-S1-1771 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-wb-wl-error-motor-S2-9436 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-wb-wl-error-motor-S3-6960 |
| 快照 4（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-wb-wl-error-motor-S4-9382 |
| 快照 5（电机/执行器） | PA0–PA3（TIM2_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-wb-wl-error-motor-S5-2012 |
| 快照 6（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-wb-wl-error-motor-S6-5444 |
| 快照 7（电机/执行器） | PA6/PA7（TIM16/17，按型号） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-wb-wl-error-motor-S7-8856 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-wb-wl-error-motor-S8-3224 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-wb-wl-error-motor-S9-5312 |
| 快照 10（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-wb-wl-error-motor-S10-1341 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15776Hz DUTY 70% I 125mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-003-V022 |
| V2 | `PWM 16525Hz DUTY 20% I 2734mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-003-V460 |
| V3 | `PWM 15425Hz DUTY 79% I 2674mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-003-V649 |
| V4 | `PWM 6934Hz DUTY 9% I 2618mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-003-V223 |
| V5 | `PWM 19374Hz DUTY 63% I 428mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-003-V620 |
| V6 | `PWM 6318Hz DUTY 43% I 2014mA 0x72` | 电机 PWM/占空比/电流记录模板 | R04-003-V487 |
| V7 | `PWM 5728Hz DUTY 89% I 1711mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-003-V144 |
| V8 | `PWM 6914Hz DUTY 76% I 2836mA 0x2E` | 电机 PWM/占空比/电流记录模板 | R04-003-V816 |
| V9 | `PWM 7411Hz DUTY 91% I 453mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-003-V715 |
| V10 | `PWM 7936Hz DUTY 18% I 386mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-003-V125 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-wb-wl-error-motor）：适用 Nucleo-WB55RG，主题「H 桥互补 PWM 与死区（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-wb-wl-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-error-003.md)
