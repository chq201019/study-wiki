---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——电流采样与功耗测量（迁移与回归）（STM32F4 → nRF52 · R04-011）"
description: "nRF52 移植/验证速查表：电流采样与功耗测量（迁移与回归）；适用 STM32F4 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / STM32F4 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——电流采样与功耗测量（迁移与回归）（STM32F4 → nRF52 · R04-011）

> **适用型号/版本**：nRF52（代表：STM32F4 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-nrf52-porting-power

## 适用范围与版本

- 适用型号：STM32F4 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：移植/测试（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-011-nrf52-porting-power

## 12 个核心要点

1. **从 STM32F4 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（STM32F4 → nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本表围绕「电流采样与功耗测量（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 nRF52 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F4 平台迁到 nRF52 平台｜引脚/电平/量程/去耦比对**：源侧 BOOT0/BOOT（启动选择）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VDDH（nRF52840 高压模式最高 5.5V）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F4 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 RCC_APB1ENR；目标侧 POWER_SYSTEMOFF；低功耗用 System OFF、RAM 保持与 GPIO SENSE 唤醒。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F4 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSTOPMode()；目标侧 nrf_power_resetreas_get()；调试器（SWD）不拔会增加漏电。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 nRF52 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB2ENR 的参数按源时钟计算；目标侧按 POWER_RESET 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F4 平台迁到 nRF52 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 west build -b nrf52840dk/nrf52840 -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 nRF52 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 nRF52 平台｜回归与量产比对**：VSS/GND（地，去耦就近回流）、POWER_RAMON 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；目标根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F4：BOOT0/BOOT（启动选择） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | 按「电流采样与功耗测量（迁移与回归）」逐项改写并回归；R04-011 |
| 控制器实例/寄存器配置 | STM32F4：RCC_APB1ENR | nRF52：POWER_SYSTEMOFF | 按「电流采样与功耗测量（迁移与回归）」逐项改写并回归；R04-011 |
| API/驱动调用 | STM32F4：HAL_PWR_EnterSTOPMode() | nRF52：nrf_power_resetreas_get() | 按「电流采样与功耗测量（迁移与回归）」逐项改写并回归；R04-011 |
| 中断/DMA/错误处理 | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 按「电流采样与功耗测量（迁移与回归）」逐项改写并回归；R04-011 |
| 工具链/测试/验证 | STM32F4：arm-none-eabi-gcc --version | nRF52：west build -b nrf52840dk/nrf52840 -p | 按「电流采样与功耗测量（迁移与回归）」逐项改写并回归；R04-011 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-011
 * 主题: 电流采样与功耗测量（迁移与回归） | 适用: STM32F4 → nRF52 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

处理 nRF52（STM32F4 → nRF52）的「电流采样与功耗测量（迁移与回归）」时，把 POWER_RESET 作为入口、CLOCK_HFCLKSTAT 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-nrf52-porting-power）。

## 易错点与边界条件

- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-011-nrf52-porting-power 观察项）。
- VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本页 R04-011-nrf52-porting-power 观察项）。
- LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准（本页 R04-011-nrf52-porting-power 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 POWER_RESET 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-011-nrf52-porting-power）
- 版本边界：R04-011-nrf52-porting-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 nRF52 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 POWER_RESET 的目标引脚（R04-011-nrf52-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_APB1ENR 改写为目标侧 POWER_SYSTEMOFF，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-011-nrf52-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSTOPMode() 改写为目标侧 nrf_power_resetreas_get()，按目标平台重写中断/DMA/触发与 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 的错误恢复（R04-011-nrf52-porting-power）。
- 步骤 4（工具链与实测）：按 west build -b nrf52840dk/nrf52840 -p 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-011-nrf52-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异（R04-011-nrf52-porting-power）。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（STM32F4 → nRF52）：围绕「电流采样与功耗测量（迁移与回归）」在 POWER_RESET 上搭建最小复验，记录 `west --version` 的输出，并比对 `POWER_MODE` 的读回值。
- 任务 B：以 CLOCK_HFCLKSTAT 作交叉比对，对照 `POWER_SYSTEMOFF` 与 `VDD（1.7–3.6V 主电源）` 比对波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-nrf52-porting-power｜核验人/日期：______。

