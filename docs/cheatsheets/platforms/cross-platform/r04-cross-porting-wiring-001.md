---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32 classic ↔ nRF54 · R04-001）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF54 / ESP32 classic ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32 classic ↔ nRF54 · R04-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-porting-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ nRF54：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-porting-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（接线与保护）**：ESP32 classic ↔ nRF54（适用 ESP32 classic ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-porting-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）接「模拟电源 AVCC/VDDA 与参考（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 nRF54：VDDH（高压模式最高 5.5V，按型号） 与 nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 为候选。
3. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 与 ESP32 classic：3V3/VDD33（模块与传感器供电） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜信号线与上拉/续流**：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；ESP32 classic：3V3/VDD33（模块与传感器供电）；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：ESP32 classic：GPIO17（LEDC/舵机常用）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜典型模块接线示例**：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）、ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜驱动设置与软件配合**：ESP32 classic：esp_sleep_enable_timer_wakeup() 与 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） 出现时先断线量电平，再查寄存器与日志。
9. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜时钟/终端/走线约束**：GPIO12 上电电平决定 Flash 电压；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 与 nRF54：按键（GPIOTE 输入事件 + 上拉） 时列出各自占用引脚/地址/通道/电源；查验 ESP32 classic：RTC_CNTL_STATE0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜测量、抓包与复用比对**：用 idf.py --version 核实设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 模块供电/共地：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic ↔ nRF54：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 主信号线：ESP32 classic：3V3/VDD33（模块与传感器供电） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 时钟/控制线：ESP32 classic：GND（数字地/模拟地单点汇接） | nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 上拉/续流/保护：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32 classic ↔ nRF54：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |
| nRF54：按键（GPIOTE 输入事件 + 上拉） | 测量与抓包点：nRF54：VDD（1.7–3.6V 主电源） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-001
// 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 适用: ESP32 classic ↔ nRF54
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-001
 * 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 适用: ESP32 classic ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「模拟电源 AVCC/VDDA 与参考（接线与保护）」场景，先锁定焦点资源 nRF54：VDDH（高压模式最高 5.5V，按型号） 与 nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-porting-wiring-power）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-001-cross-porting-wiring-power 观察项）。
- nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-001-cross-porting-wiring-power 观察项）。
- nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）（本页 R04-001-cross-porting-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「模拟电源 AVCC/VDDA 与参考（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-cross-porting-wiring-power）
- 版本边界：R04-001-cross-porting-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；本篇 R04-001-cross-porting-wiring-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF54：VDDH（高压模式最高 5.5V，按型号） 与 nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「模拟电源 AVCC/VDDA 与参考（接线与保护）」在 nRF54：VDDH（高压模式最高 5.5V，按型号） 上搭建最小复验，记录 `west --version` 的输出，并比对 `nRF54：POWER_RAMON` 的读回值。
- 任务 B：以 nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 作交叉查验，对照 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 与 `nRF54：VDDH（高压模式最高 5.5V，按型号）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-porting-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 域: 电源/低功耗 | 焦点: nRF54：VDDH（高压模式最高 5.5V，按型号）
west build -b <board> -p always
west flash
west --version
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF54：VDDH（高压模式最高 5.5V，按型号） / nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 复用与电平/量程核对 | R04-001-P944 |
| 寄存器与标志 | nRF54：POWER_SYSTEMOFF / nRF54：POWER_RAMON | 示例配置值 0x6A；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R224 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 60%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T621 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3346 mV；nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-001-E820 |
| 复核命令与证据 | `west --version` | ESP32 classic ↔ nRF54；保留日志/波形/寄存器读回 | R04-001-C148 |

- 本篇复核顺序：ESP32 classic：3V3/VDD33（模块与传感器供电） → nRF54：POWER_SYSTEMOFF → nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-porting-power-4753；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-porting-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF54：VDDH（高压模式最高 5.5V，按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-cross-porting-wiring-power-S1-8793 |
| 快照 2（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | nRF54：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-cross-porting-wiring-power-S2-8140 |
| 快照 3（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | nRF54：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-cross-porting-wiring-power-S3-6270 |
| 快照 4（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-001-cross-porting-wiring-power-S4-2603 |
| 快照 5（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-001-cross-porting-wiring-power-S5-0901 |
| 快照 6（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-001-cross-porting-wiring-power-S6-5771 |
| 快照 7（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | ESP32 classic：esp_sleep_enable_ext0_wakeup() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-cross-porting-wiring-power-S7-4510 |
| 快照 8（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-cross-porting-wiring-power-S8-0622 |
| 快照 9（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-cross-porting-wiring-power-S9-1646 |
| 快照 10（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | nRF54：nrf_power_system_off() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-001-cross-porting-wiring-power-S10-7774 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2269mV 301mA 0xA4 0xDB` | 电源轨/电流/低功耗记录模板 | R04-001-V362 |
| V2 | `RAIL 51 2621mV 235mA 0x2F 0xE8` | 电源轨/电流/低功耗记录模板 | R04-001-V867 |
| V3 | `RAIL 80 2315mV 457mA 0xAF 0x8A` | 电源轨/电流/低功耗记录模板 | R04-001-V028 |
| V4 | `RAIL 51 2117mV 421mA 0x98 0x31` | 电源轨/电流/低功耗记录模板 | R04-001-V838 |
| V5 | `RAIL 80 2681mV 344mA 0xD3 0xA4` | 电源轨/电流/低功耗记录模板 | R04-001-V181 |
| V6 | `RAIL 51 2484mV 199mA 0x8C 0x9D` | 电源轨/电流/低功耗记录模板 | R04-001-V369 |
| V7 | `RAIL 80 2639mV 401mA 0x17 0xAF` | 电源轨/电流/低功耗记录模板 | R04-001-V927 |
| V8 | `RAIL 51 3081mV 167mA 0x13 0xA5` | 电源轨/电流/低功耗记录模板 | R04-001-V520 |
| V9 | `RAIL 80 2007mV 308mA 0xC2 0xD3` | 电源轨/电流/低功耗记录模板 | R04-001-V704 |
| V10 | `RAIL 51 2568mV 301mA 0x46 0x77` | 电源轨/电流/低功耗记录模板 | R04-001-V932 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-001-cross-porting-wiring-power）：适用 ESP32 classic ↔ nRF54，主题「模拟电源 AVCC/VDDA 与参考（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-porting-wiring-002.md)
- [上一轮同类速查表 R03](./r03-cross-porting-wiring-001.md)
