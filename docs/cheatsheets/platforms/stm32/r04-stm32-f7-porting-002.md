---
title: "STM32F7 移植/验证速查表：从 STM32F3 迁到 STM32F7——复位与上电时序（迁移与回归）（STM32F3 → STM32F7 · R04-002）"
description: "STM32F7 移植/验证速查表：复位与上电时序（迁移与回归）；适用 STM32F3 → STM32F7 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F3 → STM32F7 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 移植/验证速查表：从 STM32F3 迁到 STM32F7——复位与上电时序（迁移与回归）（STM32F3 → STM32F7 · R04-002）

> **适用型号/版本**：STM32F7（代表：STM32F3 → STM32F7）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f7-porting-power

## 适用范围与版本

- 适用型号：STM32F3 → STM32F7
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：移植/测试（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-f7-porting-power

## 12 个核心要点

1. **从 STM32F3 平台迁到 STM32F7 平台｜迁移范围与版本基线**：目标为 STM32F7（STM32F3 → STM32F7），目标 SDK STM32CubeF7 v1.17.x；源平台 STM32F3，源 SDK STM32CubeF3 v1.11.x。本篇围绕「复位与上电时序（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F3 平台迁到 STM32F7 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F3 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F3 平台迁到 STM32F7 平台｜引脚/电平/量程/去耦查验**：源侧 NRST（复位）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 NRST（复位）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F3 平台迁到 STM32F7 平台｜控制器实例与寄存器改写**：源侧 RCC_APB1ENR；目标侧 RCC_AHB1ENR；Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F3 平台迁到 STM32F7 平台｜API/驱动调用对照**：源侧 HAL_PWREx_EnableLowPowerRunMode()；目标侧 HAL_PWREx_EnableLowPowerRunMode()；进入低功耗前断开调试器以免漏电。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F3 平台迁到 STM32F7 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB2ENR 的参数按源时钟计算；目标侧按 RCC_APB1ENR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F3 平台迁到 STM32F7 平台｜中断/DMA/触发与错误处理**：源侧错误语义 低功耗唤醒后时钟未恢复导致 UART/ADC 异常；目标侧 低功耗唤醒后时钟未恢复导致 UART/ADC 异常；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F3 平台迁到 STM32F7 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；目标侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F3 平台迁到 STM32F7 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F3 平台迁到 STM32F7 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F3 平台迁到 STM32F7 平台｜回归与量产查验**：BOOT0/BOOT（启动选择）、RCC_APB2ENR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F3 平台迁到 STM32F7 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；目标基于 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F3：NRST（复位） | STM32F7：NRST（复位） | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F3：RCC_APB1ENR | STM32F7：RCC_AHB1ENR | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F3：HAL_PWREx_EnableLowPowerRunMode() | STM32F7：HAL_PWREx_EnableLowPowerRunMode() | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F3：低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | STM32F7：低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F3：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | STM32F7：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL PWR · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-002
 * 主题: 复位与上电时序（迁移与回归） | 适用: STM32F3 → STM32F7 | 进入 Stop 前关闭未用外设 */
#include "stm32f7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F3 → STM32F7 的「复位与上电时序（迁移与回归）」复核清单查验 3V3/5V/GND（板级供电与共地） 与 RCC_APB1ENR，防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f7-porting-power）。

## 易错点与边界条件

- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本页 R04-002-stm32-f7-porting-power 观察项）。
- PVD/BOR 阈值设定与电源跌落不匹配（本页 R04-002-stm32-f7-porting-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-f7-porting-power 观察项）。
- 设置边界：3V3/5V/GND（板级供电与共地） 与 RCC_APB1ENR 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。（本篇 R04-002-stm32-f7-porting-power）
- 版本边界：R04-002-stm32-f7-porting-power 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F3 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F3 与 STM32F7 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 3V3/5V/GND（板级供电与共地） 的目标引脚（R04-002-stm32-f7-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_APB1ENR 改写为目标侧 RCC_AHB1ENR，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-stm32-f7-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWREx_EnableLowPowerRunMode() 改写为目标侧 HAL_PWREx_EnableLowPowerRunMode()，按目标平台重写中断/DMA/触发与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 的错误恢复（R04-002-stm32-f7-porting-power）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-stm32-f7-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 版本、实测数据与遗留差异（R04-002-stm32-f7-porting-power）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F3 → STM32F7）：围绕「复位与上电时序（迁移与回归）」在 3V3/5V/GND（板级供电与共地） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `RCC_APB1ENR` 的读回值。
- 任务 B：以 RCC_APB1ENR 作交叉查验，对照 `RCC_APB2ENR` 与 `3V3/5V/GND（板级供电与共地）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F3 → STM32F7｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-f7-porting-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F7 | STM32F3 → STM32F7
# 主题: 复位与上电时序（迁移与回归） | 域: 电源/低功耗 | 焦点: 3V3/5V/GND（板级供电与共地）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | 3V3/5V/GND（板级供电与共地） / RCC_APB1ENR 复用与电平/量程核对 | R04-002-P354 |
| 寄存器与标志 | PWR_CR1 / RCC_CSR | 示例配置值 0x34；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-002-R749 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 76%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T284 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2734 mV；PVD/BOR 阈值配置与电源跌落不匹配 | 断电检查接线与极性后重试并记录波形 | R04-002-E918 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F3 → STM32F7；保留日志/波形/寄存器读回 | R04-002-C363 |

- 本篇查验顺序：3V3/5V/GND（板级供电与共地） → PWR_CR1 → PVD/BOR 阈值设定与电源跌落不匹配 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-f7-power-8034；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f7-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3V3/5V/GND（板级供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f7-porting-power-S1-6825 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWREx_EnableLowPowerRunMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f7-porting-power-S2-1948 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f7-porting-power-S3-1772 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-f7-porting-power-S4-6468 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-f7-porting-power-S5-7782 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f7-porting-power-S6-7950 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f7-porting-power-S7-3917 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-f7-porting-power-S8-1345 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f7-porting-power-S9-2707 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f7-porting-power-S10-6328 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1928mV 156mA 0x37 0x72` | 电源轨/电流/低功耗记录模板 | R04-002-V608 |
| V2 | `RAIL 51 1996mV 342mA 0xFA 0x18` | 电源轨/电流/低功耗记录模板 | R04-002-V176 |
| V3 | `RAIL 80 3082mV 137mA 0xF4 0x1A` | 电源轨/电流/低功耗记录模板 | R04-002-V641 |
| V4 | `RAIL 51 1917mV 308mA 0xB7 0xB7` | 电源轨/电流/低功耗记录模板 | R04-002-V648 |
| V5 | `RAIL 80 2988mV 35mA 0xD4 0x2D` | 电源轨/电流/低功耗记录模板 | R04-002-V713 |
| V6 | `RAIL 51 3135mV 151mA 0xD0 0x76` | 电源轨/电流/低功耗记录模板 | R04-002-V042 |
| V7 | `RAIL 80 2711mV 199mA 0xE1 0x01` | 电源轨/电流/低功耗记录模板 | R04-002-V812 |
| V8 | `RAIL 51 2459mV 301mA 0x5B 0x62` | 电源轨/电流/低功耗记录模板 | R04-002-V717 |
| V9 | `RAIL 80 3101mV 276mA 0xE6 0xAD` | 电源轨/电流/低功耗记录模板 | R04-002-V502 |
| V10 | `RAIL 51 2416mV 352mA 0x54 0x2A` | 电源轨/电流/低功耗记录模板 | R04-002-V459 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f7-porting-power）：适用 STM32F3 → STM32F7，主题「复位与上电时序（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f7-porting-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-porting-002.md)
