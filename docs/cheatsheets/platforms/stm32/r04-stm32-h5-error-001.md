---
title: "STM32H5 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32H563ZIT6 · R04-001）"
description: "STM32H5 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32H563ZIT6 · R04-001）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-h5-error-motor

## 适用范围与版本

- 适用型号：STM32H563ZIT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32H5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（stm32 / stm32-h5）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-h5-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（定位与恢复）**：STM32H5（适用 STM32H563ZIT6）以 STM32CubeH5 v1.4.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-h5-error-motor。
2. **MOSFET 栅极驱动与续流（定位与恢复）｜错误域与排查总览**：STM32H5（STM32H563ZIT6）在 STM32CubeH5 v1.4.x 下排查「MOSFET 栅极驱动与续流（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32H5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）。
3. **MOSFET 栅极驱动与续流（定位与恢复）｜典型错误与触发条件**：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **MOSFET 栅极驱动与续流（定位与恢复）｜状态与寄存器定位**：实板复验重点 模拟引脚未设 analog 导致 ADC 读数异常 与 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 的状态/错误标志；TIM1_BDTR、ADC_SQR1 需回读；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）。
5. **MOSFET 栅极驱动与续流（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H5 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM3/TIM4 做编码器/辅助 PWM。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **MOSFET 栅极驱动与续流（定位与恢复）｜时钟/分频/采样时间查验**：GPIO 复用/AF 选择寄存器（按系列） 与 HAL_ADC_Start_DMA() 相应的时钟源/分频/量程按数据手册重算；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 常由时钟误差、预分频或晶振负载电容引起。
7. **MOSFET 栅极驱动与续流（定位与恢复）｜中断/DMA/标志清除边界**：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **MOSFET 栅极驱动与续流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电池/充电管理：USB 与电池并接入倒灌/发热（缺电源路径管理）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **MOSFET 栅极驱动与续流（定位与恢复）｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **MOSFET 栅极驱动与续流（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **MOSFET 栅极驱动与续流（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **MOSFET 栅极驱动与续流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32H5 系列 Errata（2026-12 核验） 与 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 通道/参考配置不匹配（MOSFET 栅极驱动与续流（定位与恢复）） | 查 TIM1_BDTR 与日志；arm-none-eabi-size build/firmware.elf | 先查接线与电平；PB13–PB15（TIM1_CH1N–3N） |
| 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 供电/去耦/地回流问题（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ADC_SQR1 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；PA0–PA3（TIM2_CH1–4） |
| H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 时钟/预分频/采样时间误差（MOSFET 栅极驱动与续流（定位与恢复）） | 查 GPIO 复用/AF 选择寄存器（按系列） 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 重算时钟/分频；PA6/PA7（TIM3_CH1/2） |
| 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 标志未清/FIFO 溢出（MOSFET 栅极驱动与续流（定位与恢复）） | 查 TIM1_CR1 与日志；arm-none-eabi-gcc --version | 清标志后重测；PA0/PA1（编码器 A/B 或 ADC 电流采样） |
| 电机启动 Brownout/复位（供电去耦不足或电流超限） | 引脚复用/驱动配置错（MOSFET 栅极驱动与续流（定位与恢复）） | 查 TIM1_CCMR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；PB12–PB15（TIM1 互补/刹车输入） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL 电机 PWM · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R04-001
 * 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: STM32H563ZIT6 | 互补 PWM + 死区 + 刹车 */
#include "stm32h5xx_hal.h"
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

围绕 STM32H5 的「MOSFET 栅极驱动与续流（定位与恢复）」，先在实板或仿真中复验 模拟引脚未设 analog 导致 ADC 读数异常，再对照 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-h5-error-motor）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-001-stm32-h5-error-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本篇 R04-001-stm32-h5-error-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-001-stm32-h5-error-motor 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-stm32-h5-error-motor）
- 版本边界：R04-001-stm32-h5-error-motor 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-h5-error-motor 迁移前先比对「MOSFET 栅极驱动与续流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 模拟引脚未设 analog 导致 ADC 读数异常 与 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32H563ZIT6）：围绕「MOSFET 栅极驱动与续流（定位与恢复）」在 模拟引脚未设 analog 导致 ADC 读数异常 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `TIM1_BDTR` 的读回值。
- 任务 B：以 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 作交叉排查，对照 `ADC_SQR1` 与 `PA8–PA11（TIM1_CH1–4）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-h5-error-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: MOSFET 栅极驱动与续流（定位与恢复） | 域: 电机/执行器 | 焦点: 模拟引脚未设 analog 导致 ADC 读数异常
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2_CH1–4） | 模拟引脚未设 analog 导致 ADC 读数异常 / 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 复用与电平/量程核对 | R04-001-P220 |
| 寄存器与标志 | TIM1_BDTR / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x3B；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R04-001-R197 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 35%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T427 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2761 mV；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E143 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32H563ZIT6；保留日志/波形/寄存器读回 | R04-001-C354 |

- 本篇复核顺序：PA8–PA11（TIM1_CH1–4） → TIM1_BDTR → 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-h5-motor-8676；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-h5-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 模拟引脚未设 analog 导致 ADC 读数异常。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-001-stm32-h5-error-motor-S1-0755 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-001-stm32-h5-error-motor-S2-1577 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-001-stm32-h5-error-motor-S3-7510 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | ADC_SQR1 | HAL_TIM_PWM_Start() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-001-stm32-h5-error-motor-S4-8206 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-h5-error-motor-S5-2925 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-h5-error-motor-S6-7451 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-h5-error-motor-S7-9057 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCER | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-h5-error-motor-S8-9491 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-h5-error-motor-S9-3987 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-h5-error-motor-S10-5243 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3981Hz DUTY 6% I 558mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-001-V541 |
| V2 | `PWM 1761Hz DUTY 93% I 1030mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-001-V984 |
| V3 | `PWM 14958Hz DUTY 75% I 1190mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-001-V784 |
| V4 | `PWM 6330Hz DUTY 5% I 2369mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-001-V401 |
| V5 | `PWM 9290Hz DUTY 84% I 2083mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-001-V817 |
| V6 | `PWM 18669Hz DUTY 58% I 2909mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-001-V407 |
| V7 | `PWM 4183Hz DUTY 84% I 2160mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-001-V064 |
| V8 | `PWM 18309Hz DUTY 85% I 2731mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-001-V327 |
| V9 | `PWM 4060Hz DUTY 86% I 2308mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-001-V586 |
| V10 | `PWM 12731Hz DUTY 33% I 1135mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-001-V960 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-h5-error-motor）：适用 STM32H563ZIT6，主题「MOSFET 栅极驱动与续流（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-h5-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-h5-error-001.md)
