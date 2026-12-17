---
title: "STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——电源去耦与地回流（迁移与回归）（STM32WB/WL → STM32U0/U5 · R04-002）"
description: "STM32U0/U5 移植/验证速查表：电源去耦与地回流（迁移与回归）；适用 STM32WB/WL → STM32U0/U5 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-u0-u5"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32WB/WL → STM32U0/U5 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——电源去耦与地回流（迁移与回归）（STM32WB/WL → STM32U0/U5 · R04-002）

> **适用型号/版本**：STM32U0/U5（代表：STM32WB/WL → STM32U0/U5）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-u0-u5-porting-power

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32U0/U5
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：移植/测试（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-u0-u5-porting-power

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜迁移范围与版本基线**：目标为 STM32U0/U5（STM32WB/WL → STM32U0/U5），目标 SDK STM32CubeU0 v1.2.x；源平台 STM32WB/WL，源 SDK STM32CubeWB v1.17.x。本篇围绕「电源去耦与地回流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32WB/WL 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜引脚/电平/量程/去耦查验**：源侧 3V3/5V/GND（板级供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 3V3/5V/GND（板级供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜控制器实例与寄存器改写**：源侧 PWR_CR3；目标侧 PWR_CR2；Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜API/驱动调用对照**：源侧 __HAL_RCC_PWR_CLK_ENABLE()；目标侧 __HAL_RCC_PWR_CLK_ENABLE()；进入低功耗前断开调试器以免漏电。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜时钟/分频/采样时间/死区**：源侧 RCC_AHB2ENR 的参数按源时钟计算；目标侧按 RCC_AHB2ENR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 arm-none-eabi-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜回归与量产查验**：NRST（复位）、RCC_APB1ENR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；目标基于 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32WB/WL：3V3/5V/GND（板级供电与共地） | STM32U0/U5：3V3/5V/GND（板级供电与共地） | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32WB/WL：PWR_CR3 | STM32U0/U5：PWR_CR2 | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32WB/WL：__HAL_RCC_PWR_CLK_ENABLE() | STM32U0/U5：__HAL_RCC_PWR_CLK_ENABLE() | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32WB/WL：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32U0/U5：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32WB/WL：arm-none-eabi-gcc --version | STM32U0/U5：arm-none-eabi-gcc --version | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL PWR · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R04-002
 * 主题: 电源去耦与地回流（迁移与回归） | 适用: STM32WB/WL → STM32U0/U5 | 进入 Stop 前关闭未用外设 */
#include "stm32u5xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32U0/U5（STM32WB/WL → STM32U0/U5）的「电源去耦与地回流（迁移与回归）」时，把 SWDIO/SWCLK（调试口，预留排针） 作为入口、RCC_AHB2ENR 作为交叉排查项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-u0-u5-porting-power）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-002-stm32-u0-u5-porting-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-u0-u5-porting-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-u0-u5-porting-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SWDIO/SWCLK（调试口，预留排针） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-stm32-u0-u5-porting-power）
- 版本边界：R04-002-stm32-u0-u5-porting-power 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32U0/U5 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32WB/WL 与 STM32U0/U5 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 SWDIO/SWCLK（调试口，预留排针） 的目标引脚（R04-002-stm32-u0-u5-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 PWR_CR3 改写为目标侧 PWR_CR2，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-stm32-u0-u5-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 __HAL_RCC_PWR_CLK_ENABLE() 改写为目标侧 __HAL_RCC_PWR_CLK_ENABLE()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的错误恢复（R04-002-stm32-u0-u5-porting-power）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gcc --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-stm32-u0-u5-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 版本、实测数据与遗留差异（R04-002-stm32-u0-u5-porting-power）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32WB/WL → STM32U0/U5）：围绕「电源去耦与地回流（迁移与回归）」在 SWDIO/SWCLK（调试口，预留排针） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `RCC_AHB2ENR` 的读回值。
- 任务 B：以 RCC_AHB2ENR 作交叉查验，对照 `RCC_APB1ENR1` 与 `SWDIO/SWCLK（调试口，预留排针）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PVD/BOR 阈值设置与电源跌落不匹配」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB/WL → STM32U0/U5｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-u0-u5-porting-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32U0/U5 | STM32WB/WL → STM32U0/U5
# 主题: 电源去耦与地回流（迁移与回归） | 域: 电源/低功耗 | 焦点: SWDIO/SWCLK（调试口，预留排针）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | SWDIO/SWCLK（调试口，预留排针） / RCC_AHB2ENR 复用与电平/量程核对 | R04-002-P299 |
| 寄存器与标志 | RCC_APB1ENR2 / PWR_CR1 | 示例配置值 0x1E；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-002-R723 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 85%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T621 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2975 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E161 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32WB/WL → STM32U0/U5；保留日志/波形/寄存器读回 | R04-002-C198 |

- 本篇比对顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB1ENR2 → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-u0-u5-power-5911；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-u0-u5-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SWDIO/SWCLK（调试口，预留排针）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-u0-u5-porting-power-S1-8025 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-u0-u5-porting-power-S2-5505 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-u0-u5-porting-power-S3-4864 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-u0-u5-porting-power-S4-3751 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | HAL_PWR_PVD_Config() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-u0-u5-porting-power-S5-5519 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_PWR_EnterSLEEPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-u0-u5-porting-power-S6-3970 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWR_EnterSTOPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-u0-u5-porting-power-S7-7302 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-u0-u5-porting-power-S8-7096 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWREx_EnableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-u0-u5-porting-power-S9-9252 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWREx_DisableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-u0-u5-porting-power-S10-6437 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2525mV 258mA 0x5F 0xB1` | 电源轨/电流/低功耗记录模板 | R04-002-V487 |
| V2 | `RAIL 51 2158mV 290mA 0xD1 0x42` | 电源轨/电流/低功耗记录模板 | R04-002-V511 |
| V3 | `RAIL 80 2850mV 464mA 0x06 0x90` | 电源轨/电流/低功耗记录模板 | R04-002-V796 |
| V4 | `RAIL 51 2184mV 361mA 0x77 0x7E` | 电源轨/电流/低功耗记录模板 | R04-002-V657 |
| V5 | `RAIL 80 1841mV 177mA 0x4B 0xBB` | 电源轨/电流/低功耗记录模板 | R04-002-V421 |
| V6 | `RAIL 51 2617mV 260mA 0xCC 0xC8` | 电源轨/电流/低功耗记录模板 | R04-002-V120 |
| V7 | `RAIL 80 2280mV 126mA 0x1F 0x19` | 电源轨/电流/低功耗记录模板 | R04-002-V480 |
| V8 | `RAIL 51 3046mV 232mA 0x2B 0x9B` | 电源轨/电流/低功耗记录模板 | R04-002-V471 |
| V9 | `RAIL 80 2972mV 373mA 0xDD 0x24` | 电源轨/电流/低功耗记录模板 | R04-002-V727 |
| V10 | `RAIL 51 3053mV 453mA 0x4D 0x3B` | 电源轨/电流/低功耗记录模板 | R04-002-V189 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-u0-u5-porting-power）：适用 STM32WB/WL → STM32U0/U5，主题「电源去耦与地回流（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-u0-u5-porting-003.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-porting-002.md)
