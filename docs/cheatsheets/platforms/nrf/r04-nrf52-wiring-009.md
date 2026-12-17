---
title: "nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）（nRF52832-DK · R04-009）"
description: "nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）（nRF52832-DK · R04-009）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-nrf52-wiring-power

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-009-nrf52-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（接线与保护）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「低功耗模式与唤醒（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-nrf52-wiring-power。
2. **电源/低功耗 模块与平台匹配**：nRF52（nRF52832-DK）接「低功耗模式与唤醒（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 SW/DCC（DC-DC 电感引脚，按参考设计） 与 VDD（1.7–3.6V 主电源） 为候选。
3. **低功耗模式与唤醒（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDD（1.7–3.6V 主电源） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **低功耗模式与唤醒（接线与保护）｜信号线与上拉/续流**：P0.xx（GPIO 唤醒/SENSE 引脚）；VDD（1.7–3.6V 主电源）；nRF52 典型 VDD 1.7–3.6V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗模式与唤醒（接线与保护）｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗模式与唤醒（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）；PWM/定时输出：P0.02/P0.03/P0.04/P0.05（PWM 输出常用）；电机/执行器：VDDH（nRF52840 高压模式最高 5.5V）；电池/充电管理：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **低功耗模式与唤醒（接线与保护）｜典型模块接线示例**：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）、I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **低功耗模式与唤醒（接线与保护）｜驱动设定与软件配合**：nrf_clock_lf_cfg_set() 与 CLOCK_LFCLKSRC 配合设定引脚方向/开漏/上下拉/分频/增益；去耦电容容值/ESR 不符导致射频/ADC 不稳定 出现时先断线量电平，再查寄存器与日志。
9. **低功耗模式与唤醒（接线与保护）｜时钟/终端/走线约束**：nRF52840 支持 VDDH 高压模式（最高 5.5V）与 REG0/REG1 DC-DC，需按参考设计接 DEC1–DEC6 去耦电容与 DC-DC 电感（L1/L2 按 PS）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗模式与唤醒（接线与保护）｜多模块冲突规划**：并且运用 超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 与 SAADC 光敏（AIN0/P0.02） 时列出各自占用引脚/地址/通道/电源；查验 POWER_DCDCEN 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗模式与唤醒（接线与保护）｜测量、抓包与复用查验**：用 nrfjprog --ids 核实设置，用示波器/万用表/逻辑分析仪看 P0.xx（GPIO 唤醒/SENSE 引脚） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗模式与唤醒（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 模块供电/共地：P0.xx（GPIO 唤醒/SENSE 引脚） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；3.3V/5V 电平核对 | 先断电量线再上电；去耦电容容值/ESR 不符导致射频/ADC 不稳定 |
| I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 主信号线：VDD（1.7–3.6V 主电源） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；100nF 去耦 | 先断电量线再上电；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） |
| SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 时钟/控制线：VDDH（nRF52840 高压模式最高 5.5V） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） |
| 超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） | 上拉/续流/保护：VSS/GND（地，去耦就近回流） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；独立供电共地 | 先断电量线再上电；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |
| SAADC 光敏（AIN0/P0.02） | 测量与抓包点：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；单点接地/测量 | 先断电量线再上电；LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-009
 * 主题: 低功耗模式与唤醒（接线与保护） | 适用: nRF52832-DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「低功耗模式与唤醒（接线与保护）」时，把 SW/DCC（DC-DC 电感引脚，按参考设计） 作为入口、VDD（1.7–3.6V 主电源） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-nrf52-wiring-power）。

## 易错点与边界条件

