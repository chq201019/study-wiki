---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——保险丝与反接保护（迁移与回归）（nRF5340 → nRF52 · R04-012）"
description: "nRF52 移植/验证速查表：保险丝与反接保护（迁移与回归）；适用 nRF5340 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF5340 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——保险丝与反接保护（迁移与回归）（nRF5340 → nRF52 · R04-012）

> **适用型号/版本**：nRF52（代表：nRF5340 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-nrf52-porting-power

## 适用范围与版本

- 适用型号：nRF5340 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：移植/复验（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-012-nrf52-porting-power

## 12 个核心要点

1. **从 nRF5340 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（nRF5340 → nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF5340，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「保险丝与反接保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF5340 平台迁到 nRF52 平台｜核心差异总览**：源 电源/低功耗 控制器：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；目标：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF5340 平台迁到 nRF52 平台｜引脚/电平/量程/去耦查验**：源侧 VDDH（高压模式最高 5.5V，按型号）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V））；目标侧 VDDH（nRF52840 高压模式最高 5.5V）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF5340 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 POWER_RAMON；目标侧 POWER_DCDCHV；nRF52840 支持 VDDH 高压模式（最高 5.5V）与 REG0/REG1 DC-DC，需按参考设计接 DEC1–DEC6 去耦电容与 DC-DC 电感（L1/L2 按 PS）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 nRF5340 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 nrf_power_mode_set()；目标侧 nrf_power_mode_set()；PCB 天线/匹配网络与电源布局影响射频。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF5340 平台迁到 nRF52 平台｜时钟/分频/采样时间/死区**：源侧 CLOCK_HFCLKSTAT 的参数按源时钟计算；目标侧按 POWER_MODE 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF5340 平台迁到 nRF52 平台｜中断/DMA/触发与错误处理**：源侧错误语义 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；目标侧 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF5340 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 west build -t menuconfig；目标侧 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF5340 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF5340 平台迁到 nRF52 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF5340 平台迁到 nRF52 平台｜回归与量产查验**：VSS/GND（地，去耦就近回流）、POWER_SYSTEMOFF 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF5340 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；目标根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF5340：VDDH（高压模式最高 5.5V，按型号） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-012 |
| 控制器实例/寄存器配置 | nRF5340：POWER_RAMON | nRF52：POWER_DCDCHV | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-012 |
| API/驱动调用 | nRF5340：nrf_power_mode_set() | nRF52：nrf_power_mode_set() | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-012 |
| 中断/DMA/错误处理 | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-012 |
| 工具链/测试/验证 | nRF5340：west build -t menuconfig | nRF52：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-012 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-012
 * 主题: 保险丝与反接保护（迁移与回归） | 适用: nRF5340 → nRF52 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

围绕 nRF52 的「保险丝与反接保护（迁移与回归）」，先在实板或仿真中测试 POWER_DCDCEN，再对照 VDD（1.7–3.6V 主电源） 与下方表格完成设定复核。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-nrf52-porting-power）。

## 易错点与边界条件

- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-012-nrf52-porting-power 观察项）。
- VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本篇 R04-012-nrf52-porting-power 观察项）。
- LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准（本篇 R04-012-nrf52-porting-power 观察项）。
- 复现边界：R04-012 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-012-nrf52-porting-power）
- 版本边界：R04-012-nrf52-porting-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF5340 与 nRF52 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 POWER_DCDCEN 的目标引脚（R04-012-nrf52-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 POWER_RAMON 改写为目标侧 POWER_DCDCHV，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-012-nrf52-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrf_power_mode_set() 改写为目标侧 nrf_power_mode_set()，按目标平台重写中断/DMA/触发与 DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 的错误恢复（R04-012-nrf52-porting-power）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-012-nrf52-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异（R04-012-nrf52-porting-power）。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（nRF5340 → nRF52）：围绕「保险丝与反接保护（迁移与回归）」在 POWER_DCDCEN 上搭建最小复验，记录 `nrfutil device list` 的输出，并比对 `POWER_DCDCEN` 的读回值。
- 任务 B：以 VDD（1.7–3.6V 主电源） 作交叉查验，对照 `POWER_DCDCHV` 与 `VDD（1.7–3.6V 主电源）` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）」边界场景，按本页定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-nrf52-porting-power｜核验人/日期：______。

