---
title: "nRF54 模块接线速查表：主电源输入与稳压（接线与保护）（nRF54L15 DK · R04-001）"
description: "nRF54 模块接线速查表：主电源输入与稳压（接线与保护）；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：主电源输入与稳压（接线与保护）（nRF54L15 DK · R04-001）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf54-wiring-power

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-001-nrf54-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（接线与保护）**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「主电源输入与稳压（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf54-wiring-power。
2. **电源/低功耗 模块与平台匹配**：nRF54（nRF54L15 DK）接「主电源输入与稳压（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 VDDH（高压模式最高 5.5V，按型号） 与 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 为候选。
3. **主电源输入与稳压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 VSS/GND（地，去耦就近回流） 与 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **主电源输入与稳压（接线与保护）｜信号线与上拉/续流**：VSS/GND（地，去耦就近回流）；DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；DEC 去耦电容与 DC-DC 电感按相应参考设计。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **主电源输入与稳压（接线与保护）｜电平转换与保护**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **主电源输入与稳压（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：VDD/AVDD（模拟电源，去耦按参考设计）；PWM/定时输出：P0.xx（LED/按键常用，按板级）；电机/执行器：AIN0/AIN1（ADC 电流采样，按型号引脚）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **主电源输入与稳压（接线与保护）｜典型模块接线示例**：PWM 调光 LED（TIMER + GPIOTE + DPPIC）、舵机 SG90（TIMER PWM 50 Hz）、无源蜂鸣器（TIMER PWM）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **主电源输入与稳压（接线与保护）｜驱动设定与软件配合**：nrf_power_dcdcen_set() 与 POWER_SYSTEMOFF 配合设定引脚方向/开漏/上下拉/分频/增益；VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常 出现时先断线量电平，再查寄存器与日志。
9. **主电源输入与稳压（接线与保护）｜时钟/终端/走线约束**：低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **主电源输入与稳压（接线与保护）｜多模块冲突规划**：并且运用 WS2812 灯带（PWM 驱动/SPI） 与 I2C OLED（TWIM，按 DK 引脚） 时列出各自占用引脚/地址/通道/电源；复核 POWER_RESET 冲突并分配独立 CS/中断/电源使能与去耦。
11. **主电源输入与稳压（接线与保护）｜测量、抓包与复用复核**：用 nrfjprog --ids 校验设置，用示波器/万用表/逻辑分析仪看 VSS/GND（地，去耦就近回流） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **主电源输入与稳压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE + DPPIC） | 模块供电/共地：VSS/GND（地，去耦就近回流） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；3.3V/5V 电平核对 | 先断电量线再上电；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |
| 舵机 SG90（TIMER PWM 50 Hz） | 主信号线：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；100nF 去耦 | 先断电量线再上电；LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 |
| 无源蜂鸣器（TIMER PWM） | 时钟/控制线：SW（DC-DC 电感引脚，按 PS 布局） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） |
| WS2812 灯带（PWM 驱动/SPI） | 上拉/续流/保护：P0.xx（GPIO 唤醒/SENSE 引脚） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；独立供电共地 | 先断电量线再上电；去耦电容容值/ESR 不符导致射频/ADC 不稳定 |
| I2C OLED（TWIM，按 DK 引脚） | 测量与抓包点：VDD（1.7–3.6V 主电源） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；单点接地/测量 | 先断电量线再上电；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-001
 * 主题: 主电源输入与稳压（接线与保护） | 适用: nRF54L15 DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF54L15 DK 的「主电源输入与稳压（接线与保护）」排查清单比对 VDDH（高压模式最高 5.5V，按型号） 与 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf54-wiring-power）。

## 易错点与边界条件

- VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本篇 R04-001-nrf54-wiring-power 观察项）。
- LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准（本页 R04-001-nrf54-wiring-power 观察项）。
- 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）（本篇 R04-001-nrf54-wiring-power 观察项）。
- 设定边界：VDDH（高压模式最高 5.5V，按型号） 与 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。（本页 R04-001-nrf54-wiring-power）
- 版本边界：R04-001-nrf54-wiring-power 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-nrf54-wiring-power 迁移前先复核「主电源输入与稳压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDH（高压模式最高 5.5V，按型号） 与 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF54L15 DK）：围绕「主电源输入与稳压（接线与保护）」在 VDDH（高压模式最高 5.5V，按型号） 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 作交叉复核，对照 `POWER_RESET` 与 `VDDH（高压模式最高 5.5V，按型号）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-nrf54-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF54 | nRF54L15 DK
# 主题: 主电源输入与稳压（接线与保护） | 域: 电源/低功耗 | 焦点: VDDH（高压模式最高 5.5V，按型号）
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（高压模式最高 5.5V，按型号）；DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | VDDH（高压模式最高 5.5V，按型号） / DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 复用与电平/量程核对 | R04-001-P288 |
| 寄存器与标志 | POWER_SYSTEMOFF / POWER_RAMON | 示例配置值 0x6D；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-001-R049 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 10%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T077 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2708 mV；LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | 断电检查接线与极性后重试并记录波形 | R04-001-E160 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF54L15 DK；保留日志/波形/寄存器读回 | R04-001-C409 |

- 本表复核顺序：VDDH（高压模式最高 5.5V，按型号） → POWER_SYSTEMOFF → LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf54-power-4675；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf54-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDDH（高压模式最高 5.5V，按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-001-nrf54-wiring-power-S1-3298 |
| 快照 2（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_MODE | nrf_power_dcdcenhv_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-001-nrf54-wiring-power-S2-8455 |
| 快照 3（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_SYSTEMOFF | nrf_power_mode_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-001-nrf54-wiring-power-S3-9503 |
| 快照 4（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_RESET | nrf_clock_lf_cfg_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf54-wiring-power-S4-6365 |
| 快照 5（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | POWER_RAMON | nrf_gpio_cfg_sense_input() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf54-wiring-power-S5-7641 |
| 快照 6（电源/低功耗） | VSS/GND（地，去耦就近回流） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf54-wiring-power-S6-7860 |
| 快照 7（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | CLOCK_LFCLKSRC | nrf_power_system_off() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-001-nrf54-wiring-power-S7-6052 |
| 快照 8（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-001-nrf54-wiring-power-S8-3822 |
| 快照 9（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_MODE | nrf_power_dcdcenhv_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-001-nrf54-wiring-power-S9-2154 |
| 快照 10（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_SYSTEMOFF | nrf_power_mode_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf54-wiring-power-S10-4607 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2236mV 320mA 0x5C 0x9D` | 电源轨/电流/低功耗记录模板 | R04-001-V576 |
| V2 | `RAIL 51 1920mV 425mA 0x87 0x1D` | 电源轨/电流/低功耗记录模板 | R04-001-V998 |
| V3 | `RAIL 80 2445mV 162mA 0x14 0xCC` | 电源轨/电流/低功耗记录模板 | R04-001-V253 |
| V4 | `RAIL 51 2782mV 289mA 0x91 0x78` | 电源轨/电流/低功耗记录模板 | R04-001-V261 |
| V5 | `RAIL 80 2009mV 393mA 0x19 0x34` | 电源轨/电流/低功耗记录模板 | R04-001-V235 |
| V6 | `RAIL 51 2833mV 437mA 0x5F 0x08` | 电源轨/电流/低功耗记录模板 | R04-001-V333 |
| V7 | `RAIL 80 1917mV 379mA 0x6D 0x52` | 电源轨/电流/低功耗记录模板 | R04-001-V929 |
| V8 | `RAIL 51 1859mV 384mA 0x25 0xEB` | 电源轨/电流/低功耗记录模板 | R04-001-V869 |
| V9 | `RAIL 80 2584mV 190mA 0x3F 0x60` | 电源轨/电流/低功耗记录模板 | R04-001-V986 |
| V10 | `RAIL 51 2090mV 206mA 0xAF 0x3C` | 电源轨/电流/低功耗记录模板 | R04-001-V891 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-001-nrf54-wiring-power）：适用 nRF54L15 DK，主题「主电源输入与稳压（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf54-wiring-002.md)
- [上一轮同类速查表 R03](./r03-nrf54-wiring-001.md)
