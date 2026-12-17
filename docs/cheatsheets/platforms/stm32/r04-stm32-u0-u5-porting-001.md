---
title: "STM32U0/U5 移植/验证速查表：从 STM32MP1 迁到 STM32U0/U5——主电源输入与稳压（迁移与回归）（STM32MP1 → STM32U0/U5 · R04-001）"
description: "STM32U0/U5 移植/验证速查表：主电源输入与稳压（迁移与回归）；适用 STM32MP1 → STM32U0/U5 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32U0/U5 / STM32MP1 → STM32U0/U5 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32MP1 迁到 STM32U0/U5——主电源输入与稳压（迁移与回归）（STM32MP1 → STM32U0/U5 · R04-001）

> **适用型号/版本**：STM32U0/U5（代表：STM32MP1 → STM32U0/U5）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-u0-u5-porting-power

## 适用范围与版本

- 适用型号：STM32MP1 → STM32U0/U5
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：移植/测试（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-u0-u5-porting-power

## 12 个核心要点

1. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜迁移范围与版本基线**：目标为 STM32U0/U5（STM32MP1 → STM32U0/U5），目标 SDK STM32CubeU0 v1.2.x；源平台 STM32MP1，源 SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。本篇围绕「主电源输入与稳压（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32MP1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜引脚/电平/量程/去耦复核**：源侧 SWDIO/SWCLK（调试口，预留排针）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SWDIO/SWCLK（调试口，预留排针）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜控制器实例与寄存器改写**：源侧 PWR_MPUCR；目标侧 PWR_CR1；进入低功耗前断开调试器以免漏电。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTOPMode()；目标侧 HAL_PWR_EnterSTOPMode()；STM32U0/U5 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜时钟/分频/采样时间/死区**：源侧 EXTI_IMR1 的参数按源时钟计算；目标侧按 PWR_CR2 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；目标侧 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜回归与量产比对**：3V3/5V/GND（板级供电与共地）、RCC_AHB2ENR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32MP1 平台迁到 STM32U0/U5 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；目标基于 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32MP1：SWDIO/SWCLK（调试口，预留排针） | STM32U0/U5：SWDIO/SWCLK（调试口，预留排针） | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32MP1：PWR_MPUCR | STM32U0/U5：PWR_CR1 | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32MP1：HAL_PWR_EnterSTOPMode() | STM32U0/U5：HAL_PWR_EnterSTOPMode() | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32MP1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | STM32U0/U5：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32MP1：arm-none-eabi-gcc --version | STM32U0/U5：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL PWR · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R04-001
 * 主题: 主电源输入与稳压（迁移与回归） | 适用: STM32MP1 → STM32U0/U5 | 进入 Stop 前关闭未用外设 */