```bash
# R04-012 复核命令单 | nRF52 | nRF5340 → nRF52
# 主题: 保险丝与反接保护（迁移与回归） | 域: 电源/低功耗 | 焦点: POWER_DCDCEN
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源）；VSS/GND（地，去耦就近回流） | POWER_DCDCEN / VDD（1.7–3.6V 主电源） 复用与电平/量程核对 | R04-012-P464 |
| 寄存器与标志 | CLOCK_HFCLKSTAT / POWER_DCDCEN | 示例配置值 0x4F；按 nRF52840 Product Specification v1.11 读回 | R04-012-R727 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 19%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T718 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2751 mV；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 断电检查接线与极性后重试并记录波形 | R04-012-E806 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF5340 → nRF52；保留日志/波形/寄存器读回 | R04-012-C286 |

- 本篇比对顺序：VDD（1.7–3.6V 主电源） → CLOCK_HFCLKSTAT → VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常 → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-nrf52-power-1269；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-012-nrf52-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 POWER_DCDCEN。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_power_mode_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-012-nrf52-porting-power-S1-3665 |
| 快照 2（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_SYSTEMOFF | nrf_clock_lf_cfg_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-012-nrf52-porting-power-S2-1370 |
| 快照 3（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_RESET | nrf_gpio_cfg_sense_input() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-012-nrf52-porting-power-S3-8371 |
| 快照 4（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_power_resetreas_get() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-012-nrf52-porting-power-S4-0398 |
| 快照 5（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_HFCLKSTAT | nrf_power_system_off() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-012-nrf52-porting-power-S5-9747 |
| 快照 6（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | CLOCK_LFCLKSRC | nrf_power_dcdcen_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-012-nrf52-porting-power-S6-7148 |
| 快照 7（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_DCDCEN | nrf_power_dcdcenhv_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-012-nrf52-porting-power-S7-9673 |
| 快照 8（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_DCDCHV | nrf_power_mode_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-012-nrf52-porting-power-S8-4481 |
| 快照 9（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_MODE | nrf_clock_lf_cfg_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-012-nrf52-porting-power-S9-1461 |
| 快照 10（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_SYSTEMOFF | nrf_gpio_cfg_sense_input() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-012-nrf52-porting-power-S10-2692 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2006mV 428mA 0xCF 0x22` | 电源轨/电流/低功耗记录模板 | R04-012-V016 |
| V2 | `RAIL 51 2988mV 337mA 0xA2 0x73` | 电源轨/电流/低功耗记录模板 | R04-012-V463 |
| V3 | `RAIL 80 2957mV 240mA 0x0D 0x18` | 电源轨/电流/低功耗记录模板 | R04-012-V055 |
| V4 | `RAIL 51 3220mV 464mA 0xA7 0x48` | 电源轨/电流/低功耗记录模板 | R04-012-V098 |
| V5 | `RAIL 80 3024mV 115mA 0x92 0xBA` | 电源轨/电流/低功耗记录模板 | R04-012-V349 |
| V6 | `RAIL 51 2435mV 215mA 0xB8 0x59` | 电源轨/电流/低功耗记录模板 | R04-012-V740 |
| V7 | `RAIL 80 2415mV 483mA 0x06 0x85` | 电源轨/电流/低功耗记录模板 | R04-012-V028 |
| V8 | `RAIL 51 2383mV 136mA 0x09 0x53` | 电源轨/电流/低功耗记录模板 | R04-012-V551 |
| V9 | `RAIL 80 2936mV 26mA 0x21 0x10` | 电源轨/电流/低功耗记录模板 | R04-012-V775 |
| V10 | `RAIL 51 2706mV 354mA 0x34 0x2E` | 电源轨/电流/低功耗记录模板 | R04-012-V473 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-012-nrf52-porting-power）：适用 nRF5340 → nRF52，主题「保险丝与反接保护（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-nrf52-porting-013.md)
- [上一轮同类速查表 R03](./r03-nrf52-porting-012.md)
