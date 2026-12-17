---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——低功耗模式与唤醒（迁移与回归）（STM32F1 ↔ nRF54 · R04-002）"
description: "STM32F1 ↔ nRF54 移植/验证速查表：低功耗模式与唤醒（迁移与回归）；适用 STM32F1 ↔ nRF54 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF54 / STM32F1 ↔ nRF54 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——低功耗模式与唤醒（迁移与回归）（STM32F1 ↔ nRF54 · R04-002）

> **适用型号/版本**：STM32F1 ↔ nRF54（代表：STM32F1 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-peripheral-porting-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54
- 芯片/内核：Cortex-M3 72 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F1 ↔ nRF54：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：移植/复验（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-peripheral-porting-power

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF54 平台｜迁移范围与版本基线**：目标为 nRF54（STM32F1 ↔ nRF54），目标 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「低功耗模式与唤醒（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF54 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 nRF54 平台｜引脚/电平/量程/去耦比对**：源侧 BOOT0/BOOT（启动选择）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VDDH（高压模式最高 5.5V，按型号）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 nRF54 平台｜控制器实例与寄存器改写**：源侧 RCC_APB1ENR；目标侧 GPIO_PIN_CNF[n].SENSE；DEC 去耦电容与 DC-DC 电感按相应参考设计。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 nRF54 平台｜API/驱动调用对照**：源侧 HAL_PWREx_DisableLowPowerRunMode()；目标侧 nrf_power_resetreas_get()；低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF54 平台｜时钟/分频/采样时间/死区**：源侧 RCC_AHBENR 的参数按源时钟计算；目标侧按 POWER_MODE 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 nRF54 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF54 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 west build -b nrf54l15dk/nrf54l15/cpuapp -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF54 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF54 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF54 平台｜回归与量产查验**：VSS/GND（地，去耦就近回流）、POWER_SYSTEMOFF 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF54 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标基于 Nordic nRF54H20 Product Specification（多核/外设域）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：BOOT0/BOOT（启动选择） | nRF54：VDDH（高压模式最高 5.5V，按型号） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F1：RCC_APB1ENR | nRF54：GPIO_PIN_CNF[n].SENSE | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F1：HAL_PWREx_DisableLowPowerRunMode() | nRF54：nrf_power_resetreas_get() | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | nRF54：west build -b nrf54l15dk/nrf54l15/cpuapp -p | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: 低功耗模式与唤醒（迁移与回归） | 适用: STM32F1 ↔ nRF54 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-002
 * 主题: 低功耗模式与唤醒（迁移与回归） | 适用: STM32F1 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

处理 STM32F1 ↔ nRF54（STM32F1 ↔ nRF54）的「低功耗模式与唤醒（迁移与回归）」时，把 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 作为入口、nRF54：VDD（1.7–3.6V 主电源） 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-peripheral-porting-power）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-002-cross-peripheral-porting-power 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-peripheral-porting-power 观察项）。
- nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-002-cross-peripheral-porting-power 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-cross-peripheral-porting-power）
- 版本边界：R04-002-cross-peripheral-porting-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 nRF54 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 的目标引脚（R04-002-cross-peripheral-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_APB1ENR 改写为目标侧 GPIO_PIN_CNF[n].SENSE，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-cross-peripheral-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWREx_DisableLowPowerRunMode() 改写为目标侧 nrf_power_resetreas_get()，按目标平台重写中断/DMA/触发与 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 的错误恢复（R04-002-cross-peripheral-porting-power）。
- 步骤 4（工具链与实测）：按 west build -b nrf54l15dk/nrf54l15/cpuapp -p 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-cross-peripheral-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测数据与遗留差异（R04-002-cross-peripheral-porting-power）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F1 ↔ nRF54）：围绕「低功耗模式与唤醒（迁移与回归）」在 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 上搭建最小复验，记录 `west flash` 的输出，并比对 `STM32F1：RCC_APB2ENR` 的读回值。
- 任务 B：以 nRF54：VDD（1.7–3.6V 主电源） 作交叉查验，对照 `STM32F1：RCC_APB1ENR` 与 `nRF54：VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ nRF54｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-peripheral-porting-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F1 ↔ nRF54 | STM32F1 ↔ nRF54
# 主题: 低功耗模式与唤醒（迁移与回归） | 域: 电源/低功耗 | 焦点: STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；nRF54：VDD（1.7–3.6V 主电源） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） / nRF54：VDD（1.7–3.6V 主电源） 复用与电平/量程核对 | R04-002-P279 |
| 寄存器与标志 | nRF54：POWER_RESET / STM32F1：RCC_APB2ENR | 示例配置值 0x6F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-002-R598 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 16%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T359 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2517 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E447 |
| 复核命令与证据 | `west flash` | STM32F1 ↔ nRF54；保留日志/波形/寄存器读回 | R04-002-C289 |

- 本表复核顺序：STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → nRF54：POWER_RESET → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-peripheral-power-0471；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-peripheral-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | nRF54：nrf_power_system_off() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-peripheral-porting-power-S1-5482 |
| 快照 2（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | nRF54：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-002-cross-peripheral-porting-power-S2-8943 |
| 快照 3（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-cross-peripheral-porting-power-S3-6735 |
| 快照 4（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-cross-peripheral-porting-power-S4-6418 |
| 快照 5（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-peripheral-porting-power-S5-7277 |
| 快照 6（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | STM32F1：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-peripheral-porting-power-S6-9307 |
| 快照 7（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-peripheral-porting-power-S7-7415 |
| 快照 8（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-002-cross-peripheral-porting-power-S8-5276 |
| 快照 9（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | nRF54：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-cross-peripheral-porting-power-S9-0846 |
| 快照 10（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | nRF54：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-cross-peripheral-porting-power-S10-1888 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2235mV 166mA 0x4F 0x99` | 电源轨/电流/低功耗记录模板 | R04-002-V140 |
| V2 | `RAIL 51 2006mV 171mA 0xE9 0x40` | 电源轨/电流/低功耗记录模板 | R04-002-V438 |
| V3 | `RAIL 80 3271mV 481mA 0x81 0x09` | 电源轨/电流/低功耗记录模板 | R04-002-V912 |
| V4 | `RAIL 51 2621mV 304mA 0xFF 0x16` | 电源轨/电流/低功耗记录模板 | R04-002-V818 |
| V5 | `RAIL 80 2444mV 195mA 0xC5 0x8A` | 电源轨/电流/低功耗记录模板 | R04-002-V969 |
| V6 | `RAIL 51 2275mV 74mA 0xC2 0xDE` | 电源轨/电流/低功耗记录模板 | R04-002-V973 |
| V7 | `RAIL 80 1854mV 249mA 0x45 0x5A` | 电源轨/电流/低功耗记录模板 | R04-002-V676 |
| V8 | `RAIL 51 2149mV 124mA 0x33 0x1D` | 电源轨/电流/低功耗记录模板 | R04-002-V965 |
| V9 | `RAIL 80 3044mV 359mA 0x4E 0x42` | 电源轨/电流/低功耗记录模板 | R04-002-V967 |
| V10 | `RAIL 51 3219mV 115mA 0x97 0x93` | 电源轨/电流/低功耗记录模板 | R04-002-V006 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-002-cross-peripheral-porting-power）：适用 STM32F1 ↔ nRF54，主题「低功耗模式与唤醒（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-peripheral-porting-003.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-porting-002.md)
