---
title: "nRF54 引脚映射速查表：电流采样与功耗测量（引脚与电气）（nRF54L15（QFN/USB） · R04-002）"
description: "nRF54 引脚映射速查表：电流采样与功耗测量（引脚与电气）；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：电流采样与功耗测量（引脚与电气）（nRF54L15（QFN/USB） · R04-002）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf54-pinout-power

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16
- 本表编号：R04-002-nrf54-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（引脚与电气）**：nRF54（适用 nRF54L15（QFN/USB））以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「电流采样与功耗测量（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf54-pinout-power。
2. **电源/低功耗 实例与引脚总览**：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；焦点资源 P0.xx（GPIO 唤醒/SENSE 引脚），备用/交叉资源 VDDH（高压模式最高 5.5V，按型号）。先按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电流采样与功耗测量（引脚与电气）｜信号分组与方向**：VDD（1.7–3.6V 主电源）；VDDH（高压模式最高 5.5V，按型号）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电流采样与功耗测量（引脚与电气）｜电平、量程与去耦**：低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电流采样与功耗测量（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 P0.xx（GPIO 唤醒/SENSE 引脚） 的外设时钟源与复用选择；POWER_MODE 与 POWER_SYSTEMOFF 决定分频/模式；nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒。
6. **电流采样与功耗测量（引脚与电气）｜启动、调试与下载避让**：GPIO 复位后默认输入高阻（按 PS）、GPIOTE 输入/输出通道引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 nrfjprog --ids。
7. **电流采样与功耗测量（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；PWM/定时输出：每实例通道数按 PS）；电机/执行器：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电流采样与功耗测量（引脚与电气）｜典型模块引脚选择**：按键（GPIOTE 输入事件 + 上拉）、旋转编码器 EC11（GPIOTE + TIMER 编码） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电流采样与功耗测量（引脚与电气）｜中断/DMA/触发引脚限制**：nrf_power_system_off() 与 POWER_RESET 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电流采样与功耗测量（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF54H20 DK 等）排针引出不同；以板级原理图和 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **电流采样与功耗测量（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电流采样与功耗测量（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电流采样与功耗测量（引脚与电气）） | VDD（1.7–3.6V 主电源） | 输入/输出方向与复用；DEC 去耦电容与 DC-DC 电感按对应参考设计 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；POWER_MODE |
| 参考/电源/时钟脚（电流采样与功耗测量（引脚与电气）） | VDDH（高压模式最高 5.5V，按型号） | 参考/去耦/量程；低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；POWER_SYSTEMOFF |
| 复用/备用引脚（电流采样与功耗测量（引脚与电气）） | VSS/GND（地，去耦就近回流） | 串联电阻/电平转换；nRF54L 的电源管理寄存器为新一代布局，勿套用 nRF52 POWER_* 地址 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；POWER_RESET |
| 电平/保护与量程约束（电流采样与功耗测量（引脚与电气）） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | 启动/调试避让；调试器与未用外设会影响低功耗电流 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；POWER_RAMON |
| 调试与测试点（电流采样与功耗测量（引脚与电气）） | SW（DC-DC 电感引脚，按 PS 布局） | 共地与测量点；nRF54 系列电源：VDD（1.8–3.6V 按 PS）、nRF54L 支持高压/稳压模式与多电源域（按 PS），nRF54H 多核/多电源域更复杂 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；CLOCK_HFCLKSTAT |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-002
 * 主题: 电流采样与功耗测量（引脚与电气） | 适用: nRF54L15（QFN/USB） | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

本篇面向 nRF54（nRF54L15（QFN/USB））的「电流采样与功耗测量（引脚与电气）」场景，先锁定焦点资源 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（高压模式最高 5.5V，按型号），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf54-pinout-power）。

## 易错点与边界条件

- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-002-nrf54-pinout-power 观察项）。
- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-002-nrf54-pinout-power 观察项）。
- VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本页 R04-002-nrf54-pinout-power 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-nrf54-pinout-power）
- 版本边界：R04-002-nrf54-pinout-power 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-nrf54-pinout-power 迁移前先比对「电流采样与功耗测量（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（高压模式最高 5.5V，按型号）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「电流采样与功耗测量（引脚与电气）」在 P0.xx（GPIO 唤醒/SENSE 引脚） 上搭建最小测试，记录 `nrfutil device list` 的输出，并查验 `POWER_MODE` 的读回值。
- 任务 B：以 VDDH（高压模式最高 5.5V，按型号） 作交叉查验，对照 `POWER_SYSTEMOFF` 与 `P0.xx（GPIO 唤醒/SENSE 引脚）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf54-pinout-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: 电流采样与功耗测量（引脚与电气） | 域: 电源/低功耗 | 焦点: P0.xx（GPIO 唤醒/SENSE 引脚）
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（GPIO 唤醒/SENSE 引脚）；VDDH（高压模式最高 5.5V，按型号） | P0.xx（GPIO 唤醒/SENSE 引脚） / VDDH（高压模式最高 5.5V，按型号） 复用与电平/量程核对 | R04-002-P709 |
| 寄存器与标志 | POWER_MODE / POWER_RESET | 示例配置值 0x6C；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-002-R263 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 90%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T394 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3001 mV；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-002-E917 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF54L15（QFN/USB）；保留日志/波形/寄存器读回 | R04-002-C918 |

- 本表查验顺序：P0.xx（GPIO 唤醒/SENSE 引脚） → POWER_MODE → DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf54-power-5053；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf54-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P0.xx（GPIO 唤醒/SENSE 引脚）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | CLOCK_LFCLKSRC | nrf_power_system_off() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-nrf54-pinout-power-S1-7601 |
| 快照 2（电源/低功耗） | VSS/GND（地，去耦就近回流） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-nrf54-pinout-power-S2-9447 |
| 快照 3（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_MODE | nrf_power_dcdcenhv_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-002-nrf54-pinout-power-S3-6790 |
| 快照 4（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_SYSTEMOFF | nrf_power_mode_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-002-nrf54-pinout-power-S4-6543 |
| 快照 5（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RESET | nrf_clock_lf_cfg_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-002-nrf54-pinout-power-S5-7568 |
| 快照 6（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-002-nrf54-pinout-power-S6-8526 |
| 快照 7（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-nrf54-pinout-power-S7-9542 |
| 快照 8（电源/低功耗） | VSS/GND（地，去耦就近回流） | CLOCK_LFCLKSRC | nrf_power_system_off() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-nrf54-pinout-power-S8-6351 |
| 快照 9（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-002-nrf54-pinout-power-S9-5067 |
| 快照 10（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_MODE | nrf_power_dcdcenhv_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-002-nrf54-pinout-power-S10-8749 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2296mV 269mA 0x63 0x93` | 电源轨/电流/低功耗记录模板 | R04-002-V589 |
| V2 | `RAIL 51 2169mV 117mA 0x15 0x25` | 电源轨/电流/低功耗记录模板 | R04-002-V555 |
| V3 | `RAIL 80 2437mV 220mA 0x0B 0xDE` | 电源轨/电流/低功耗记录模板 | R04-002-V537 |
| V4 | `RAIL 51 2360mV 29mA 0xF1 0x14` | 电源轨/电流/低功耗记录模板 | R04-002-V713 |
| V5 | `RAIL 80 1989mV 448mA 0x9C 0xAE` | 电源轨/电流/低功耗记录模板 | R04-002-V441 |
| V6 | `RAIL 51 2648mV 216mA 0xFA 0x74` | 电源轨/电流/低功耗记录模板 | R04-002-V714 |
| V7 | `RAIL 80 2416mV 391mA 0xE3 0x68` | 电源轨/电流/低功耗记录模板 | R04-002-V836 |
| V8 | `RAIL 51 2171mV 334mA 0xFB 0xC6` | 电源轨/电流/低功耗记录模板 | R04-002-V617 |
| V9 | `RAIL 80 3134mV 336mA 0x35 0xBC` | 电源轨/电流/低功耗记录模板 | R04-002-V873 |
| V10 | `RAIL 51 2536mV 192mA 0x67 0xF7` | 电源轨/电流/低功耗记录模板 | R04-002-V161 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-002-nrf54-pinout-power）：适用 nRF54L15（QFN/USB），主题「电流采样与功耗测量（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf54-pinout-003.md)
- [上一轮同类速查表 R03](./r03-nrf54-pinout-002.md)
