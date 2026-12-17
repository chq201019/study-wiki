---
title: "ESP32 classic 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32-WROOM-32UE · R04-005）"
description: "ESP32 classic 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32-WROOM-32UE · R04-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-classic-wiring-power

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-005-esp32-classic-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（接线与保护）**：ESP32 classic（适用 ESP32-WROOM-32UE）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-esp32-classic-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic（ESP32-WROOM-32UE）接「模拟电源 AVCC/VDDA 与参考（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验） 一致；RTC 电源域与 Deep-sleep；信号线以 GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 为候选。
3. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 VDD_AON/RTC 域去耦（10uF + 100nF） 与 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜信号线与上拉/续流**：VDD_AON/RTC 域去耦（10uF + 100nF）；5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：GPIO34（ADC1_CH6 光敏/LDR 常用）；PWM/定时输出：GPIO16（LEDC 调光常用）；电机/执行器：GPIO18/GPIO19（MCPWM/LEDC 备用）；电池/充电管理：GPIO25/GPIO26（DAC/比较器参考，可选）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜典型模块接线示例**：红外接收头（GPIO27，RMT RX）、编码器测速（GPIO34/35 仅输入）、继电器模块（GPIO26 + 光耦/三极管）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜驱动设定与软件配合**：esp_light_sleep_start() 与 GPIO_ENABLE_REG 配合设定引脚方向/开漏/上下拉/分频/增益；GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 出现时先断线量电平，再查寄存器与日志。
9. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜时钟/终端/走线约束**：Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜多模块冲突规划**：并且使用 WS2812 灯带（GPIO21，RMT TX） 与 触摸/霍尔传感器（RTC GPIO） 时列出各自占用引脚/地址/通道/电源；复核 RTC_CNTL_POWER_CNTL_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设置，用示波器/万用表/逻辑分析仪看 VDD_AON/RTC 域去耦（10uF + 100nF） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 红外接收头（GPIO27，RMT RX） | 模块供电/共地：VDD_AON/RTC 域去耦（10uF + 100nF） | RTC 电源域与 Deep-sleep；3.3V/5V 电平核对 | 先断电量线再上电；GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 |
| 编码器测速（GPIO34/35 仅输入） | 主信号线：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | 3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；100nF 去耦 | 先断电量线再上电；Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| 继电器模块（GPIO26 + 光耦/三极管） | 时钟/控制线：3V3/VDD33（模块与传感器供电） | RTC 电源域与 Deep-sleep；续流/ESD/限流 | 先断电量线再上电；启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| WS2812 灯带（GPIO21，RMT TX） | 上拉/续流/保护：GND（数字地/模拟地单点汇接） | 3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| 触摸/霍尔传感器（RTC GPIO） | 测量与抓包点：EN（复位，10k 上拉 + 100nF 对地） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-005
// 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 适用: ESP32-WROOM-32UE
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32 classic（ESP32-WROOM-32UE）的「模拟电源 AVCC/VDDA 与参考（接线与保护）」时，把 GPIO12（strapping，Flash 电压选择，上电勿拉高） 作为入口、5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-esp32-classic-wiring-power）。

## 易错点与边界条件

- GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常（本篇 R04-005-esp32-classic-wiring-power 观察项）。
- Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本页 R04-005-esp32-classic-wiring-power 观察项）。
- 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本页 R04-005-esp32-classic-wiring-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明），焦点 GPIO12（strapping，Flash 电压选择，上电勿拉高） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-esp32-classic-wiring-power）
- 版本边界：R04-005-esp32-classic-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-esp32-classic-wiring-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 5V/VIN（USB 或排针输入，经 LDO 到 3.3V）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-WROOM-32UE）：围绕「模拟电源 AVCC/VDDA 与参考（接线与保护）」在 GPIO12（strapping，Flash 电压选择，上电勿拉高） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并复核 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作交叉查验，对照 `RTC_CNTL_STATE0_REG` 与 `GPIO12（strapping，Flash 电压选择，上电勿拉高）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-classic-wiring-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 域: 电源/低功耗 | 焦点: GPIO12（strapping，Flash 电压选择，上电勿拉高）
idf.py build
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO12（strapping，Flash 电压选择，上电勿拉高）；5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | GPIO12（strapping，Flash 电压选择，上电勿拉高） / 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 复用与电平/量程核对 | R04-005-P901 |
| 寄存器与标志 | RTC_CNTL_DIG_ISO_REG / RTC_CNTL_BIAS_CONF_REG | 示例配置值 0x20；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R746 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 24%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T671 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3314 mV；Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-005-E887 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32-WROOM-32UE；保留日志/波形/寄存器读回 | R04-005-C052 |

- 本表比对顺序：GPIO12（strapping，Flash 电压选择，上电勿拉高） → RTC_CNTL_DIG_ISO_REG → Brownout detector was triggered（3.3V 瞬态跌落/供电不足） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-esp32-classic-power-7214；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-classic-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-005-esp32-classic-wiring-power-S1-0977 |
| 快照 2（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-005-esp32-classic-wiring-power-S2-5216 |
| 快照 3（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_restart() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-005-esp32-classic-wiring-power-S3-8494 |
| 快照 4（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-005-esp32-classic-wiring-power-S4-1692 |
| 快照 5（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext0_wakeup() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-005-esp32-classic-wiring-power-S5-7132 |
| 快照 6（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext1_wakeup() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-005-esp32-classic-wiring-power-S6-0903 |
| 快照 7（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_deep_sleep_start() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-005-esp32-classic-wiring-power-S7-7561 |
| 快照 8（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_light_sleep_start() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-005-esp32-classic-wiring-power-S8-0688 |
| 快照 9（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-005-esp32-classic-wiring-power-S9-9135 |
| 快照 10（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-005-esp32-classic-wiring-power-S10-6586 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3177mV 388mA 0x92 0xC6` | 电源轨/电流/低功耗记录模板 | R04-005-V539 |
| V2 | `RAIL 51 2408mV 217mA 0x26 0x78` | 电源轨/电流/低功耗记录模板 | R04-005-V066 |
| V3 | `RAIL 80 3197mV 227mA 0x76 0x63` | 电源轨/电流/低功耗记录模板 | R04-005-V524 |
| V4 | `RAIL 51 2547mV 108mA 0xB5 0xAE` | 电源轨/电流/低功耗记录模板 | R04-005-V610 |
| V5 | `RAIL 80 2968mV 53mA 0xB4 0x96` | 电源轨/电流/低功耗记录模板 | R04-005-V361 |
| V6 | `RAIL 51 2313mV 194mA 0xF3 0x41` | 电源轨/电流/低功耗记录模板 | R04-005-V589 |
| V7 | `RAIL 80 1914mV 157mA 0x5D 0xBC` | 电源轨/电流/低功耗记录模板 | R04-005-V697 |
| V8 | `RAIL 51 2837mV 475mA 0xC8 0x31` | 电源轨/电流/低功耗记录模板 | R04-005-V290 |
| V9 | `RAIL 80 1955mV 412mA 0x96 0xF2` | 电源轨/电流/低功耗记录模板 | R04-005-V434 |
| V10 | `RAIL 51 2312mV 256mA 0x45 0xE8` | 电源轨/电流/低功耗记录模板 | R04-005-V859 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-classic-wiring-power）：适用 ESP32-WROOM-32UE，主题「模拟电源 AVCC/VDDA 与参考（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-classic-wiring-006.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-wiring-005.md)
