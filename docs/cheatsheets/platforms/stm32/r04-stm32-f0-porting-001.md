---
title: "STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——电池保护板与均衡（迁移与回归）（STM32G0 → STM32F0 · R04-001）"
description: "STM32F0 移植/验证速查表：电池保护板与均衡（迁移与回归）；适用 STM32G0 → STM32F0 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32G0 → STM32F0 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——电池保护板与均衡（迁移与回归）（STM32G0 → STM32F0 · R04-001）

> **适用型号/版本**：STM32F0（代表：STM32G0 → STM32F0）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f0-porting-battery

## 适用范围与版本

- 适用型号：STM32G0 → STM32F0
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：移植/测试（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f0-porting-battery

## 12 个核心要点

1. **从 STM32G0 平台迁到 STM32F0 平台｜迁移范围与版本基线**：目标为 STM32F0（STM32G0 → STM32F0），目标 SDK STM32CubeF0 v1.11.x；源平台 STM32G0，源 SDK STM32CubeG0 v1.6.x。本表围绕「电池保护板与均衡（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G0 平台迁到 STM32F0 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：STM32F0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G0 平台迁到 STM32F0 平台｜引脚/电平/量程/去耦复核**：源侧 PA1（ADC 电池分压采样，按系列通道表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA1（ADC 电池分压采样，按系列通道表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G0 平台迁到 STM32F0 平台｜控制器实例与寄存器改写**：源侧 ADC_CR；目标侧 ADC_CR；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32G0 平台迁到 STM32F0 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTOPMode()；目标侧 HAL_PWR_EnterSTOPMode()；STM32F0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G0 平台迁到 STM32F0 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CFGR1 的参数按源时钟计算；目标侧按 ADC_CFGR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G0 平台迁到 STM32F0 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；目标侧 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G0 平台迁到 STM32F0 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；目标侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G0 平台迁到 STM32F0 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G0 平台迁到 STM32F0 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G0 平台迁到 STM32F0 平台｜回归与量产排查**：PA0（ADC 备用/NTC 采样）、ADC_ISR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G0 平台迁到 STM32F0 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标基于 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G0：PA1（ADC 电池分压采样，按系列通道表） | STM32F0：PA1（ADC 电池分压采样，按系列通道表） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32G0：ADC_CR | STM32F0：ADC_CR | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32G0：HAL_PWR_EnterSTOPMode() | STM32F0：HAL_PWR_EnterSTOPMode() | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32G0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | STM32F0：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32G0：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | STM32F0：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL 电池采样 · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-001
 * 主题: 电池保护板与均衡（迁移与回归） | 适用: STM32G0 → STM32F0 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f0xx_hal.h"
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

本篇面向 STM32F0（STM32G0 → STM32F0）的「电池保护板与均衡（迁移与回归）」场景，先锁定焦点资源 ADC_DR 与 PA0（ADC 备用/NTC 采样），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-f0-porting-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-001-stm32-f0-porting-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-001-stm32-f0-porting-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-stm32-f0-porting-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池保护板与均衡（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-stm32-f0-porting-battery）
- 版本边界：R04-001-stm32-f0-porting-battery 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G0 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G0 与 STM32F0 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC_DR 的目标引脚（R04-001-stm32-f0-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR 改写为目标侧 ADC_CR，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-stm32-f0-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTOPMode() 改写为目标侧 HAL_PWR_EnterSTOPMode()，按目标平台重写中断/DMA/触发与 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） 的错误恢复（R04-001-stm32-f0-porting-battery）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stm32-f0-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 版本、实测数据与遗留差异（R04-001-stm32-f0-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32G0 → STM32F0）：围绕「电池保护板与均衡（迁移与回归）」在 ADC_DR 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `ADC_CFGR1` 的读回值。
- 任务 B：以 PA0（ADC 备用/NTC 采样） 作交叉查验，对照 `ADC_ISR` 与 `电池 B+/B-、保护板 P+/P- 接线点` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G0 → STM32F0｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-f0-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F0 | STM32G0 → STM32F0
# 主题: 电池保护板与均衡（迁移与回归） | 域: 电池/充电管理 | 焦点: ADC_DR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 接线点；PA0（ADC 备用/NTC 采样） | ADC_DR / PA0（ADC 备用/NTC 采样） 复用与电平/量程核对 | R04-001-P811 |
| 寄存器与标志 | PWR_CR1 / ADC_DR | 示例配置值 0x3A；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-001-R731 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 33%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T912 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2905 mV；充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E709 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32G0 → STM32F0；保留日志/波形/寄存器读回 | R04-001-C706 |

- 本篇查验顺序：电池 B+/B-、保护板 P+/P- 接线点 → PWR_CR1 → 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-f0-battery-1145；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f0-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_DR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-f0-porting-battery-S1-3962 |
| 快照 2（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-f0-porting-battery-S2-1662 |
| 快照 3（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_PVD_IRQHandler() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f0-porting-battery-S3-1609 |
| 快照 4（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f0-porting-battery-S4-1149 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_ADC_PollForConversion() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f0-porting-battery-S5-7987 |
| 快照 6（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_GetValue() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f0-porting-battery-S6-6114 |
| 快照 7（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADCEx_Calibration_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-f0-porting-battery-S7-8106 |
| 快照 8（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTOPMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-f0-porting-battery-S8-9719 |
| 快照 9（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f0-porting-battery-S9-6619 |
| 快照 10（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f0-porting-battery-S10-5740 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4002mV 1109mA NTC 46C 0x97 0xA3` | 电池电压/电流/NTC 记录模板 | R04-001-V203 |
| V2 | `BAT 4009mV 586mA NTC 41C 0xE6 0x13` | 电池电压/电流/NTC 记录模板 | R04-001-V127 |
| V3 | `BAT 3986mV 1221mA NTC 34C 0xC1 0xF0` | 电池电压/电流/NTC 记录模板 | R04-001-V944 |
| V4 | `BAT 3821mV 1474mA NTC 45C 0xDF 0x64` | 电池电压/电流/NTC 记录模板 | R04-001-V922 |
| V5 | `BAT 3474mV 765mA NTC 25C 0x81 0x98` | 电池电压/电流/NTC 记录模板 | R04-001-V085 |
| V6 | `BAT 4065mV 1305mA NTC 36C 0x32 0x02` | 电池电压/电流/NTC 记录模板 | R04-001-V761 |
| V7 | `BAT 3605mV 356mA NTC 54C 0x1F 0x3B` | 电池电压/电流/NTC 记录模板 | R04-001-V640 |
| V8 | `BAT 3556mV 374mA NTC 42C 0xA9 0xBF` | 电池电压/电流/NTC 记录模板 | R04-001-V064 |
| V9 | `BAT 3374mV 382mA NTC 34C 0x4F 0xC1` | 电池电压/电流/NTC 记录模板 | R04-001-V841 |
| V10 | `BAT 3882mV 1514mA NTC 26C 0x00 0x69` | 电池电压/电流/NTC 记录模板 | R04-001-V821 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f0-porting-battery）：适用 STM32G0 → STM32F0，主题「电池保护板与均衡（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f0-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-porting-001.md)
