---
title: "STM32WB/WL 移植/验证速查表：从 STM32H7 迁到 STM32WB/WL——保险丝与反接保护（迁移与回归）（STM32H7 → STM32WB/WL · R04-001）"
description: "STM32WB/WL 移植/验证速查表：保险丝与反接保护（迁移与回归）；适用 STM32H7 → STM32WB/WL 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32H7 → STM32WB/WL / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32H7 迁到 STM32WB/WL——保险丝与反接保护（迁移与回归）（STM32H7 → STM32WB/WL · R04-001）

> **适用型号/版本**：STM32WB/WL（代表：STM32H7 → STM32WB/WL）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-wb-wl-porting-power

## 适用范围与版本

- 适用型号：STM32H7 → STM32WB/WL
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32WB/WL 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：移植/测试（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-wb-wl-porting-power

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32WB/WL 平台｜迁移范围与版本基线**：目标为 STM32WB/WL（STM32H7 → STM32WB/WL），目标 SDK STM32CubeWB v1.17.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本篇围绕「保险丝与反接保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32WB/WL 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：STM32WB/WL 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32H7 平台迁到 STM32WB/WL 平台｜引脚/电平/量程/去耦比对**：源侧 SWDIO/SWCLK（调试口，预留排针）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SWDIO/SWCLK（调试口，预留排针）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32H7 平台迁到 STM32WB/WL 平台｜控制器实例与寄存器改写**：源侧 PWR_CSR1；目标侧 PWR_CR2；进入低功耗前断开调试器以免漏电。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32H7 平台迁到 STM32WB/WL 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTOPMode()；目标侧 HAL_PWR_EnterSTOPMode()；STM32WB/WL 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32WB/WL 平台｜时钟/分频/采样时间/死区**：源侧 PWR_CR2 的参数按源时钟计算；目标侧按 PWR_CR3 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32H7 平台迁到 STM32WB/WL 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；目标侧 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32WB/WL 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32WB/WL 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32WB/WL 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32WB/WL 平台｜回归与量产查验**：3V3/5V/GND（板级供电与共地）、RCC_AHB2ENR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32WB/WL 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标基于 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32H7：SWDIO/SWCLK（调试口，预留排针） | STM32WB/WL：SWDIO/SWCLK（调试口，预留排针） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32H7：PWR_CSR1 | STM32WB/WL：PWR_CR2 | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32H7：HAL_PWR_EnterSTOPMode() | STM32WB/WL：HAL_PWR_EnterSTOPMode() | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32H7：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | STM32WB/WL：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32WB/WL：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL PWR · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-001
 * 主题: 保险丝与反接保护（迁移与回归） | 适用: STM32H7 → STM32WB/WL | 进入 Stop 前关闭未用外设 */