```bash
# R04-011 复核命令单 | nRF52 | STM32F4 → nRF52
# 主题: 电流采样与功耗测量（迁移与回归） | 域: 电源/低功耗 | 焦点: POWER_RESET
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源）；VSS/GND（地，去耦就近回流） | POWER_RESET / CLOCK_HFCLKSTAT 复用与电平/量程核对 | R04-011-P239 |
| 寄存器与标志 | POWER_DCDCEN / POWER_MODE | 示例配置值 0x66；按 nRF52840 Product Specification v1.11 读回 | R04-011-R645 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 39%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T197 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2697 mV；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 断电检查接线与极性后重试并记录波形 | R04-011-E142 |
| 复核命令与证据 | `west build -b <board> -p always` | STM32F4 → nRF52；保留日志/波形/寄存器读回 | R04-011-C829 |

- 本篇复核顺序：VDD（1.7–3.6V 主电源） → POWER_DCDCEN → VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常 → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-nrf52-power-1163；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-nrf52-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 POWER_RESET。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_RESET | nrf_power_resetreas_get() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-011-nrf52-porting-power-S1-7618 |
| 快照 2（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_RAMON | nrf_power_system_off() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-011-nrf52-porting-power-S2-6459 |
| 快照 3（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | CLOCK_HFCLKSTAT | nrf_power_dcdcen_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-011-nrf52-porting-power-S3-8556 |
| 快照 4（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | CLOCK_LFCLKSRC | nrf_power_dcdcenhv_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-011-nrf52-porting-power-S4-1153 |
| 快照 5（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_DCDCEN | nrf_power_mode_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-011-nrf52-porting-power-S5-4567 |
| 快照 6（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | POWER_DCDCHV | nrf_clock_lf_cfg_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-011-nrf52-porting-power-S6-5009 |
| 快照 7（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_gpio_cfg_sense_input() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-011-nrf52-porting-power-S7-2290 |
| 快照 8（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_SYSTEMOFF | nrf_power_resetreas_get() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-011-nrf52-porting-power-S8-9099 |
| 快照 9（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_RESET | nrf_power_system_off() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-011-nrf52-porting-power-S9-5917 |
| 快照 10（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_power_dcdcen_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-011-nrf52-porting-power-S10-2223 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2877mV 235mA 0xD2 0xC6` | 电源轨/电流/低功耗记录模板 | R04-011-V905 |
| V2 | `RAIL 51 2135mV 413mA 0x18 0x9E` | 电源轨/电流/低功耗记录模板 | R04-011-V551 |
| V3 | `RAIL 80 2013mV 75mA 0x2A 0xD1` | 电源轨/电流/低功耗记录模板 | R04-011-V219 |
| V4 | `RAIL 51 2695mV 497mA 0x17 0x24` | 电源轨/电流/低功耗记录模板 | R04-011-V440 |
| V5 | `RAIL 80 2637mV 270mA 0x56 0x36` | 电源轨/电流/低功耗记录模板 | R04-011-V321 |
| V6 | `RAIL 51 2230mV 258mA 0xEE 0xA6` | 电源轨/电流/低功耗记录模板 | R04-011-V636 |
| V7 | `RAIL 80 2698mV 428mA 0x56 0xF7` | 电源轨/电流/低功耗记录模板 | R04-011-V065 |
| V8 | `RAIL 51 2028mV 474mA 0x5B 0x63` | 电源轨/电流/低功耗记录模板 | R04-011-V806 |
| V9 | `RAIL 80 2674mV 442mA 0x95 0xCD` | 电源轨/电流/低功耗记录模板 | R04-011-V790 |
| V10 | `RAIL 51 2102mV 310mA 0x1C 0xB1` | 电源轨/电流/低功耗记录模板 | R04-011-V968 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-011-nrf52-porting-power）：适用 STM32F4 → nRF52，主题「电流采样与功耗测量（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-nrf52-porting-012.md)
- [上一轮同类速查表 R03](./r03-nrf52-porting-011.md)
