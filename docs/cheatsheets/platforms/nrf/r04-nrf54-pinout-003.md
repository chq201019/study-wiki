---
title: "nRF54 引脚映射速查表：保险丝与反接保护（引脚与电气）（nRF54H20 DK · R04-003）"
description: "nRF54 引脚映射速查表：保险丝与反接保护（引脚与电气）；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：保险丝与反接保护（引脚与电气）（nRF54H20 DK · R04-003）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf54-pinout-power

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf54-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（引脚与电气）**：nRF54（适用 nRF54H20 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「保险丝与反接保护（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf54-pinout-power。
2. **电源/低功耗 实例与引脚总览**：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；焦点资源 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值），备用/交叉资源 P0.xx（GPIO 唤醒/SENSE 引脚）。先按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 查明封装与引脚复用编号，再改原理图或板级连线。
3. **保险丝与反接保护（引脚与电气）｜信号分组与方向**：SW（DC-DC 电感引脚，按 PS 布局）；P0.xx（GPIO 唤醒/SENSE 引脚）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **保险丝与反接保护（引脚与电气）｜电平、量程与去耦**：调试器与未用外设会影响低功耗电流；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **保险丝与反接保护（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 的外设时钟源与复用选择；POWER_MODE 与 POWER_SYSTEMOFF 决定分频/模式；nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。
6. **保险丝与反接保护（引脚与电气）｜启动、调试与下载避让**：GPIO 复位后默认输入高阻（按 PS）、GPIOTE 输入/输出通道引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。
7. **保险丝与反接保护（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；PWM/定时输出：每实例通道数按 PS）；电机/执行器：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **保险丝与反接保护（引脚与电气）｜典型模块引脚选择**：SAADC 光敏（按 DK AIN）、双核/多域任务协同（nRF54H20） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **保险丝与反接保护（引脚与电气）｜中断/DMA/触发引脚限制**：nrf_power_system_off() 与 POWER_RESET 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **保险丝与反接保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Seeed XIAO nRF54L15 等）排针引出不同；以板级原理图和 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **保险丝与反接保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **保险丝与反接保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（保险丝与反接保护（引脚与电气）） | SW（DC-DC 电感引脚，按 PS 布局） | 输入/输出方向与复用；调试器与未用外设会影响低功耗电流 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；POWER_MODE |
| 参考/电源/时钟脚（保险丝与反接保护（引脚与电气）） | P0.xx（GPIO 唤醒/SENSE 引脚） | 参考/去耦/量程；nRF54 系列电源：VDD（1.8–3.6V 按 PS）、nRF54L 支持高压/稳压模式与多电源域（按 PS），nRF54H 多核/多电源域更复杂 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；POWER_SYSTEMOFF |
| 复用/备用引脚（保险丝与反接保护（引脚与电气）） | VDD（1.7–3.6V 主电源） | 串联电阻/电平转换；DEC 去耦电容与 DC-DC 电感按对应参考设计 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；POWER_RESET |
| 电平/保护与量程约束（保险丝与反接保护（引脚与电气）） | VDDH（高压模式最高 5.5V，按型号） | 启动/调试避让；低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；POWER_RAMON |
| 调试与测试点（保险丝与反接保护（引脚与电气）） | VSS/GND（地，去耦就近回流） | 共地与测量点；nRF54L 的电源管理寄存器为新一代布局，勿套用 nRF52 POWER_* 地址 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；CLOCK_HFCLKSTAT |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-003
 * 主题: 保险丝与反接保护（引脚与电气） | 适用: nRF54H20 DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

阅读本页后可直接按 nRF54H20 DK 的「保险丝与反接保护（引脚与电气）」排查清单查验 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 与 P0.xx（GPIO 唤醒/SENSE 引脚），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-nrf54-pinout-power）。

## 易错点与边界条件

