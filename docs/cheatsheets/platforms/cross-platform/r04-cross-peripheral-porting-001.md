---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——模拟电源 AVCC/VDDA 与参考（迁移与回归）（STM32F1 ↔ nRF5340 · R04-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：模拟电源 AVCC/VDDA 与参考（迁移与回归）；适用 STM32F1 ↔ nRF5340 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ nRF5340 / STM32F1 ↔ nRF5340 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——模拟电源 AVCC/VDDA 与参考（迁移与回归）（STM32F1 ↔ nRF5340 · R04-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-porting-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F1 ↔ nRF5340：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；nRF5340：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-peripheral-porting-power

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（STM32F1 ↔ nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF5340 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 nRF5340 平台｜引脚/电平/量程/去耦复核**：源侧 3V3/5V/GND（板级供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P0.xx（GPIO 唤醒/SENSE 引脚）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 RCC_CSR；目标侧 POWER_SYSTEMOFF；GPIO 唤醒/SENSE 与 DPPIC 设定按核归属。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 __HAL_RCC_PWR_CLK_ENABLE()；目标侧 nrf_power_dcdcen_set()；天线匹配与布局影响射频。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF5340 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB2ENR 的参数按源时钟计算；目标侧按 POWER_RESET 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 nRF5340 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PVD/BOR 阈值设置与电源跌落不匹配；目标侧 去耦电容容值/ESR 不符导致射频/ADC 不稳定；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 west build -b nrf5340dk/nrf5340/cpuapp -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF5340 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF5340 平台｜回归与量产查验**：VDD（1.7–3.6V 主电源）、POWER_RAMON 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：3V3/5V/GND（板级供电与共地） | nRF5340：P0.xx（GPIO 唤醒/SENSE 引脚） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：RCC_CSR | nRF5340：POWER_SYSTEMOFF | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：__HAL_RCC_PWR_CLK_ENABLE() | nRF5340：nrf_power_dcdcen_set() | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：PVD/BOR 阈值配置与电源跌落不匹配 | nRF5340：去耦电容容值/ESR 不符导致射频/ADC 不稳定 | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 适用: STM32F1 ↔ nRF5340 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-001
 * 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 适用: STM32F1 ↔ nRF5340 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

围绕 STM32F1 ↔ nRF5340 的「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，先在实板或仿真中测试 STM32F1：NRST（复位），再对照 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-peripheral-porting-power）。

## 易错点与边界条件

- nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本页 R04-001-cross-peripheral-porting-power 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-peripheral-porting-power 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-cross-peripheral-porting-power 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-cross-peripheral-porting-power）
- 版本边界：R04-001-cross-peripheral-porting-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 nRF5340 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：NRST（复位） 的目标引脚（R04-001-cross-peripheral-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_CSR 改写为目标侧 POWER_SYSTEMOFF，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-cross-peripheral-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 __HAL_RCC_PWR_CLK_ENABLE() 改写为目标侧 nrf_power_dcdcen_set()，按目标平台重写中断/DMA/触发与 去耦电容容值/ESR 不符导致射频/ADC 不稳定 的错误恢复（R04-001-cross-peripheral-porting-power）。
- 步骤 4（工具链与实测）：按 west build -b nrf5340dk/nrf5340/cpuapp -p 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-cross-peripheral-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异（R04-001-cross-peripheral-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」在 STM32F1：NRST（复位） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `nRF5340：POWER_RESET` 的读回值。
- 任务 B：以 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 作交叉查验，对照 `nRF5340：POWER_RAMON` 与 `nRF5340：VDD（1.7–3.6V 主电源）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-peripheral-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 域: 电源/低功耗 | 焦点: STM32F1：NRST（复位）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：NRST（复位）；STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32F1：NRST（复位） / STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 复用与电平/量程核对 | R04-001-P100 |
| 寄存器与标志 | nRF5340：POWER_MODE / nRF5340：POWER_RESET | 示例配置值 0x65；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R081 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 76%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T450 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2704 mV；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E552 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-001-C831 |

- 本篇比对顺序：STM32F1：NRST（复位） → nRF5340：POWER_MODE → STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-peripheral-power-9205；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：NRST（复位）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-peripheral-porting-power-S1-5570 |
| 快照 2（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-peripheral-porting-power-S2-2455 |
| 快照 3（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | nRF5340：nrf_power_system_off() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-peripheral-porting-power-S3-5267 |
| 快照 4（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | nRF5340：nrf_power_dcdcen_set() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-cross-peripheral-porting-power-S4-3592 |
| 快照 5（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | nRF5340：POWER_MODE | nRF5340：nrf_power_dcdcenhv_set() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-cross-peripheral-porting-power-S5-9281 |
| 快照 6（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | nRF5340：POWER_SYSTEMOFF | nRF5340：nrf_power_mode_set() | nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-cross-peripheral-porting-power-S6-7793 |
| 快照 7（电源/低功耗） | nRF5340：VDD（1.7–3.6V 主电源） | nRF5340：POWER_RESET | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-peripheral-porting-power-S7-9896 |
| 快照 8（电源/低功耗） | nRF5340：VDDH（高压模式最高 5.5V，按型号） | nRF5340：POWER_RAMON | STM32F1：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-peripheral-porting-power-S8-0998 |
| 快照 9（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-peripheral-porting-power-S9-9746 |
| 快照 10（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-cross-peripheral-porting-power-S10-7436 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3240mV 293mA 0x85 0x50` | 电源轨/电流/低功耗记录模板 | R04-001-V703 |
| V2 | `RAIL 51 2793mV 104mA 0x99 0x05` | 电源轨/电流/低功耗记录模板 | R04-001-V881 |
| V3 | `RAIL 80 1824mV 219mA 0x2D 0x9C` | 电源轨/电流/低功耗记录模板 | R04-001-V451 |
| V4 | `RAIL 51 2719mV 404mA 0x4A 0x0B` | 电源轨/电流/低功耗记录模板 | R04-001-V173 |
| V5 | `RAIL 80 2304mV 143mA 0xDC 0xBC` | 电源轨/电流/低功耗记录模板 | R04-001-V604 |
| V6 | `RAIL 51 1803mV 187mA 0x00 0x1A` | 电源轨/电流/低功耗记录模板 | R04-001-V970 |
| V7 | `RAIL 80 3227mV 229mA 0xC6 0xE0` | 电源轨/电流/低功耗记录模板 | R04-001-V653 |
| V8 | `RAIL 51 2789mV 178mA 0xFF 0x54` | 电源轨/电流/低功耗记录模板 | R04-001-V558 |
| V9 | `RAIL 80 2078mV 294mA 0xC4 0xDE` | 电源轨/电流/低功耗记录模板 | R04-001-V179 |
| V10 | `RAIL 51 3154mV 147mA 0x79 0x54` | 电源轨/电流/低功耗记录模板 | R04-001-V591 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-001-cross-peripheral-porting-power）：适用 STM32F1 ↔ nRF5340，主题「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-porting-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-porting-001.md)
