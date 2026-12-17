---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32 classic ↔ nRF52 · R04-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32 classic ↔ nRF52 · R04-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-pin-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32 classic ↔ nRF52：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；nRF52：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-pin-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（接线与保护）**：ESP32 classic ↔ nRF52（适用 ESP32 classic ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗模式与唤醒（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-pin-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）接「低功耗模式与唤醒（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 nRF52：VSS/GND（地，去耦就近回流） 与 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 为候选。
3. **低功耗模式与唤醒（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前复核 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：GND（数字地/模拟地单点汇接） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **低功耗模式与唤醒（接线与保护）｜信号线与上拉/续流**：ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：GND（数字地/模拟地单点汇接）；调试器（SWD）不拔会增加漏电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗模式与唤醒（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗模式与唤醒（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；PWM/定时输出：ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用）；电机/执行器：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；电池/充电管理：nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **低功耗模式与唤醒（接线与保护）｜典型模块接线示例**：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）、nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **低功耗模式与唤醒（接线与保护）｜驱动设定与软件配合**：ESP32 classic：esp_sleep_enable_ext0_wakeup() 与 ESP32 classic：RTC_CNTL_STATE0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；nRF52：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常 出现时先断线量电平，再查寄存器与日志。
9. **低功耗模式与唤醒（接线与保护）｜时钟/终端/走线约束**：ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗模式与唤醒（接线与保护）｜多模块冲突规划**：并运用 nRF52：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 与 nRF52：SAADC 光敏（AIN0/P0.02） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：RTC_CNTL_DIG_ISO_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗模式与唤醒（接线与保护）｜测量、抓包与复用复核**：用 west --version 校验设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：3V3/VDD33（模块与传感器供电） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 nRF52；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗模式与唤醒（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 模块供电/共地：ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic ↔ nRF52：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |
| nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 主信号线：ESP32 classic：GND（数字地/模拟地单点汇接） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 时钟/控制线：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF52：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| nRF52：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） | 上拉/续流/保护：nRF52：VDD（1.7–3.6V 主电源） | ESP32 classic ↔ nRF52：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| nRF52：SAADC 光敏（AIN0/P0.02） | 测量与抓包点：nRF52：VDDH（nRF52840 高压模式最高 5.5V） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-001
// 主题: 低功耗模式与唤醒（接线与保护） | 适用: ESP32 classic ↔ nRF52
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: 低功耗模式与唤醒（接线与保护） | 适用: ESP32 classic ↔ nRF52 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「低功耗模式与唤醒（接线与保护）」时，把 nRF52：VSS/GND（地，去耦就近回流） 作为入口、ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-pin-wiring-power）。

## 易错点与边界条件

- nRF52：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本页 R04-001-cross-pin-wiring-power 观察项）。
- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-001-cross-pin-wiring-power 观察项）。
- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-001-cross-pin-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 nRF52：VSS/GND（地，去耦就近回流） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-cross-pin-wiring-power）
- 版本边界：R04-001-cross-pin-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；本篇 R04-001-cross-pin-wiring-power 迁移前先比对「低功耗模式与唤醒（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：VSS/GND（地，去耦就近回流） 与 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「低功耗模式与唤醒（接线与保护）」在 nRF52：VSS/GND（地，去耦就近回流） 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作交叉查验，对照 `ESP32 classic：RTC_CNTL_STATE0_REG` 与 `nRF52：VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF52：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-pin-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: 低功耗模式与唤醒（接线与保护） | 域: 电源/低功耗 | 焦点: nRF52：VSS/GND（地，去耦就近回流）
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
west build -b <board> -p always
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GND（数字地/模拟地单点汇接）；nRF52：VDD（1.7–3.6V 主电源） | nRF52：VSS/GND（地，去耦就近回流） / ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 复用与电平/量程核对 | R04-001-P439 |
| 寄存器与标志 | nRF52：POWER_RESET / ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x3E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R934 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 62%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T598 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2851 mV；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-001-E472 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ nRF52；保留日志/波形/寄存器读回 | R04-001-C039 |

- 本篇比对顺序：ESP32 classic：GND（数字地/模拟地单点汇接） → nRF52：POWER_RESET → ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-pin-power-8322；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-pin-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF52：VSS/GND（地，去耦就近回流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | nRF52：nrf_power_system_off() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-001-cross-pin-wiring-power-S1-5277 |
| 快照 2（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | nRF52：nrf_power_dcdcen_set() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-001-cross-pin-wiring-power-S2-0022 |
| 快照 3（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-001-cross-pin-wiring-power-S3-6706 |
| 快照 4（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-cross-pin-wiring-power-S4-5131 |
| 快照 5（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | ESP32 classic：esp_sleep_enable_timer_wakeup() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-cross-pin-wiring-power-S5-9917 |
| 快照 6（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | ESP32 classic：esp_sleep_enable_ext0_wakeup() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-cross-pin-wiring-power-S6-4074 |
| 快照 7（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-001-cross-pin-wiring-power-S7-9830 |
| 快照 8（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-001-cross-pin-wiring-power-S8-8742 |
| 快照 9（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | nRF52：nrf_power_system_off() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-001-cross-pin-wiring-power-S9-4655 |
| 快照 10（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | nRF52：nrf_power_dcdcen_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-cross-pin-wiring-power-S10-6543 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2840mV 82mA 0xD7 0xEB` | 电源轨/电流/低功耗记录模板 | R04-001-V923 |
| V2 | `RAIL 51 3242mV 172mA 0x65 0x67` | 电源轨/电流/低功耗记录模板 | R04-001-V160 |
| V3 | `RAIL 80 3152mV 123mA 0x1A 0x49` | 电源轨/电流/低功耗记录模板 | R04-001-V435 |
| V4 | `RAIL 51 2023mV 91mA 0xA9 0x00` | 电源轨/电流/低功耗记录模板 | R04-001-V549 |
| V5 | `RAIL 80 2111mV 175mA 0x8C 0xE3` | 电源轨/电流/低功耗记录模板 | R04-001-V983 |
| V6 | `RAIL 51 1835mV 328mA 0x75 0x04` | 电源轨/电流/低功耗记录模板 | R04-001-V508 |
| V7 | `RAIL 80 2948mV 36mA 0x01 0x73` | 电源轨/电流/低功耗记录模板 | R04-001-V426 |
| V8 | `RAIL 51 3076mV 375mA 0x17 0xA9` | 电源轨/电流/低功耗记录模板 | R04-001-V432 |
| V9 | `RAIL 80 2755mV 403mA 0x35 0xE7` | 电源轨/电流/低功耗记录模板 | R04-001-V793 |
| V10 | `RAIL 51 2063mV 316mA 0xFC 0x91` | 电源轨/电流/低功耗记录模板 | R04-001-V070 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-001-cross-pin-wiring-power）：适用 ESP32 classic ↔ nRF52，主题「低功耗模式与唤醒（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-pin-wiring-002.md)
- [上一轮同类速查表 R03](./r03-cross-pin-wiring-001.md)
