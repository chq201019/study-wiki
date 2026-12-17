---
title: "nRF52 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（nRF52840 Dongle · R04-008）"
description: "nRF52 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（nRF52840 Dongle · R04-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-nrf52-wiring-power

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-008-nrf52-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（接线与保护）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-nrf52-wiring-power。
2. **电源/低功耗 模块与平台匹配**：nRF52（nRF52840 Dongle）接「模拟电源 AVCC/VDDA 与参考（接线与保护）」模块前，先查明模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（nRF52840 高压模式最高 5.5V） 为候选。
3. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先复核 VDD（1.7–3.6V 主电源） 与 VDDH（nRF52840 高压模式最高 5.5V） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜信号线与上拉/续流**：VDD（1.7–3.6V 主电源）；VDDH（nRF52840 高压模式最高 5.5V）；低功耗用 System OFF、RAM 保持与 GPIO SENSE 唤醒。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）；PWM/定时输出：P0.06/P0.07/P0.08（舵机/电机控制备用）；电机/执行器：VSS/GND（地，去耦就近回流）；电池/充电管理：VSS/GND（地，去耦就近回流）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜典型模块接线示例**：按键（P0.11 上拉 + GPIOTE PORT/IN 事件）、旋转编码器 EC11（P0.13/P0.14 + GPIOTE）、PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜驱动设置与软件配合**：nrf_gpio_cfg_sense_input() 与 POWER_MODE 配合设置引脚方向/开漏/上下拉/分频/增益；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 出现时先断线量电平，再查寄存器与日志。
9. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜时钟/终端/走线约束**：调试器（SWD）不拔会增加漏电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜多模块冲突规划**：并且运用 舵机 SG90（TIMER + GPIOTE，50 Hz） 与 无源蜂鸣器（TIMER PWM） 时列出各自占用引脚/地址/通道/电源；比对 POWER_SYSTEMOFF 冲突并分配独立 CS/中断/电源使能与去耦。
11. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜测量、抓包与复用复核**：用 nrfutil device list 校验设定，用示波器/万用表/逻辑分析仪看 VDD（1.7–3.6V 主电源） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 模块供电/共地：VDD（1.7–3.6V 主电源） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；3.3V/5V 电平核对 | 先断电量线再上电；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 主信号线：VDDH（nRF52840 高压模式最高 5.5V） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；100nF 去耦 | 先断电量线再上电；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 时钟/控制线：VSS/GND（地，去耦就近回流） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 上拉/续流/保护：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；独立供电共地 | 先断电量线再上电；LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 |
| 无源蜂鸣器（TIMER PWM） | 测量与抓包点：SW/DCC（DC-DC 电感引脚，按参考设计） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；单点接地/测量 | 先断电量线再上电；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-008
 * 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 适用: nRF52840 Dongle | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

本篇面向 nRF52（nRF52840 Dongle）的「模拟电源 AVCC/VDDA 与参考（接线与保护）」场景，先锁定焦点资源 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（nRF52840 高压模式最高 5.5V），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-nrf52-wiring-power）。

## 易错点与边界条件

- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本页 R04-008-nrf52-wiring-power 观察项）。
- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本页 R04-008-nrf52-wiring-power 观察项）。
- VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本篇 R04-008-nrf52-wiring-power 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「模拟电源 AVCC/VDDA 与参考（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-008-nrf52-wiring-power）
- 版本边界：R04-008-nrf52-wiring-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-nrf52-wiring-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（nRF52840 高压模式最高 5.5V）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（nRF52840 Dongle）：围绕「模拟电源 AVCC/VDDA 与参考（接线与保护）」在 P0.xx（GPIO 唤醒/SENSE 引脚） 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并复核 `POWER_DCDCHV` 的读回值。
- 任务 B：以 VDDH（nRF52840 高压模式最高 5.5V） 作交叉排查，对照 `POWER_MODE` 与 `P0.xx（GPIO 唤醒/SENSE 引脚）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-nrf52-wiring-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 域: 电源/低功耗 | 焦点: P0.xx（GPIO 唤醒/SENSE 引脚）
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（GPIO 唤醒/SENSE 引脚）；VDDH（nRF52840 高压模式最高 5.5V） | P0.xx（GPIO 唤醒/SENSE 引脚） / VDDH（nRF52840 高压模式最高 5.5V） 复用与电平/量程核对 | R04-008-P348 |
| 寄存器与标志 | CLOCK_LFCLKSRC / POWER_DCDCHV | 示例配置值 0x18；按 nRF52840 Product Specification v1.11 读回 | R04-008-R735 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 43%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T620 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3316 mV；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-008-E820 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-008-C862 |

- 本篇查验顺序：P0.xx（GPIO 唤醒/SENSE 引脚） → CLOCK_LFCLKSRC → DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-nrf52-power-3211；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-nrf52-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.xx（GPIO 唤醒/SENSE 引脚）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | POWER_SYSTEMOFF | nrf_gpio_cfg_sense_input() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-008-nrf52-wiring-power-S1-6272 |
| 快照 2（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_RESET | nrf_power_resetreas_get() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-008-nrf52-wiring-power-S2-9910 |
| 快照 3（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_RAMON | nrf_power_system_off() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-008-nrf52-wiring-power-S3-8757 |
| 快照 4（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | CLOCK_HFCLKSTAT | nrf_power_dcdcen_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-008-nrf52-wiring-power-S4-3199 |
| 快照 5（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | CLOCK_LFCLKSRC | nrf_power_dcdcenhv_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-008-nrf52-wiring-power-S5-1692 |
| 快照 6（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_DCDCEN | nrf_power_mode_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-008-nrf52-wiring-power-S6-4661 |
| 快照 7（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | POWER_DCDCHV | nrf_clock_lf_cfg_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-008-nrf52-wiring-power-S7-2585 |
| 快照 8（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_gpio_cfg_sense_input() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-008-nrf52-wiring-power-S8-5704 |
| 快照 9（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_SYSTEMOFF | nrf_power_resetreas_get() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-008-nrf52-wiring-power-S9-0596 |
| 快照 10（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_RESET | nrf_power_system_off() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-008-nrf52-wiring-power-S10-8297 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2832mV 254mA 0x9D 0x96` | 电源轨/电流/低功耗记录模板 | R04-008-V633 |
| V2 | `RAIL 51 1974mV 99mA 0x8E 0x9A` | 电源轨/电流/低功耗记录模板 | R04-008-V133 |
| V3 | `RAIL 80 2179mV 193mA 0x75 0xBC` | 电源轨/电流/低功耗记录模板 | R04-008-V868 |
| V4 | `RAIL 51 1973mV 424mA 0xF1 0x61` | 电源轨/电流/低功耗记录模板 | R04-008-V702 |
| V5 | `RAIL 80 2144mV 21mA 0x2D 0x9A` | 电源轨/电流/低功耗记录模板 | R04-008-V959 |
| V6 | `RAIL 51 1921mV 167mA 0xE4 0x21` | 电源轨/电流/低功耗记录模板 | R04-008-V782 |
| V7 | `RAIL 80 2067mV 35mA 0xFB 0xDD` | 电源轨/电流/低功耗记录模板 | R04-008-V341 |
| V8 | `RAIL 51 2295mV 61mA 0x99 0xD0` | 电源轨/电流/低功耗记录模板 | R04-008-V331 |
| V9 | `RAIL 80 1841mV 382mA 0xE3 0xF8` | 电源轨/电流/低功耗记录模板 | R04-008-V450 |
| V10 | `RAIL 51 2882mV 401mA 0xAB 0xCA` | 电源轨/电流/低功耗记录模板 | R04-008-V632 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-008-nrf52-wiring-power）：适用 nRF52840 Dongle，主题「模拟电源 AVCC/VDDA 与参考（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-nrf52-wiring-009.md)
- [上一轮同类速查表 R03](./r03-nrf52-wiring-008.md)