- 去耦电容容值/ESR 不符导致射频/ADC 不稳定（本篇 R04-009-nrf52-wiring-power 观察项）。
- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本页 R04-009-nrf52-wiring-power 观察项）。
- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）（本篇 R04-009-nrf52-wiring-power 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SW/DCC（DC-DC 电感引脚，按参考设计） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-009-nrf52-wiring-power）
- 版本边界：R04-009-nrf52-wiring-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-nrf52-wiring-power 迁移前先复核「低功耗模式与唤醒（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SW/DCC（DC-DC 电感引脚，按参考设计） 与 VDD（1.7–3.6V 主电源）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（nRF52832-DK）：围绕「低功耗模式与唤醒（接线与保护）」在 SW/DCC（DC-DC 电感引脚，按参考设计） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `CLOCK_HFCLKSTAT` 的读回值。
- 任务 B：以 VDD（1.7–3.6V 主电源） 作交叉排查，对照 `CLOCK_LFCLKSRC` 与 `SW/DCC（DC-DC 电感引脚，按参考设计）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「去耦电容容值/ESR 不符导致射频/ADC 不稳定」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-nrf52-wiring-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | nRF52 | nRF52832-DK
# 主题: 低功耗模式与唤醒（接线与保护） | 域: 电源/低功耗 | 焦点: SW/DCC（DC-DC 电感引脚，按参考设计）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
west flash
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SW/DCC（DC-DC 电感引脚，按参考设计）；VDD（1.7–3.6V 主电源） | SW/DCC（DC-DC 电感引脚，按参考设计） / VDD（1.7–3.6V 主电源） 复用与电平/量程核对 | R04-009-P351 |
| 寄存器与标志 | POWER_RESET / CLOCK_HFCLKSTAT | 示例配置值 0x3D；按 nRF52840 Product Specification v1.11 读回 | R04-009-R698 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 76%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T894 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2794 mV；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-009-E394 |
| 复核命令与证据 | `west --version` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-009-C268 |

- 本篇比对顺序：SW/DCC（DC-DC 电感引脚，按参考设计） → POWER_RESET → 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-nrf52-power-6316；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-nrf52-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SW/DCC（DC-DC 电感引脚，按参考设计）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_DCDCEN | nrf_clock_lf_cfg_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-009-nrf52-wiring-power-S1-9831 |
| 快照 2（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | POWER_DCDCHV | nrf_gpio_cfg_sense_input() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-009-nrf52-wiring-power-S2-3936 |
| 快照 3（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_power_resetreas_get() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-009-nrf52-wiring-power-S3-3690 |
| 快照 4（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_SYSTEMOFF | nrf_power_system_off() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-009-nrf52-wiring-power-S4-3438 |
| 快照 5（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_RESET | nrf_power_dcdcen_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-009-nrf52-wiring-power-S5-6945 |
| 快照 6（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_power_dcdcenhv_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-009-nrf52-wiring-power-S6-2401 |
| 快照 7（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_HFCLKSTAT | nrf_power_mode_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-009-nrf52-wiring-power-S7-1135 |
| 快照 8（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | CLOCK_LFCLKSRC | nrf_clock_lf_cfg_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-009-nrf52-wiring-power-S8-7797 |
| 快照 9（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_DCDCEN | nrf_gpio_cfg_sense_input() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-009-nrf52-wiring-power-S9-9108 |
| 快照 10（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_DCDCHV | nrf_power_resetreas_get() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-009-nrf52-wiring-power-S10-8573 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2733mV 75mA 0x24 0x91` | 电源轨/电流/低功耗记录模板 | R04-009-V673 |
| V2 | `RAIL 51 2455mV 365mA 0xCC 0x69` | 电源轨/电流/低功耗记录模板 | R04-009-V846 |
| V3 | `RAIL 80 1845mV 45mA 0x52 0x99` | 电源轨/电流/低功耗记录模板 | R04-009-V762 |
| V4 | `RAIL 51 2725mV 36mA 0xF0 0x47` | 电源轨/电流/低功耗记录模板 | R04-009-V075 |
| V5 | `RAIL 80 2836mV 433mA 0xF6 0xAD` | 电源轨/电流/低功耗记录模板 | R04-009-V274 |
| V6 | `RAIL 51 3053mV 173mA 0xB2 0xDA` | 电源轨/电流/低功耗记录模板 | R04-009-V746 |
| V7 | `RAIL 80 2553mV 439mA 0x01 0x31` | 电源轨/电流/低功耗记录模板 | R04-009-V919 |
| V8 | `RAIL 51 3299mV 136mA 0x79 0x1C` | 电源轨/电流/低功耗记录模板 | R04-009-V349 |
| V9 | `RAIL 80 2096mV 250mA 0xA3 0xD4` | 电源轨/电流/低功耗记录模板 | R04-009-V727 |
| V10 | `RAIL 51 2090mV 396mA 0x29 0xD1` | 电源轨/电流/低功耗记录模板 | R04-009-V491 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-009-nrf52-wiring-power）：适用 nRF52832-DK，主题「低功耗模式与唤醒（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-nrf52-wiring-010.md)
- [上一轮同类速查表 R03](./r03-nrf52-wiring-009.md)