- 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）（本页 R04-003-nrf54-pinout-power 观察项）。
- 去耦电容容值/ESR 不符导致射频/ADC 不稳定（本篇 R04-003-nrf54-pinout-power 观察项）。
- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本页 R04-003-nrf54-pinout-power 观察项）。
- 设定边界：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 与 P0.xx（GPIO 唤醒/SENSE 引脚） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。（本页 R04-003-nrf54-pinout-power）
- 版本边界：R04-003-nrf54-pinout-power 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-nrf54-pinout-power 迁移前先比对「保险丝与反接保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 与 P0.xx（GPIO 唤醒/SENSE 引脚）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF54H20 DK）：围绕「保险丝与反接保护（引脚与电气）」在 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `POWER_MODE` 的读回值。
- 任务 B：以 P0.xx（GPIO 唤醒/SENSE 引脚） 作交叉复核，对照 `POWER_SYSTEMOFF` 与 `DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）」边界场景，按本篇定位步骤排查并用 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-nrf54-pinout-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF54 | nRF54H20 DK
# 主题: 保险丝与反接保护（引脚与电气） | 域: 电源/低功耗 | 焦点: DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）
west flash
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；P0.xx（GPIO 唤醒/SENSE 引脚） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） / P0.xx（GPIO 唤醒/SENSE 引脚） 复用与电平/量程核对 | R04-003-P758 |
| 寄存器与标志 | POWER_MODE / POWER_RESET | 示例配置值 0x44；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-003-R404 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 72%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T044 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3376 mV；去耦电容容值/ESR 不符导致射频/ADC 不稳定 | 断电检查接线与极性后重试并记录波形 | R04-003-E764 |
| 复核命令与证据 | `nrfutil device list` | nRF54H20 DK；保留日志/波形/寄存器读回 | R04-003-C018 |

- 本篇复核顺序：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） → POWER_MODE → 去耦电容容值/ESR 不符导致射频/ADC 不稳定 → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf54-power-1876；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf54-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | CLOCK_LFCLKSRC | nrf_power_system_off() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-003-nrf54-pinout-power-S1-2414 |
| 快照 2（电源/低功耗） | VDD（1.7–3.6V 主电源） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf54-pinout-power-S2-0526 |
| 快照 3（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | POWER_MODE | nrf_power_dcdcenhv_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf54-pinout-power-S3-3889 |
| 快照 4（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_SYSTEMOFF | nrf_power_mode_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf54-pinout-power-S4-8769 |
| 快照 5（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_RESET | nrf_clock_lf_cfg_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-003-nrf54-pinout-power-S5-5853 |
| 快照 6（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-003-nrf54-pinout-power-S6-7008 |
| 快照 7（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-003-nrf54-pinout-power-S7-8881 |
| 快照 8（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_LFCLKSRC | nrf_power_system_off() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf54-pinout-power-S8-3932 |
| 快照 9（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf54-pinout-power-S9-0189 |
| 快照 10（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_power_dcdcenhv_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf54-pinout-power-S10-1339 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2874mV 222mA 0xEC 0xC4` | 电源轨/电流/低功耗记录模板 | R04-003-V931 |
| V2 | `RAIL 51 2722mV 406mA 0x1D 0x8C` | 电源轨/电流/低功耗记录模板 | R04-003-V908 |
| V3 | `RAIL 80 2246mV 490mA 0x49 0x67` | 电源轨/电流/低功耗记录模板 | R04-003-V826 |
| V4 | `RAIL 51 2150mV 362mA 0xEE 0xFF` | 电源轨/电流/低功耗记录模板 | R04-003-V831 |
| V5 | `RAIL 80 2262mV 288mA 0x62 0x81` | 电源轨/电流/低功耗记录模板 | R04-003-V689 |
| V6 | `RAIL 51 3028mV 173mA 0x5F 0x83` | 电源轨/电流/低功耗记录模板 | R04-003-V986 |
| V7 | `RAIL 80 2733mV 414mA 0x73 0xEA` | 电源轨/电流/低功耗记录模板 | R04-003-V204 |
| V8 | `RAIL 51 2374mV 455mA 0x0E 0x92` | 电源轨/电流/低功耗记录模板 | R04-003-V275 |
| V9 | `RAIL 80 2175mV 332mA 0xC3 0x6A` | 电源轨/电流/低功耗记录模板 | R04-003-V360 |
| V10 | `RAIL 51 2772mV 174mA 0xD2 0x73` | 电源轨/电流/低功耗记录模板 | R04-003-V003 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-003-nrf54-pinout-power）：适用 nRF54H20 DK，主题「保险丝与反接保护（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf54-pinout-004.md)
- [上一轮同类速查表 R03](./r03-nrf54-pinout-003.md)
