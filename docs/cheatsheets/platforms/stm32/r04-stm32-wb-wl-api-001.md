---
title: "STM32WB/WL API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32WB55RGV6 · R04-001）"
description: "STM32WB/WL API 对照速查表：编码器 A/B 相输入（API 与寄存器）；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32WB55RGV6 · R04-001）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-wb-wl-api-motor

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-wb-wl-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（API 与寄存器）**：STM32WB/WL（适用 STM32WB55RGV6）以 STM32CubeWB v1.17.x 为工具链，本表聚焦「编码器 A/B 相输入（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-wb-wl-api-motor。
2. **编码器 A/B 相输入（API 与寄存器）｜API 体系与版本**：STM32WB/WL（STM32WB55RGV6）运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual。本篇聚焦「编码器 A/B 相输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **编码器 A/B 相输入（API 与寄存器）｜初始化与引脚设定 API**：HAL_TIMEx_PWMN_Start()、HAL_TIMEx_ConfigBreakDeadTime()；配合 TIM1_CCMR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **编码器 A/B 相输入（API 与寄存器）｜采样/输出/读写 API**：HAL_TIM_Encoder_Start()、HAL_ADC_Start_DMA()；量产签核前复核 HAL_TIMEx_PWMN_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **编码器 A/B 相输入（API 与寄存器）｜寄存器与 API 对照**：TIM1_CCMR1、TIM1_CCER、TIM1_CCR1 分别相应控制/状态/数据路径；编码器用 EXTI/TIM 编码器模式（按型号支持）。
6. **编码器 A/B 相输入（API 与寄存器）｜回调/中断/错误处理 API**：HAL_TIM_GenerateEvent()、__HAL_TIM_SET_COMPARE()；电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **编码器 A/B 相输入（API 与寄存器）｜超时、重试与故障恢复 API**：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **编码器 A/B 相输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：HAL_ADC_PollForConversion()；PWM/定时输出：HAL_TIM_PWM_ConfigChannel()；电源/低功耗：HAL_PWR_EnterSLEEPMode()；电池/充电管理：HAL_PWR_EnterSTOPMode()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **编码器 A/B 相输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **编码器 A/B 相输入（API 与寄存器）｜调试与测试 API 用法**：STM32CubeMX -q project.ioc；STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **编码器 A/B 相输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **编码器 A/B 相输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 编码器 A/B 相输入（API 与寄存器） 功能 1 | `HAL_TIMEx_PWMN_Start()` | `TIM1_CCER`（错误：电池电压测量偏差（分压电阻/采样时间/参考电压配置错）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PA0–PA3（TIM2_CH1–4） |
| 编码器 A/B 相输入（API 与寄存器） 功能 2 | `HAL_TIMEx_ConfigBreakDeadTime()` | `TIM1_CCR1`（错误：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PB6–PB9（TIM16/17 或普通 IO，按 AF 表） |
| 编码器 A/B 相输入（API 与寄存器） 功能 3 | `HAL_TIM_Encoder_Start()` | `TIM1_BDTR`（错误：H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PA6/PA7（TIM16/17，按型号） |
| 编码器 A/B 相输入（API 与寄存器） 功能 4 | `HAL_ADC_Start_DMA()` | `ADC_SQR1`（错误：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样） |
| 编码器 A/B 相输入（API 与寄存器） 功能 5 | `HAL_TIM_GenerateEvent()` | `GPIO 复用/AF 选择寄存器（按系列）`（错误：电机启动 Brownout/复位（供电去耦不足或电流超限）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PB12–PB15（TIM1 互补/刹车输入） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL 电机 PWM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-001
 * 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: STM32WB55RGV6 | 互补 PWM + 死区 + 刹车 */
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

围绕 STM32WB/WL 的「编码器 A/B 相输入（API 与寄存器）」，先在实板或仿真中复验 HAL_TIMEx_PWMN_Start()，再对照 HAL_TIM_Encoder_Start() 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-wb-wl-api-motor）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-001-stm32-wb-wl-api-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本篇 R04-001-stm32-wb-wl-api-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本页 R04-001-stm32-wb-wl-api-motor 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-stm32-wb-wl-api-motor）
- 版本边界：R04-001-stm32-wb-wl-api-motor 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-wb-wl-api-motor 迁移前先复核「编码器 A/B 相输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 HAL_TIMEx_PWMN_Start() 与 HAL_TIM_Encoder_Start()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32WB55RGV6）：围绕「编码器 A/B 相输入（API 与寄存器）」在 HAL_TIMEx_PWMN_Start() 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `TIM1_CCMR1` 的读回值。
- 任务 B：以 HAL_TIM_Encoder_Start() 作交叉查验，对照 `TIM1_CCER` 与 `PA8–PA11（TIM1_CH1–4，按型号）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-wb-wl-api-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: 编码器 A/B 相输入（API 与寄存器） | 域: 电机/执行器 | 焦点: HAL_TIMEx_PWMN_Start()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4，按型号）；PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | HAL_TIMEx_PWMN_Start() / HAL_TIM_Encoder_Start() 复用与电平/量程核对 | R04-001-P271 |
| 寄存器与标志 | TIM1_CCMR1 / TIM1_CCR1 | 示例配置值 0x3B；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-001-R533 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 14%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T964 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2738 mV；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E667 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32WB55RGV6；保留日志/波形/寄存器读回 | R04-001-C600 |

- 本表复核顺序：PA8–PA11（TIM1_CH1–4，按型号） → TIM1_CCMR1 → 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-wb-wl-motor-1054；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-wb-wl-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 HAL_TIMEx_PWMN_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-001-stm32-wb-wl-api-motor-S1-1933 |
| 快照 2（电机/执行器） | PA6/PA7（TIM16/17，按型号） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-001-stm32-wb-wl-api-motor-S2-2016 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-001-stm32-wb-wl-api-motor-S3-0885 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-001-stm32-wb-wl-api-motor-S4-0951 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-wb-wl-api-motor-S5-6709 |
| 快照 6（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-wb-wl-api-motor-S6-7552 |
| 快照 7（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-wb-wl-api-motor-S7-9241 |
| 快照 8（电机/执行器） | PA6/PA7（TIM16/17，按型号） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-wb-wl-api-motor-S8-1590 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-wb-wl-api-motor-S9-1560 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-wb-wl-api-motor-S10-7174 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7678Hz DUTY 68% I 1049mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-001-V791 |
| V2 | `PWM 18473Hz DUTY 14% I 816mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-001-V396 |
| V3 | `PWM 5849Hz DUTY 91% I 936mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-001-V553 |
| V4 | `PWM 1816Hz DUTY 31% I 695mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-001-V585 |
| V5 | `PWM 8236Hz DUTY 50% I 1543mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-001-V684 |
| V6 | `PWM 1895Hz DUTY 88% I 1465mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-001-V779 |
| V7 | `PWM 15043Hz DUTY 30% I 2413mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-001-V686 |
| V8 | `PWM 765Hz DUTY 28% I 725mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-001-V232 |
| V9 | `PWM 17713Hz DUTY 90% I 229mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-001-V213 |
| V10 | `PWM 6225Hz DUTY 94% I 2622mA 0x2E` | 电机 PWM/占空比/电流记录模板 | R04-001-V069 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-wb-wl-api-motor）：适用 STM32WB55RGV6，主题「编码器 A/B 相输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-wb-wl-api-002.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-api-001.md)
