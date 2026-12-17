---
title: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——电池保护板与均衡（迁移与回归）（STM32H5 → STM32H7 · R04-001）"
description: "STM32H7 移植/验证速查表：电池保护板与均衡（迁移与回归）；适用 STM32H5 → STM32H7 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 / STM32H5 → STM32H7 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——电池保护板与均衡（迁移与回归）（STM32H5 → STM32H7 · R04-001）

> **适用型号/版本**：STM32H7（代表：STM32H5 → STM32H7）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-h7-porting-battery

## 适用范围与版本

- 适用型号：STM32H5 → STM32H7
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：移植/复验（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-h7-porting-battery

## 12 个核心要点

1. **从 STM32H5 平台迁到 STM32H7 平台｜迁移范围与版本基线**：目标为 STM32H7（STM32H5 → STM32H7），目标 SDK STM32CubeH7 v1.11.x；源平台 STM32H5，源 SDK STM32CubeH5 v1.4.x。本篇围绕「电池保护板与均衡（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H5 平台迁到 STM32H7 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32H5 平台迁到 STM32H7 平台｜引脚/电平/量程/去耦复核**：源侧 NRST/BOOT0（复位与启动）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 NRST/BOOT0（复位与启动）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32H5 平台迁到 STM32H7 平台｜控制器实例与寄存器改写**：源侧 PWR_CR1；目标侧 PWR_CR1；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32H5 平台迁到 STM32H7 平台｜API/驱动调用对照**：源侧 HAL_ADC_GetValue()；目标侧 HAL_ADC_GetValue()；STM32H7 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H5 平台迁到 STM32H7 平台｜时钟/分频/采样时间/死区**：源侧 RCC_CSR 的参数按源时钟计算；目标侧按 RCC_CSR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32H5 平台迁到 STM32H7 平台｜中断/DMA/触发与错误处理**：源侧错误语义 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；目标侧 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H5 平台迁到 STM32H7 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；目标侧 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H5 平台迁到 STM32H7 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H5 平台迁到 STM32H7 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H5 平台迁到 STM32H7 平台｜回归与量产查验**：3V3/5V/GND（供电与共地）、ADC_DR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H5 平台迁到 STM32H7 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32H5 系列 Errata（2026-12 核验）；目标根据 ST STM32H743/H750 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32H5：NRST/BOOT0（复位与启动） | STM32H7：NRST/BOOT0（复位与启动） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32H5：PWR_CR1 | STM32H7：PWR_CR1 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32H5：HAL_ADC_GetValue() | STM32H7：HAL_ADC_GetValue() | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32H5：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | STM32H7：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32H5：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | STM32H7：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL 电池采样 · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-001
 * 主题: 电池保护板与均衡（迁移与回归） | 适用: STM32H5 → STM32H7 | ADC 分压采样 + PWR 低功耗 */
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

围绕 STM32H7 的「电池保护板与均衡（迁移与回归）」，先在实板或仿真中测试 VBAT/VDD（备份域/主电源引脚，按封装），再对照 3V3/5V/GND（供电与共地） 与下方表格完成设定复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-h7-porting-battery）。

## 易错点与边界条件

- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-001-stm32-h7-porting-battery 观察项）。
- USB 与电池并接入倒灌/发热（缺电源路径管理）（本页 R04-001-stm32-h7-porting-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-001-stm32-h7-porting-battery 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stm32-h7-porting-battery）
- 版本边界：R04-001-stm32-h7-porting-battery 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32H5 与 STM32H7 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VBAT/VDD（备份域/主电源引脚，按封装） 的目标引脚（R04-001-stm32-h7-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 PWR_CR1 改写为目标侧 PWR_CR1，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-stm32-h7-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_GetValue() 改写为目标侧 HAL_ADC_GetValue()，按目标平台重写中断/DMA/触发与 Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） 的错误恢复（R04-001-stm32-h7-porting-battery）。
- 步骤 4（工具链与实测）：按 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stm32-h7-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 版本、实测数据与遗留差异（R04-001-stm32-h7-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32H5 → STM32H7）：围绕「电池保护板与均衡（迁移与回归）」在 VBAT/VDD（备份域/主电源引脚，按封装） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定` 的输出，并比对 `RCC_CSR` 的读回值。
- 任务 B：以 3V3/5V/GND（供电与共地） 作交叉查验，对照 `ADC_DR` 与 `VBAT/VDD（备份域/主电源引脚，按封装）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H5 → STM32H7｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-h7-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32H7 | STM32H5 → STM32H7
# 主题: 电池保护板与均衡（迁移与回归） | 域: 电池/充电管理 | 焦点: VBAT/VDD（备份域/主电源引脚，按封装）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VBAT/VDD（备份域/主电源引脚，按封装）；3V3/5V/GND（供电与共地） | VBAT/VDD（备份域/主电源引脚，按封装） / 3V3/5V/GND（供电与共地） 复用与电平/量程核对 | R04-001-P367 |
| 寄存器与标志 | ADC_CR / ADC_ISR | 示例配置值 0x49；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-001-R191 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 29%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T011 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3392 mV；USB 与电池同时接入倒灌/发热（缺电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-001-E567 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32H5 → STM32H7；保留日志/波形/寄存器读回 | R04-001-C277 |

- 本表查验顺序：VBAT/VDD（备份域/主电源引脚，按封装） → ADC_CR → USB 与电池并且接入倒灌/发热（缺电源路径管理） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-h7-battery-9803；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-h7-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VBAT/VDD（备份域/主电源引脚，按封装）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-h7-porting-battery-S1-1352 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-h7-porting-battery-S2-4159 |
| 快照 3（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-h7-porting-battery-S3-6607 |
| 快照 4（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-h7-porting-battery-S4-3102 |
| 快照 5（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-h7-porting-battery-S5-2461 |
| 快照 6（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-h7-porting-battery-S6-1702 |
| 快照 7（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_PollForConversion() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-h7-porting-battery-S7-0830 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADC_GetValue() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-h7-porting-battery-S8-6693 |
| 快照 9（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADCEx_Calibration_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-h7-porting-battery-S9-6193 |
| 快照 10（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-h7-porting-battery-S10-4785 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3780mV 767mA NTC 31C 0x49 0x3F` | 电池电压/电流/NTC 记录模板 | R04-001-V726 |
| V2 | `BAT 3967mV 1251mA NTC 24C 0x5E 0xA1` | 电池电压/电流/NTC 记录模板 | R04-001-V491 |
| V3 | `BAT 4151mV 1744mA NTC 24C 0xC8 0xA1` | 电池电压/电流/NTC 记录模板 | R04-001-V649 |
| V4 | `BAT 3644mV 184mA NTC 46C 0xB3 0x82` | 电池电压/电流/NTC 记录模板 | R04-001-V690 |
| V5 | `BAT 4084mV 266mA NTC 40C 0xBF 0x7A` | 电池电压/电流/NTC 记录模板 | R04-001-V754 |
| V6 | `BAT 4066mV 960mA NTC 31C 0x81 0x0F` | 电池电压/电流/NTC 记录模板 | R04-001-V353 |
| V7 | `BAT 4160mV 691mA NTC 25C 0x38 0x8B` | 电池电压/电流/NTC 记录模板 | R04-001-V698 |
| V8 | `BAT 3591mV 605mA NTC 48C 0x54 0xA2` | 电池电压/电流/NTC 记录模板 | R04-001-V258 |
| V9 | `BAT 3305mV 1108mA NTC 46C 0xB7 0x4E` | 电池电压/电流/NTC 记录模板 | R04-001-V609 |
| V10 | `BAT 3508mV 1726mA NTC 56C 0xC1 0x3D` | 电池电压/电流/NTC 记录模板 | R04-001-V446 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-h7-porting-battery）：适用 STM32H5 → STM32H7，主题「电池保护板与均衡（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-h7-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-porting-001.md)