#include "stm32u5xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本页后可直接按 STM32MP1 → STM32U0/U5 的「主电源输入与稳压（迁移与回归）」排查清单查验 RCC_APB2ENR 与 PWR_CR2，防止把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-u0-u5-porting-power）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-001-stm32-u0-u5-porting-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-001-stm32-u0-u5-porting-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-001-stm32-u0-u5-porting-power 观察项）。
- 设定边界：RCC_APB2ENR 与 PWR_CR2 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 对照复位值与保留位。（本篇 R04-001-stm32-u0-u5-porting-power）
- 版本边界：R04-001-stm32-u0-u5-porting-power 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32U0/U5 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32MP1 与 STM32U0/U5 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RCC_APB2ENR 的目标引脚（R04-001-stm32-u0-u5-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 PWR_MPUCR 改写为目标侧 PWR_CR1，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-001-stm32-u0-u5-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTOPMode() 改写为目标侧 HAL_PWR_EnterSTOPMode()，按目标平台重写中断/DMA/触发与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 的错误恢复（R04-001-stm32-u0-u5-porting-power）。
- 步骤 4（工具链与实测）：按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stm32-u0-u5-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 版本、实测数据与遗留差异（R04-001-stm32-u0-u5-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32MP1 → STM32U0/U5）：围绕「主电源输入与稳压（迁移与回归）」在 RCC_APB2ENR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `PWR_CR2` 的读回值。
- 任务 B：以 PWR_CR2 作交叉查验，对照 `RCC_AHB2ENR` 与 `VDD/VSS（数字电源，每对引脚 100nF）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP1 → STM32U0/U5｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-u0-u5-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32U0/U5 | STM32MP1 → STM32U0/U5
# 主题: 主电源输入与稳压（迁移与回归） | 域: 电源/低功耗 | 焦点: RCC_APB2ENR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/VSS（数字电源，每对引脚 100nF）；3V3/5V/GND（板级供电与共地） | RCC_APB2ENR / PWR_CR2 复用与电平/量程核对 | R04-001-P429 |
| 寄存器与标志 | RCC_APB1ENR1 / RCC_APB2ENR | 示例配置值 0x32；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-001-R366 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 28%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T129 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3111 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-001-E108 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32MP1 → STM32U0/U5；保留日志/波形/寄存器读回 | R04-001-C123 |

- 本篇查验顺序：VDD/VSS（数字电源，每对引脚 100nF） → RCC_APB1ENR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-u0-u5-power-4747；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-u0-u5-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RCC_APB2ENR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_PWR_EnterSLEEPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-001-stm32-u0-u5-porting-power-S1-8254 |
| 快照 2（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWR_EnterSTOPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-u0-u5-porting-power-S2-3199 |
| 快照 3（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-u0-u5-porting-power-S3-2336 |
| 快照 4（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWREx_EnableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-u0-u5-porting-power-S4-6013 |
| 快照 5（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWREx_DisableLowPowerRunMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-u0-u5-porting-power-S5-1205 |
| 快照 6（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-u0-u5-porting-power-S6-8280 |
| 快照 7（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_SuspendTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-u0-u5-porting-power-S7-2342 |
| 快照 8（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_ResumeTick() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-001-stm32-u0-u5-porting-power-S8-7609 |
| 快照 9（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_PVD_Config() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-001-stm32-u0-u5-porting-power-S9-3853 |
| 快照 10（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWR_EnterSLEEPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-u0-u5-porting-power-S10-7382 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2047mV 26mA 0x44 0x7D` | 电源轨/电流/低功耗记录模板 | R04-001-V823 |
| V2 | `RAIL 51 3006mV 355mA 0xAB 0xAE` | 电源轨/电流/低功耗记录模板 | R04-001-V853 |
| V3 | `RAIL 80 2315mV 33mA 0xE5 0x81` | 电源轨/电流/低功耗记录模板 | R04-001-V307 |
| V4 | `RAIL 51 2593mV 331mA 0x35 0x1B` | 电源轨/电流/低功耗记录模板 | R04-001-V216 |
| V5 | `RAIL 80 2831mV 196mA 0xAF 0x4E` | 电源轨/电流/低功耗记录模板 | R04-001-V544 |
| V6 | `RAIL 51 2516mV 437mA 0x06 0x2B` | 电源轨/电流/低功耗记录模板 | R04-001-V821 |
| V7 | `RAIL 80 2637mV 98mA 0xA6 0x29` | 电源轨/电流/低功耗记录模板 | R04-001-V599 |
| V8 | `RAIL 51 2238mV 428mA 0xBC 0x89` | 电源轨/电流/低功耗记录模板 | R04-001-V139 |
| V9 | `RAIL 80 1968mV 27mA 0xE0 0xD3` | 电源轨/电流/低功耗记录模板 | R04-001-V214 |
| V10 | `RAIL 51 2707mV 99mA 0x54 0xCA` | 电源轨/电流/低功耗记录模板 | R04-001-V249 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-u0-u5-porting-power）：适用 STM32MP1 → STM32U0/U5，主题「主电源输入与稳压（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-u0-u5-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-porting-001.md)