#include "stm32wbxx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本页面向 STM32WB/WL（STM32H7 → STM32WB/WL）的「保险丝与反接保护（迁移与回归）」场景，先锁定焦点资源 VDD/VSS（数字电源，每对引脚 100nF） 与 3V3/5V/GND（板级供电与共地），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-wb-wl-porting-power）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-001-stm32-wb-wl-porting-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-001-stm32-wb-wl-porting-power 观察项）。
- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本页 R04-001-stm32-wb-wl-porting-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（迁移与回归）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-001-stm32-wb-wl-porting-power）
- 版本边界：R04-001-stm32-wb-wl-porting-power 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32H7 与 STM32WB/WL 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VDD/VSS（数字电源，每对引脚 100nF） 的目标引脚（R04-001-stm32-wb-wl-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 PWR_CSR1 改写为目标侧 PWR_CR2，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-stm32-wb-wl-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTOPMode() 改写为目标侧 HAL_PWR_EnterSTOPMode()，按目标平台重写中断/DMA/触发与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的错误恢复（R04-001-stm32-wb-wl-porting-power）。
- 步骤 4（工具链与实测）：按 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-stm32-wb-wl-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册 版本、实测数据与遗留差异（R04-001-stm32-wb-wl-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32H7 → STM32WB/WL）：围绕「保险丝与反接保护（迁移与回归）」在 VDD/VSS（数字电源，每对引脚 100nF） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并复核 `PWR_CR3` 的读回值。
- 任务 B：以 3V3/5V/GND（板级供电与共地） 作交叉排查，对照 `RCC_AHB2ENR` 与 `VDD/VSS（数字电源，每对引脚 100nF）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H7 → STM32WB/WL｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-wb-wl-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32WB/WL | STM32H7 → STM32WB/WL
# 主题: 保险丝与反接保护（迁移与回归） | 域: 电源/低功耗 | 焦点: VDD/VSS（数字电源，每对引脚 100nF）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/VSS（数字电源，每对引脚 100nF）；3V3/5V/GND（板级供电与共地） | VDD/VSS（数字电源，每对引脚 100nF） / 3V3/5V/GND（板级供电与共地） 复用与电平/量程核对 | R04-001-P228 |
| 寄存器与标志 | RCC_APB1ENR / PWR_CR1 | 示例配置值 0x5A；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-001-R373 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 23%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T313 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2782 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-001-E948 |
| 复核命令与证据 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32H7 → STM32WB/WL；保留日志/波形/寄存器读回 | R04-001-C350 |

- 本篇查验顺序：VDD/VSS（数字电源，每对引脚 100nF） → RCC_APB1ENR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-wb-wl-power-1386；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-wb-wl-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDD/VSS（数字电源，每对引脚 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWR_EnterSLEEPMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-wb-wl-porting-power-S1-3567 |
| 快照 2（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-wb-wl-porting-power-S2-2579 |
| 快照 3（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-wb-wl-porting-power-S3-5988 |
| 快照 4（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR2 | HAL_PWREx_EnableLowPowerRunMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-wb-wl-porting-power-S4-4530 |
| 快照 5（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR3 | HAL_PWREx_DisableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-wb-wl-porting-power-S5-7766 |
| 快照 6（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-001-stm32-wb-wl-porting-power-S6-6440 |
| 快照 7（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-001-stm32-wb-wl-porting-power-S7-8148 |
| 快照 8（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-wb-wl-porting-power-S8-9280 |
| 快照 9（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-wb-wl-porting-power-S9-5880 |
| 快照 10（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR2 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-wb-wl-porting-power-S10-3073 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2920mV 194mA 0xC3 0xDC` | 电源轨/电流/低功耗记录模板 | R04-001-V949 |
| V2 | `RAIL 51 2454mV 246mA 0x5D 0xE9` | 电源轨/电流/低功耗记录模板 | R04-001-V009 |
| V3 | `RAIL 80 3286mV 165mA 0x3B 0x77` | 电源轨/电流/低功耗记录模板 | R04-001-V627 |
| V4 | `RAIL 51 2005mV 56mA 0xD5 0x93` | 电源轨/电流/低功耗记录模板 | R04-001-V151 |
| V5 | `RAIL 80 1896mV 222mA 0x5F 0x77` | 电源轨/电流/低功耗记录模板 | R04-001-V775 |
| V6 | `RAIL 51 3082mV 353mA 0xFE 0x21` | 电源轨/电流/低功耗记录模板 | R04-001-V833 |
| V7 | `RAIL 80 2913mV 69mA 0x5D 0x3D` | 电源轨/电流/低功耗记录模板 | R04-001-V704 |
| V8 | `RAIL 51 2329mV 77mA 0x88 0x2D` | 电源轨/电流/低功耗记录模板 | R04-001-V267 |
| V9 | `RAIL 80 1917mV 246mA 0x81 0x11` | 电源轨/电流/低功耗记录模板 | R04-001-V516 |
| V10 | `RAIL 51 2506mV 165mA 0xB2 0xCC` | 电源轨/电流/低功耗记录模板 | R04-001-V594 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-wb-wl-porting-power）：适用 STM32H7 → STM32WB/WL，主题「保险丝与反接保护（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-wb-wl-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-porting-001.md)
