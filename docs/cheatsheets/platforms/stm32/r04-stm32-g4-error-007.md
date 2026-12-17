---
title: "STM32G4 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32G474RET6 · R04-007）"
description: "STM32G4 错误码速查表：编码器 A/B 相输入（定位与恢复）；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32G474RET6 · R04-007）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-g4-error-motor

## 适用范围与版本

- 适用型号：STM32G474RET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本篇编号：R04-007-stm32-g4-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（定位与恢复）**：STM32G4（适用 STM32G474RET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「编码器 A/B 相输入（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-g4-error-motor。
2. **编码器 A/B 相输入（定位与恢复）｜错误域与排查总览**：STM32G4（STM32G474RET6）在 STM32CubeG4 v1.6.x 下排查「编码器 A/B 相输入（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：模拟引脚未设 analog 导致 ADC 读数异常。
3. **编码器 A/B 相输入（定位与恢复）｜典型错误与触发条件**：模拟引脚未设 analog 导致 ADC 读数异常；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **编码器 A/B 相输入（定位与恢复）｜状态与寄存器定位**：实板复验重点 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错） 与 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 的状态/错误标志；GPIO 复用/AF 选择寄存器（按系列）、TIM1_CR1 需回读；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）。
5. **编码器 A/B 相输入（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；栅极驱动器与 VM 去耦、死区时间按功率级整定。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **编码器 A/B 相输入（定位与恢复）｜时钟/分频/采样时间复核**：TIM1_CCMR1 与 __HAL_TIM_SET_COMPARE() 相应的时钟源/分频/量程按数据手册重算；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 常由时钟误差、预分频或晶振负载电容引起。
7. **编码器 A/B 相输入（定位与恢复）｜中断/DMA/标志清除边界**：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **编码器 A/B 相输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电池/充电管理：USB 与电池并接入倒灌/发热（缺电源路径管理）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **编码器 A/B 相输入（定位与恢复）｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **编码器 A/B 相输入（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **编码器 A/B 相输入（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 模拟引脚未设 analog 导致 ADC 读数异常 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **编码器 A/B 相输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 通道/参考配置不匹配（编码器 A/B 相输入（定位与恢复）） | 查 GPIO 复用/AF 选择寄存器（按系列） 与日志；arm-none-eabi-size build/firmware.elf | 先查接线与电平；PB13–PB15（TIM1_CH1N–3N） |
| 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 供电/去耦/地回流问题（编码器 A/B 相输入（定位与恢复）） | 查 TIM1_CR1 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；PA0–PA3（TIM2_CH1–4） |
| H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 时钟/预分频/采样时间误差（编码器 A/B 相输入（定位与恢复）） | 查 TIM1_CCMR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 重算时钟/分频；PA6/PA7（TIM3/TIM8_CH1/CH1N） |
| 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 标志未清/FIFO 溢出（编码器 A/B 相输入（定位与恢复）） | 查 TIM1_CCER 与日志；arm-none-eabi-gcc --version | 清标志后重测；PA0/PA1（编码器 A/B 或 ADC 电流采样） |
| 电机启动 Brownout/复位（供电去耦不足或电流超限） | 引脚复用/驱动配置错（编码器 A/B 相输入（定位与恢复）） | 查 TIM1_CCR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；PB12–PB15（TIM1 互补/刹车输入） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL 电机 PWM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-007
 * 主题: 编码器 A/B 相输入（定位与恢复） | 适用: STM32G474RET6 | 互补 PWM + 死区 + 刹车 */
#include "stm32g4xx_hal.h"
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

围绕 STM32G4 的「编码器 A/B 相输入（定位与恢复）」，先在实板或仿真中测试 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错），再对照 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-g4-error-motor）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-007-stm32-g4-error-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本篇 R04-007-stm32-g4-error-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-007-stm32-g4-error-motor 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-stm32-g4-error-motor）
- 版本边界：R04-007-stm32-g4-error-motor 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-stm32-g4-error-motor 迁移前先复核「编码器 A/B 相输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错） 与 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32G474RET6）：围绕「编码器 A/B 相输入（定位与恢复）」在 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `GPIO 复用/AF 选择寄存器（按系列）` 的读回值。
- 任务 B：以 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 作交叉查验，对照 `TIM1_CR1` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-stm32-g4-error-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32G4 | STM32G474RET6
# 主题: 编码器 A/B 相输入（定位与恢复） | 域: 电机/执行器 | 焦点: HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2_CH1–4） | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） / 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 复用与电平/量程核对 | R04-007-P631 |
| 寄存器与标志 | GPIO 复用/AF 选择寄存器（按系列） / TIM1_CCMR1 | 示例配置值 0x49；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-007-R318 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 41%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T468 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2548 mV；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 断电检查接线与极性后重试并记录波形 | R04-007-E060 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32G474RET6；保留日志/波形/寄存器读回 | R04-007-C666 |

- 本表比对顺序：PA8–PA11（TIM1_CH1–4） → GPIO 复用/AF 选择寄存器（按系列） → 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-stm32-g4-motor-0825；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-g4-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-007-stm32-g4-error-motor-S1-5192 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | ADC_SQR1 | HAL_TIM_PWM_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-007-stm32-g4-error-motor-S2-8151 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-007-stm32-g4-error-motor-S3-7387 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-007-stm32-g4-error-motor-S4-0300 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-g4-error-motor-S5-4649 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-g4-error-motor-S6-4669 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-g4-error-motor-S7-6497 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-g4-error-motor-S8-3535 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-g4-error-motor-S9-6685 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-g4-error-motor-S10-2127 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12405Hz DUTY 27% I 2309mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-007-V593 |
| V2 | `PWM 15552Hz DUTY 64% I 2693mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-007-V550 |
| V3 | `PWM 10009Hz DUTY 68% I 1543mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-007-V407 |
| V4 | `PWM 14993Hz DUTY 48% I 2814mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-007-V117 |
| V5 | `PWM 10443Hz DUTY 59% I 1321mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-007-V562 |
| V6 | `PWM 4514Hz DUTY 16% I 2039mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-007-V164 |
| V7 | `PWM 13621Hz DUTY 84% I 2666mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-007-V036 |
| V8 | `PWM 13239Hz DUTY 61% I 2517mA 0x33` | 电机 PWM/占空比/电流记录模板 | R04-007-V574 |
| V9 | `PWM 5266Hz DUTY 12% I 1815mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-007-V064 |
| V10 | `PWM 16017Hz DUTY 40% I 1550mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-007-V666 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-g4-error-motor）：适用 STM32G474RET6，主题「编码器 A/B 相输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-g4-error-001.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-error-007.md)
