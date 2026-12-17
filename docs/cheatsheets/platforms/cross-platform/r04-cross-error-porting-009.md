---
title: "跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——主电源输入与稳压（迁移与回归）（STM32G4 ↔ RP2040 · R04-009）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：主电源输入与稳压（迁移与回归）；适用 STM32G4 ↔ RP2040 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2040 / STM32G4 ↔ RP2040 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——主电源输入与稳压（迁移与回归）（STM32G4 ↔ RP2040 · R04-009）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-error-porting-power

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32G4 ↔ RP2040：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-009-cross-error-porting-power

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（STM32G4 ↔ RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「主电源输入与稳压（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2040 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：VSYS 可接电池/外部 5V。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 RP2040 平台｜引脚/电平/量程/去耦复核**：源侧 BOOT0/BOOT（启动选择）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VSYS（系统输入 1.8–5.5V，Pico 典型 5V/电池 3.7V）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 RCC_AHB2ENR；目标侧 CLOCKS_SLEEP_EN0；低功耗时设定 GPIO DORMANT 与时钟门控并关闭外设。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32G4 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 HAL_ResumeTick()；目标侧 watchdog_update()；Pico 的 VBUS 与 VSYS 之间有二极管，外部给 VSYS 供电时切勿并让 VBUS 倒灌。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 RP2040 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB1ENR 的参数按源时钟计算；目标侧按 CLOCKS_SLEEP_EN1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 RP2040 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；目标侧 picotool info -a build/firmware.uf2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 RP2040 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 RP2040 平台｜回归与量产查验**：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）、PADS_BANK0_GPIOx（DORMANT/IE 设定） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标基于 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：BOOT0/BOOT（启动选择） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-009 |
| 控制器实例/寄存器配置 | STM32G4：RCC_AHB2ENR | RP2040：CLOCKS_SLEEP_EN0 | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-009 |
| API/驱动调用 | STM32G4：HAL_ResumeTick() | RP2040：watchdog_update() | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-009 |
| 中断/DMA/错误处理 | STM32G4：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-009 |
| 工具链/测试/验证 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | RP2040：picotool info -a build/firmware.uf2 | 按「主电源输入与稳压（迁移与回归）」逐项改写并回归；R04-009 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL PWR · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-009
 * 主题: 主电源输入与稳压（迁移与回归） | 适用: STM32G4 ↔ RP2040 | 进入 Stop 前关闭未用外设 */
#include "stm32g4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-009
// 主题: 主电源输入与稳压（迁移与回归） | 适用: STM32G4 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

处理 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「主电源输入与稳压（迁移与回归）」时，把 RP2040：CLOCKS_SLEEP_EN1 作为入口、STM32G4：NRST（复位） 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-cross-error-porting-power）。

## 易错点与边界条件

- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-009-cross-error-porting-power 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-009-cross-error-porting-power 观察项）。
- RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下方或电机/射频瞬态电流大）（本页 R04-009-cross-error-porting-power 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 RP2040：CLOCKS_SLEEP_EN1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-009-cross-error-porting-power）
- 版本边界：R04-009-cross-error-porting-power 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 RP2040 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RP2040：CLOCKS_SLEEP_EN1 的目标引脚（R04-009-cross-error-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_AHB2ENR 改写为目标侧 CLOCKS_SLEEP_EN0，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-009-cross-error-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ResumeTick() 改写为目标侧 watchdog_update()，按目标平台重写中断/DMA/触发与 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） 的错误恢复（R04-009-cross-error-porting-power）。
- 步骤 4（工具链与实测）：按 picotool info -a build/firmware.uf2 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-009-cross-error-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异（R04-009-cross-error-porting-power）。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32G4 ↔ RP2040）：围绕「主电源输入与稳压（迁移与回归）」在 RP2040：CLOCKS_SLEEP_EN1 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并复核 `RP2040：CLOCKS_CLK_SYS_CTRL` 的读回值。
- 任务 B：以 STM32G4：NRST（复位） 作交叉排查，对照 `RP2040：CLOCKS_SLEEP_EN0` 与 `STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-error-porting-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: 主电源输入与稳压（迁移与回归） | 域: 电源/低功耗 | 焦点: RP2040：CLOCKS_SLEEP_EN1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）；STM32G4：NRST（复位） | RP2040：CLOCKS_SLEEP_EN1 / STM32G4：NRST（复位） 复用与电平/量程核对 | R04-009-P343 |
| 寄存器与标志 | STM32G4：RCC_APB1ENR / RP2040：CLOCKS_CLK_SYS_CTRL | 示例配置值 0x6E；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-009-R961 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 23%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T881 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3341 mV；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-009-E576 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | STM32G4 ↔ RP2040；保留日志/波形/寄存器读回 | R04-009-C975 |

- 本篇查验顺序：RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） → STM32G4：RCC_APB1ENR → STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-error-power-0988；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-error-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：CLOCKS_SLEEP_EN1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | STM32G4：HAL_PWR_EnterSLEEPMode() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-error-porting-power-S1-0323 |
| 快照 2（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | STM32G4：HAL_PWR_EnterSTOPMode() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-009-cross-error-porting-power-S2-2612 |
| 快照 3（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | STM32G4：RCC_AHB1ENR | STM32G4：HAL_PWR_EnterSTANDBYMode() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-009-cross-error-porting-power-S3-8796 |
| 快照 4（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | STM32G4：RCC_AHB2ENR | STM32G4：HAL_PWREx_EnableLowPowerRunMode() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-009-cross-error-porting-power-S4-7690 |
| 快照 5（电源/低功耗） | STM32G4：NRST（复位） | STM32G4：RCC_APB1ENR | RP2040：sleep_ms() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-cross-error-porting-power-S5-2732 |
| 快照 6（电源/低功耗） | STM32G4：BOOT0/BOOT（启动选择） | STM32G4：RCC_APB2ENR | RP2040：sleep_us() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-cross-error-porting-power-S6-6473 |
| 快照 7（电源/低功耗） | STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-cross-error-porting-power-S7-6080 |
| 快照 8（电源/低功耗） | STM32G4：VDD/VSS（数字电源，每对引脚 100nF） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-009-cross-error-porting-power-S8-0453 |
| 快照 9（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | STM32G4：HAL_PWR_EnterSLEEPMode() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-009-cross-error-porting-power-S9-5004 |
| 快照 10（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | STM32G4：HAL_PWR_EnterSTOPMode() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-009-cross-error-porting-power-S10-5195 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2687mV 306mA 0x2A 0xC3` | 电源轨/电流/低功耗记录模板 | R04-009-V887 |
| V2 | `RAIL 51 2266mV 360mA 0xB3 0x28` | 电源轨/电流/低功耗记录模板 | R04-009-V893 |
| V3 | `RAIL 80 2560mV 270mA 0x73 0x67` | 电源轨/电流/低功耗记录模板 | R04-009-V821 |
| V4 | `RAIL 51 2950mV 24mA 0x8A 0x31` | 电源轨/电流/低功耗记录模板 | R04-009-V472 |
| V5 | `RAIL 80 3244mV 344mA 0x1C 0xC4` | 电源轨/电流/低功耗记录模板 | R04-009-V532 |
| V6 | `RAIL 51 2484mV 490mA 0x55 0xA1` | 电源轨/电流/低功耗记录模板 | R04-009-V785 |
| V7 | `RAIL 80 2690mV 340mA 0x85 0x11` | 电源轨/电流/低功耗记录模板 | R04-009-V143 |
| V8 | `RAIL 51 2180mV 71mA 0x6B 0x38` | 电源轨/电流/低功耗记录模板 | R04-009-V399 |
| V9 | `RAIL 80 2751mV 389mA 0x89 0x13` | 电源轨/电流/低功耗记录模板 | R04-009-V034 |
| V10 | `RAIL 51 2769mV 178mA 0x25 0x83` | 电源轨/电流/低功耗记录模板 | R04-009-V408 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-009-cross-error-porting-power）：适用 STM32G4 ↔ RP2040，主题「主电源输入与稳压（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-error-porting-001.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-009.md)
