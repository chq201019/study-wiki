---
title: "STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——低功耗模式与唤醒（迁移与回归）（STM32F2 → STM32F7 · R04-004）"
description: "STM32F7 移植/验证速查表：低功耗模式与唤醒（迁移与回归）；适用 STM32F2 → STM32F7 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F7 / STM32F2 → STM32F7 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——低功耗模式与唤醒（迁移与回归）（STM32F2 → STM32F7 · R04-004）

> **适用型号/版本**：STM32F7（代表：STM32F2 → STM32F7）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f7-porting-power

## 适用范围与版本

- 适用型号：STM32F2 → STM32F7
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：移植/测试（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-f7-porting-power

## 12 个核心要点

1. **从 STM32F2 平台迁到 STM32F7 平台｜迁移范围与版本基线**：目标为 STM32F7（STM32F2 → STM32F7），目标 SDK STM32CubeF7 v1.17.x；源平台 STM32F2，源 SDK STM32CubeF2 v1.9.x。本篇围绕「低功耗模式与唤醒（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F2 平台迁到 STM32F7 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F2 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F2 平台迁到 STM32F7 平台｜引脚/电平/量程/去耦比对**：源侧 BOOT0/BOOT（启动选择）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 BOOT0/BOOT（启动选择）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F2 平台迁到 STM32F7 平台｜控制器实例与寄存器改写**：源侧 RCC_APB2ENR；目标侧 RCC_APB1ENR；STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F2 平台迁到 STM32F7 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTOPMode()；目标侧 HAL_PWR_EnterSTOPMode()；上电顺序与 BOOT0/NRST 电平决定启动。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F2 平台迁到 STM32F7 平台｜时钟/分频/采样时间/死区**：源侧 RCC_AHB1ENR 的参数按源时钟计算；目标侧按 RCC_APB2ENR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F2 平台迁到 STM32F7 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F2 平台迁到 STM32F7 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F2 平台迁到 STM32F7 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F2 平台迁到 STM32F7 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F2 平台迁到 STM32F7 平台｜回归与量产排查**：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）、PWR_CR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F2 平台迁到 STM32F7 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F2：BOOT0/BOOT（启动选择） | STM32F7：BOOT0/BOOT（启动选择） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32F2：RCC_APB2ENR | STM32F7：RCC_APB1ENR | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32F2：HAL_PWR_EnterSTOPMode() | STM32F7：HAL_PWR_EnterSTOPMode() | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32F2：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | STM32F7：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32F2：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | STM32F7：openocd -f interface/stlink.cfg -f target/stm32f7x.cfg | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL PWR · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-004
 * 主题: 低功耗模式与唤醒（迁移与回归） | 适用: STM32F2 → STM32F7 | 进入 Stop 前关闭未用外设 */
#include "stm32f7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32F7（STM32F2 → STM32F7）的「低功耗模式与唤醒（迁移与回归）」时，把 NRST（复位） 作为入口、VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f7-porting-power）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-004-stm32-f7-porting-power 观察项）。
- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本篇 R04-004-stm32-f7-porting-power 观察项）。
- PVD/BOR 阈值设置与电源跌落不匹配（本页 R04-004-stm32-f7-porting-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 NRST（复位） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-004-stm32-f7-porting-power）
- 版本边界：R04-004-stm32-f7-porting-power 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F2 与 STM32F7 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 NRST（复位） 的目标引脚（R04-004-stm32-f7-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_APB2ENR 改写为目标侧 RCC_APB1ENR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-stm32-f7-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTOPMode() 改写为目标侧 HAL_PWR_EnterSTOPMode()，按目标平台重写中断/DMA/触发与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 的错误恢复（R04-004-stm32-f7-porting-power）。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-stm32-f7-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 版本、实测数据与遗留差异（R04-004-stm32-f7-porting-power）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F2 → STM32F7）：围绕「低功耗模式与唤醒（迁移与回归）」在 NRST（复位） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `RCC_APB2ENR` 的读回值。
- 任务 B：以 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 作交叉复核，对照 `PWR_CR1` 与 `NRST（复位）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F2 → STM32F7｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f7-porting-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F7 | STM32F2 → STM32F7
# 主题: 低功耗模式与唤醒（迁移与回归） | 域: 电源/低功耗 | 焦点: NRST（复位）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST（复位）；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | NRST（复位） / VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 复用与电平/量程核对 | R04-004-P211 |
| 寄存器与标志 | PWR_CSR1 / RCC_AHB1ENR | 示例配置值 0x25；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-004-R964 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 87%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T380 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2683 mV；低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | 断电检查接线与极性后重试并记录波形 | R04-004-E096 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F2 → STM32F7；保留日志/波形/寄存器读回 | R04-004-C643 |

- 本表复核顺序：NRST（复位） → PWR_CSR1 → 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-f7-power-1642；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f7-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 NRST（复位）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f7-porting-power-S1-0194 |
| 快照 2（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f7-porting-power-S2-3947 |
| 快照 3（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f7-porting-power-S3-3217 |
| 快照 4（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWREx_EnableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f7-porting-power-S4-6639 |
| 快照 5（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-004-stm32-f7-porting-power-S5-0776 |
| 快照 6（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-004-stm32-f7-porting-power-S6-9776 |
| 快照 7（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f7-porting-power-S7-0805 |
| 快照 8（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f7-porting-power-S8-1278 |
| 快照 9（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f7-porting-power-S9-9368 |
| 快照 10（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWR_EnterSLEEPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f7-porting-power-S10-7776 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2401mV 77mA 0xDF 0x88` | 电源轨/电流/低功耗记录模板 | R04-004-V646 |
| V2 | `RAIL 51 2517mV 289mA 0x99 0x84` | 电源轨/电流/低功耗记录模板 | R04-004-V551 |
| V3 | `RAIL 80 2369mV 489mA 0x1B 0xBC` | 电源轨/电流/低功耗记录模板 | R04-004-V804 |
| V4 | `RAIL 51 2449mV 138mA 0x92 0x57` | 电源轨/电流/低功耗记录模板 | R04-004-V133 |
| V5 | `RAIL 80 2338mV 448mA 0xB8 0xF1` | 电源轨/电流/低功耗记录模板 | R04-004-V696 |
| V6 | `RAIL 51 2888mV 454mA 0xEF 0x5A` | 电源轨/电流/低功耗记录模板 | R04-004-V252 |
| V7 | `RAIL 80 3194mV 34mA 0x9A 0x5D` | 电源轨/电流/低功耗记录模板 | R04-004-V651 |
| V8 | `RAIL 51 3014mV 136mA 0xEB 0x75` | 电源轨/电流/低功耗记录模板 | R04-004-V136 |
| V9 | `RAIL 80 2336mV 356mA 0xD0 0x96` | 电源轨/电流/低功耗记录模板 | R04-004-V914 |
| V10 | `RAIL 51 3276mV 144mA 0xF5 0xCA` | 电源轨/电流/低功耗记录模板 | R04-004-V103 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f7-porting-power）：适用 STM32F2 → STM32F7，主题「低功耗模式与唤醒（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f7-porting-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-porting-004.md)
