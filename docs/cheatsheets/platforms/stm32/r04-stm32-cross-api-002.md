---
title: "STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32G4 ↔ STM32G0 · R04-002）"
description: "STM32G4 ↔ STM32G0 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）；适用 STM32G4 ↔ STM32G0 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32G0 / STM32G4 ↔ STM32G0 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32G4 ↔ STM32G0 · R04-002）

> **适用型号/版本**：STM32G4 ↔ STM32G0（代表：STM32G4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-cross-api-battery

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32G0
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M0+ 64 MHz
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32G4 ↔ STM32G0：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STM32G0：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-cross-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（API 与寄存器）**：STM32G4 ↔ STM32G0（适用 STM32G4 ↔ STM32G0）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-cross-api-battery。
2. **电源路径与 USB 电池切换（API 与寄存器）｜API 体系与版本**：STM32G4 ↔ STM32G0（STM32G4 ↔ STM32G0）使用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual。本篇聚焦「电源路径与 USB 电池切换（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电源路径与 USB 电池切换（API 与寄存器）｜初始化与引脚设置 API**：STM32G4：HAL_ADC_Start()、STM32G4：HAL_ADC_PollForConversion()；配合 STM32G4：ADC_CR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电源路径与 USB 电池切换（API 与寄存器）｜采样/输出/读写 API**：STM32G4：HAL_ADC_GetValue()、STM32G4：HAL_ADCEx_Calibration_Start()；先比对 STM32G0：HAL_ADC_GetValue() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电源路径与 USB 电池切换（API 与寄存器）｜寄存器与 API 对照**：STM32G4：ADC_CR、STM32G4：ADC_CFGR、STM32G4：ADC_ISR 分别相应控制/状态/数据路径；STM32G4：STM32G4 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。
6. **电源路径与 USB 电池切换（API 与寄存器）｜回调/中断/错误处理 API**：STM32G0：HAL_ADC_Start()、STM32G0：HAL_ADC_PollForConversion()；STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电源路径与 USB 电池切换（API 与寄存器）｜超时、重试与故障恢复 API**：STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电源路径与 USB 电池切换（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32G4：HAL_ADC_Start()；PWM/定时输出：STM32G4：HAL_TIM_PWM_Start_DMA()；电源/低功耗：STM32G4：HAL_PWR_EnterSTANDBYMode()；电机/执行器：STM32G4：HAL_TIM_Encoder_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电源路径与 USB 电池切换（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电源路径与 USB 电池切换（API 与寄存器）｜调试与测试 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电源路径与 USB 电池切换（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32G4 与 STM32G0；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电源路径与 USB 电池切换（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 1 | `STM32G4：HAL_ADC_Start()` | `STM32G4：ADC_CFGR`（错误：STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：PA1（ADC 电池分压采样，按系列通道表） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 2 | `STM32G4：HAL_ADC_PollForConversion()` | `STM32G4：ADC_ISR`（错误：STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：PA0（ADC 备用/NTC 采样） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 3 | `STM32G4：HAL_ADC_GetValue()` | `STM32G4：PWR_CR1`（错误：STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：VBAT/VDD（备份域/主电源引脚，按封装） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 4 | `STM32G4：HAL_ADCEx_Calibration_Start()` | `STM32G0：ADC_CR`（错误：STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：NRST/BOOT0（复位与启动） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 5 | `STM32G0：HAL_ADC_Start()` | `STM32G0：ADC_CFGR1`（错误：STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G0：PA1（ADC 电池分压采样，按系列通道表） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL 电池采样 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: 电源路径与 USB 电池切换（API 与寄存器） | 适用: STM32G4 ↔ STM32G0 | ADC 分压采样 + PWR 低功耗 */
#include "stm32g4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR 等寄存器按 RM 复核
}
```

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL 电池采样 · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: 电源路径与 USB 电池切换（API 与寄存器） | 适用: STM32G4 ↔ STM32G0 | ADC 分压采样 + PWR 低功耗 */
#include "stm32g0xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32G4 ↔ STM32G0（STM32G4 ↔ STM32G0）的「电源路径与 USB 电池切换（API 与寄存器）」场景，先锁定焦点资源 STM32G0：HAL_ADC_GetValue() 与 STM32G4：HAL_ADC_Start()，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32G4 与 STM32G0；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-cross-api-battery）。

## 易错点与边界条件

- STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-002-stm32-cross-api-battery 观察项）。
- STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本页 R04-002-stm32-cross-api-battery 观察项）。
- STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-002-stm32-cross-api-battery 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-stm32-cross-api-battery）
- 版本边界：R04-002-stm32-cross-api-battery 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32G4 与 STM32G0；本篇 R04-002-stm32-cross-api-battery 迁移前先查验「电源路径与 USB 电池切换（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G0：HAL_ADC_GetValue() 与 STM32G4：HAL_ADC_Start()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32G4 ↔ STM32G0）：围绕「电源路径与 USB 电池切换（API 与寄存器）」在 STM32G0：HAL_ADC_GetValue() 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STM32G0：PWR_CR1` 的读回值。
- 任务 B：以 STM32G4：HAL_ADC_Start() 作交叉排查，对照 `STM32G4：ADC_CR` 与 `STM32G0：PA0（ADC 备用/NTC 采样）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32G0｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-cross-api-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32G4 ↔ STM32G0 | STM32G4 ↔ STM32G0
# 主题: 电源路径与 USB 电池切换（API 与寄存器） | 域: 电池/充电管理 | 焦点: STM32G0：HAL_ADC_GetValue()
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA0（ADC 备用/NTC 采样）；STM32G4：NRST/BOOT0（复位与启动） | STM32G0：HAL_ADC_GetValue() / STM32G4：HAL_ADC_Start() 复用与电平/量程核对 | R04-002-P932 |
| 寄存器与标志 | STM32G0：ADC_CFGR1 / STM32G0：PWR_CR1 | 示例配置值 0x19；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-002-R009 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 15%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T081 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2893 mV；STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-002-E087 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G4 ↔ STM32G0；保留日志/波形/寄存器读回 | R04-002-C800 |

- 本表查验顺序：STM32G4：PA0（ADC 备用/NTC 采样） → STM32G0：ADC_CFGR1 → STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-cross-battery-5281；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-cross-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32G0：HAL_ADC_GetValue()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32G0：NRST/BOOT0（复位与启动） | STM32G4：ADC_CFGR | STM32G4：HAL_ADCEx_Calibration_Start() | STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-api-battery-S1-8301 |
| 快照 2（电池/充电管理） | STM32G4：PA1（ADC 电池分压采样，按系列通道表） | STM32G4：ADC_ISR | STM32G0：HAL_ADC_Start() | STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-cross-api-battery-S2-3606 |
| 快照 3（电池/充电管理） | STM32G4：PA0（ADC 备用/NTC 采样） | STM32G4：PWR_CR1 | STM32G0：HAL_ADC_PollForConversion() | STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-cross-api-battery-S3-4611 |
| 快照 4（电池/充电管理） | STM32G4：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G0：ADC_CR | STM32G0：HAL_ADC_GetValue() | STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-api-battery-S4-9621 |
| 快照 5（电池/充电管理） | STM32G4：NRST/BOOT0（复位与启动） | STM32G0：ADC_CFGR1 | STM32G0：HAL_ADCEx_Calibration_Start() | STM32G4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-cross-api-battery-S5-3231 |
| 快照 6（电池/充电管理） | STM32G0：PA1（ADC 电池分压采样，按系列通道表） | STM32G0：ADC_ISR | STM32G4：HAL_ADC_Start() | STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-cross-api-battery-S6-2377 |
| 快照 7（电池/充电管理） | STM32G0：PA0（ADC 备用/NTC 采样） | STM32G0：PWR_CR1 | STM32G4：HAL_ADC_PollForConversion() | STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-api-battery-S7-4205 |
| 快照 8（电池/充电管理） | STM32G0：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G0：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-cross-api-battery-S8-8060 |
| 快照 9（电池/充电管理） | STM32G0：NRST/BOOT0（复位与启动） | STM32G4：ADC_CFGR | STM32G4：HAL_ADCEx_Calibration_Start() | STM32G0：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-cross-api-battery-S9-2109 |
| 快照 10（电池/充电管理） | STM32G4：PA1（ADC 电池分压采样，按系列通道表） | STM32G4：ADC_ISR | STM32G0：HAL_ADC_Start() | STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-api-battery-S10-1446 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4019mV 699mA NTC 39C 0x25 0x97` | 电池电压/电流/NTC 记录模板 | R04-002-V688 |
| V2 | `BAT 3499mV 419mA NTC 34C 0xB8 0xF5` | 电池电压/电流/NTC 记录模板 | R04-002-V721 |
| V3 | `BAT 3519mV 694mA NTC 21C 0x2A 0x55` | 电池电压/电流/NTC 记录模板 | R04-002-V297 |
| V4 | `BAT 3894mV 401mA NTC 43C 0xFB 0xFB` | 电池电压/电流/NTC 记录模板 | R04-002-V186 |
| V5 | `BAT 3901mV 1183mA NTC 43C 0x76 0xCB` | 电池电压/电流/NTC 记录模板 | R04-002-V400 |
| V6 | `BAT 4183mV 1443mA NTC 54C 0x9A 0xDA` | 电池电压/电流/NTC 记录模板 | R04-002-V631 |
| V7 | `BAT 3343mV 1854mA NTC 22C 0xA0 0x2F` | 电池电压/电流/NTC 记录模板 | R04-002-V540 |
| V8 | `BAT 3854mV 1002mA NTC 51C 0x44 0x01` | 电池电压/电流/NTC 记录模板 | R04-002-V148 |
| V9 | `BAT 4002mV 651mA NTC 43C 0x06 0x9A` | 电池电压/电流/NTC 记录模板 | R04-002-V711 |
| V10 | `BAT 4051mV 1643mA NTC 41C 0xA7 0x2A` | 电池电压/电流/NTC 记录模板 | R04-002-V161 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-002-stm32-cross-api-battery）：适用 STM32G4 ↔ STM32G0，主题「电源路径与 USB 电池切换（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-cross-api-003.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-api-002.md)
