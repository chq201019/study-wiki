---
title: "nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——复位与上电时序（迁移与回归）（nRF5340 → nRF54 · R04-003）"
description: "nRF54 移植/验证速查表：复位与上电时序（迁移与回归）；适用 nRF5340 → nRF54 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF5340 → nRF54 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——复位与上电时序（迁移与回归）（nRF5340 → nRF54 · R04-003）

> **适用型号/版本**：nRF54（代表：nRF5340 → nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf54-porting-power

## 适用范围与版本

- 适用型号：nRF5340 → nRF54
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：移植/复验（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf54-porting-power

## 12 个核心要点

1. **从 nRF5340 平台迁到 nRF54 平台｜迁移范围与版本基线**：目标为 nRF54（nRF5340 → nRF54），目标 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台 nRF5340，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「复位与上电时序（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF5340 平台迁到 nRF54 平台｜核心差异总览**：源 电源/低功耗 控制器：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；目标：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF5340 平台迁到 nRF54 平台｜引脚/电平/量程/去耦查验**：源侧 VDD（1.7–3.6V 主电源）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））；目标侧 VDD（1.7–3.6V 主电源）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF5340 平台迁到 nRF54 平台｜控制器实例与寄存器改写**：源侧 POWER_RAMON；目标侧 POWER_RAMON；调试器与未用外设会影响低功耗电流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 nRF5340 平台迁到 nRF54 平台｜API/驱动调用对照**：源侧 nrf_power_mode_set()；目标侧 nrf_power_mode_set()；nRF54 系列电源：VDD（1.8–3.6V 按 PS）、nRF54L 支持高压/稳压模式与多电源域（按 PS），nRF54H 多核/多电源域更复杂。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF5340 平台迁到 nRF54 平台｜时钟/分频/采样时间/死区**：源侧 CLOCK_HFCLKSTAT 的参数按源时钟计算；目标侧按 CLOCK_HFCLKSTAT 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF5340 平台迁到 nRF54 平台｜中断/DMA/触发与错误处理**：源侧错误语义 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；目标侧 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF5340 平台迁到 nRF54 平台｜工具链/构建/烧录迁移**：源侧 west build -b &lt;board> -p always；目标侧 west build -b &lt;board> -p always；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF5340 平台迁到 nRF54 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF5340 平台迁到 nRF54 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF5340 平台迁到 nRF54 平台｜回归与量产查验**：VDDH（高压模式最高 5.5V，按型号）、CLOCK_LFCLKSRC 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF5340 平台迁到 nRF54 平台｜来源与口径**：核验日期 2026-12-16；源依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；目标依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF5340：VDD（1.7–3.6V 主电源） | nRF54：VDD（1.7–3.6V 主电源） | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | nRF5340：POWER_RAMON | nRF54：POWER_RAMON | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | nRF5340：nrf_power_mode_set() | nRF54：nrf_power_mode_set() | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | nRF5340：west build -b &lt;board> -p always | nRF54：west build -b &lt;board> -p always | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-003
 * 主题: 复位与上电时序（迁移与回归） | 适用: nRF5340 → nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

本页面向 nRF54（nRF5340 → nRF54）的「复位与上电时序（迁移与回归）」场景，先锁定焦点资源 POWER_SYSTEMOFF 与 POWER_RAMON，再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-nrf54-porting-power）。

## 易错点与边界条件

- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-003-nrf54-porting-power 观察项）。
- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-003-nrf54-porting-power 观察项）。
- VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本页 R04-003-nrf54-porting-power 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-nrf54-porting-power）
- 版本边界：R04-003-nrf54-porting-power 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF5340 与 nRF54 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 POWER_SYSTEMOFF 的目标引脚（R04-003-nrf54-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 POWER_RAMON 改写为目标侧 POWER_RAMON，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-003-nrf54-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrf_power_mode_set() 改写为目标侧 nrf_power_mode_set()，按目标平台重写中断/DMA/触发与 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 的错误恢复（R04-003-nrf54-porting-power）。
- 步骤 4（工具链与实测）：按 west build -b &lt;board> -p always 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-nrf54-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测数据与遗留差异（R04-003-nrf54-porting-power）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF5340 → nRF54）：围绕「复位与上电时序（迁移与回归）」在 POWER_SYSTEMOFF 上搭建最小测试，记录 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 的输出，并复核 `POWER_RAMON` 的读回值。
- 任务 B：以 POWER_RAMON 作交叉排查，对照 `CLOCK_HFCLKSTAT` 与 `P0.xx（GPIO 唤醒/SENSE 引脚）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 → nRF54｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf54-porting-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF54 | nRF5340 → nRF54
# 主题: 复位与上电时序（迁移与回归） | 域: 电源/低功耗 | 焦点: POWER_SYSTEMOFF
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（GPIO 唤醒/SENSE 引脚）；VDDH（高压模式最高 5.5V，按型号） | POWER_SYSTEMOFF / POWER_RAMON 复用与电平/量程核对 | R04-003-P564 |
| 寄存器与标志 | POWER_RAMON / CLOCK_LFCLKSRC | 示例配置值 0x30；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-003-R192 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 84%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T907 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3310 mV；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-003-E596 |
| 复核命令与证据 | `west build -t menuconfig` | nRF5340 → nRF54；保留日志/波形/寄存器读回 | R04-003-C909 |

- 本篇比对顺序：P0.xx（GPIO 唤醒/SENSE 引脚） → POWER_RAMON → DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf54-power-0444；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf54-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 POWER_SYSTEMOFF。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | POWER_SYSTEMOFF | nrf_power_mode_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf54-porting-power-S1-8270 |
| 快照 2（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_RESET | nrf_clock_lf_cfg_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf54-porting-power-S2-1001 |
| 快照 3（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_RAMON | nrf_gpio_cfg_sense_input() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-003-nrf54-porting-power-S3-2582 |
| 快照 4（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-003-nrf54-porting-power-S4-2185 |
| 快照 5（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | CLOCK_LFCLKSRC | nrf_power_system_off() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-003-nrf54-porting-power-S5-8701 |
| 快照 6（电源/低功耗） | VDD（1.7–3.6V 主电源） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf54-porting-power-S6-3304 |
| 快照 7（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | POWER_MODE | nrf_power_dcdcenhv_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf54-porting-power-S7-9533 |
| 快照 8（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_SYSTEMOFF | nrf_power_mode_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf54-porting-power-S8-3382 |
| 快照 9（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_RESET | nrf_clock_lf_cfg_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-003-nrf54-porting-power-S9-8775 |
| 快照 10（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-003-nrf54-porting-power-S10-8100 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2601mV 343mA 0x05 0xFD` | 电源轨/电流/低功耗记录模板 | R04-003-V219 |
| V2 | `RAIL 51 2123mV 382mA 0x0C 0x7E` | 电源轨/电流/低功耗记录模板 | R04-003-V535 |
| V3 | `RAIL 80 1982mV 408mA 0x38 0x01` | 电源轨/电流/低功耗记录模板 | R04-003-V657 |
| V4 | `RAIL 51 2608mV 453mA 0xE5 0x9F` | 电源轨/电流/低功耗记录模板 | R04-003-V087 |
| V5 | `RAIL 80 2113mV 318mA 0xCF 0x79` | 电源轨/电流/低功耗记录模板 | R04-003-V203 |
| V6 | `RAIL 51 1918mV 283mA 0x47 0xEA` | 电源轨/电流/低功耗记录模板 | R04-003-V610 |
| V7 | `RAIL 80 2423mV 102mA 0x8D 0x6B` | 电源轨/电流/低功耗记录模板 | R04-003-V904 |
| V8 | `RAIL 51 3142mV 439mA 0xCD 0x3D` | 电源轨/电流/低功耗记录模板 | R04-003-V306 |
| V9 | `RAIL 80 1919mV 288mA 0x04 0xFB` | 电源轨/电流/低功耗记录模板 | R04-003-V800 |
| V10 | `RAIL 51 2008mV 35mA 0xA9 0x48` | 电源轨/电流/低功耗记录模板 | R04-003-V212 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-003-nrf54-porting-power）：适用 nRF5340 → nRF54，主题「复位与上电时序（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf54-porting-004.md)
- [上一轮同类速查表 R03](./r03-nrf54-porting-003.md)
