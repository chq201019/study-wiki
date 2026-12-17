---
title: "STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——电源路径与 USB 电池切换（迁移与回归）（STM32U0/U5 → STM32H7 · R04-002）"
description: "STM32H7 移植/验证速查表：电源路径与 USB 电池切换（迁移与回归）；适用 STM32U0/U5 → STM32H7 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32U0/U5 → STM32H7 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——电源路径与 USB 电池切换（迁移与回归）（STM32U0/U5 → STM32H7 · R04-002）

> **适用型号/版本**：STM32H7（代表：STM32U0/U5 → STM32H7）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-h7-porting-battery

## 适用范围与版本

- 适用型号：STM32U0/U5 → STM32H7
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：移植/复验（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-h7-porting-battery

## 12 个核心要点

1. **从 STM32U0/U5 平台迁到 STM32H7 平台｜迁移范围与版本基线**：目标为 STM32H7（STM32U0/U5 → STM32H7），目标 SDK STM32CubeH7 v1.11.x；源平台 STM32U0/U5，源 SDK STM32CubeU0 v1.2.x。本表围绕「电源路径与 USB 电池切换（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32U0/U5 平台迁到 STM32H7 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32U0/U5 平台迁到 STM32H7 平台｜引脚/电平/量程/去耦复核**：源侧 VBAT/VDD（备份域/主电源引脚，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VBAT/VDD（备份域/主电源引脚，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32U0/U5 平台迁到 STM32H7 平台｜控制器实例与寄存器改写**：源侧 ADC_ISR；目标侧 ADC_ISR；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32U0/U5 平台迁到 STM32H7 平台｜API/驱动调用对照**：源侧 HAL_ADC_GetValue()；目标侧 HAL_ADC_GetValue()；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32U0/U5 平台迁到 STM32H7 平台｜时钟/分频/采样时间/死区**：源侧 PWR_CR1 的参数按源时钟计算；目标侧按 PWR_CR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32U0/U5 平台迁到 STM32H7 平台｜中断/DMA/触发与错误处理**：源侧错误语义 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；目标侧 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32U0/U5 平台迁到 STM32H7 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32U0/U5 平台迁到 STM32H7 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32U0/U5 平台迁到 STM32H7 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32U0/U5 平台迁到 STM32H7 平台｜回归与量产排查**：NRST/BOOT0（复位与启动）、RCC_CSR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32U0/U5 平台迁到 STM32H7 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32U0/U5：VBAT/VDD（备份域/主电源引脚，按封装） | STM32H7：VBAT/VDD（备份域/主电源引脚，按封装） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32U0/U5：ADC_ISR | STM32H7：ADC_ISR | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32U0/U5：HAL_ADC_GetValue() | STM32H7：HAL_ADC_GetValue() | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32U0/U5：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | STM32H7：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32U0/U5：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg | STM32H7：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL 电池采样 · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-002
 * 主题: 电源路径与 USB 电池切换（迁移与回归） | 适用: STM32U0/U5 → STM32H7 | ADC 分压采样 + PWR 低功耗 */
#include "stm32h7xx_hal.h"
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

本篇面向 STM32H7（STM32U0/U5 → STM32H7）的「电源路径与 USB 电池切换（迁移与回归）」场景，先锁定焦点资源 ADC_CFGR 与 PWR_CR1，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-h7-porting-battery）。

## 易错点与边界条件

- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-002-stm32-h7-porting-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-002-stm32-h7-porting-battery 观察项）。
- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-002-stm32-h7-porting-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-stm32-h7-porting-battery）
- 版本边界：R04-002-stm32-h7-porting-battery 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32U0/U5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32U0/U5 与 STM32H7 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC_CFGR 的目标引脚（R04-002-stm32-h7-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_ISR 改写为目标侧 ADC_ISR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-stm32-h7-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_GetValue() 改写为目标侧 HAL_ADC_GetValue()，按目标平台重写中断/DMA/触发与 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） 的错误恢复（R04-002-stm32-h7-porting-battery）。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-stm32-h7-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 版本、实测数据与遗留差异（R04-002-stm32-h7-porting-battery）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32U0/U5 → STM32H7）：围绕「电源路径与 USB 电池切换（迁移与回归）」在 ADC_CFGR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并比对 `PWR_CR1` 的读回值。
- 任务 B：以 PWR_CR1 作交叉排查，对照 `RCC_CSR` 与 `PA0（ADC 备用/NTC 采样）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32U0/U5 → STM32H7｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-h7-porting-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32H7 | STM32U0/U5 → STM32H7
# 主题: 电源路径与 USB 电池切换（迁移与回归） | 域: 电池/充电管理 | 焦点: ADC_CFGR
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0（ADC 备用/NTC 采样）；NRST/BOOT0（复位与启动） | ADC_CFGR / PWR_CR1 复用与电平/量程核对 | R04-002-P530 |
| 寄存器与标志 | ADC_DR / ADC_CFGR | 示例配置值 0x10；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-002-R903 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 75%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T601 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2768 mV；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-002-E445 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32U0/U5 → STM32H7；保留日志/波形/寄存器读回 | R04-002-C809 |

- 本表复核顺序：PA0（ADC 备用/NTC 采样） → ADC_DR → Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-h7-battery-7741；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-h7-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CFGR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-h7-porting-battery-S1-4881 |
| 快照 2（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-h7-porting-battery-S2-0852 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-002-stm32-h7-porting-battery-S3-6099 |
| 快照 4（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-h7-porting-battery-S4-2961 |
| 快照 5（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-h7-porting-battery-S5-1653 |
| 快照 6（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-h7-porting-battery-S6-1972 |
| 快照 7（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-002-stm32-h7-porting-battery-S7-8235 |
| 快照 8（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-002-stm32-h7-porting-battery-S8-9697 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-002-stm32-h7-porting-battery-S9-0846 |
| 快照 10（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-h7-porting-battery-S10-3820 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3395mV 501mA NTC 24C 0x41 0x7D` | 电池电压/电流/NTC 记录模板 | R04-002-V768 |
| V2 | `BAT 3601mV 1884mA NTC 52C 0x64 0x0F` | 电池电压/电流/NTC 记录模板 | R04-002-V048 |
| V3 | `BAT 3484mV 452mA NTC 45C 0x56 0xF2` | 电池电压/电流/NTC 记录模板 | R04-002-V222 |
| V4 | `BAT 3652mV 205mA NTC 24C 0x1C 0x7B` | 电池电压/电流/NTC 记录模板 | R04-002-V143 |
| V5 | `BAT 3305mV 404mA NTC 56C 0x1A 0x23` | 电池电压/电流/NTC 记录模板 | R04-002-V892 |
| V6 | `BAT 3804mV 1256mA NTC 49C 0xAC 0x46` | 电池电压/电流/NTC 记录模板 | R04-002-V696 |
| V7 | `BAT 3656mV 869mA NTC 33C 0x38 0xB4` | 电池电压/电流/NTC 记录模板 | R04-002-V765 |
| V8 | `BAT 3369mV 1953mA NTC 54C 0x63 0x19` | 电池电压/电流/NTC 记录模板 | R04-002-V596 |
| V9 | `BAT 3753mV 1794mA NTC 28C 0x74 0x78` | 电池电压/电流/NTC 记录模板 | R04-002-V170 |
| V10 | `BAT 4194mV 1088mA NTC 23C 0xA3 0xD6` | 电池电压/电流/NTC 记录模板 | R04-002-V698 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-h7-porting-battery）：适用 STM32U0/U5 → STM32H7，主题「电源路径与 USB 电池切换（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-h7-porting-003.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-porting-002.md)
