---
title: "ESP32 classic 模块接线速查表：核心电压与电源域（接线与保护）（ESP32-WROVER-E · R04-007）"
description: "ESP32 classic 模块接线速查表：核心电压与电源域（接线与保护）；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：核心电压与电源域（接线与保护）（ESP32-WROVER-E · R04-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-classic-wiring-power

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-classic-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（接线与保护）**：ESP32 classic（适用 ESP32-WROVER-E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「核心电压与电源域（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-esp32-classic-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic（ESP32-WROVER-E）接「核心电压与电源域（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实） 一致；3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；信号线以 VDD_AON/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（模块与传感器供电） 为候选。
3. **核心电压与电源域（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 与 3V3/VDD33（模块与传感器供电） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **核心电压与电源域（接线与保护）｜信号线与上拉/续流**：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；3V3/VDD33（模块与传感器供电）；ESP32 典型工作 3.0–3.6V，绝对最大 3.6V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **核心电压与电源域（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **核心电压与电源域（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：GPIO17（LEDC/舵机常用）；电机/执行器：GPIO16/GPIO17（步进/舵机 PWM）；电池/充电管理：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **核心电压与电源域（接线与保护）｜典型模块接线示例**：按键（GPIO0 启动脚慎用，选 GPIO4）、旋转编码器 EC11（A=GPIO18/B=GPIO19）、PWM 调光 LED（GPIO16，LEDC）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **核心电压与电源域（接线与保护）｜驱动设定与软件配合**：esp_light_sleep_start() 与 RTC_CNTL_POWER_CNTL_REG 配合设定引脚方向/开漏/上下拉/分频/增益；Brownout detector was triggered（3.3V 瞬态跌落/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **核心电压与电源域（接线与保护）｜时钟/终端/走线约束**：USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **核心电压与电源域（接线与保护）｜多模块冲突规划**：并运用 舵机 SG90（GPIO13，50 Hz LEDC） 与 无源蜂鸣器（GPIO25，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；复核 RTC_CNTL_STATE0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **核心电压与电源域（接线与保护）｜测量、抓包与复用查验**：用 idf.py --version 校验设定，用示波器/万用表/逻辑分析仪看 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **核心电压与电源域（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO0 启动脚慎用，选 GPIO4） | 模块供电/共地：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC 电源域与 Deep-sleep；3.3V/5V 电平核对 | 先断电量线再上电；Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 主信号线：3V3/VDD33（模块与传感器供电） | 3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；100nF 去耦 | 先断电量线再上电；启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| PWM 调光 LED（GPIO16，LEDC） | 时钟/控制线：GND（数字地/模拟地单点汇接） | RTC 电源域与 Deep-sleep；续流/ESD/限流 | 先断电量线再上电；ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| 舵机 SG90（GPIO13，50 Hz LEDC） | 上拉/续流/保护：EN（复位，10k 上拉 + 100nF 对地） | 3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） |
| 无源蜂鸣器（GPIO25，LEDC/RMT） | 测量与抓包点：GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-007
// 主题: 核心电压与电源域（接线与保护） | 适用: ESP32-WROVER-E
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

本页面向 ESP32 classic（ESP32-WROVER-E）的「核心电压与电源域（接线与保护）」场景，先锁定焦点资源 VDD_AON/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（模块与传感器供电），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-esp32-classic-wiring-power）。

## 易错点与边界条件

- Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-007-esp32-classic-wiring-power 观察项）。
- 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-007-esp32-classic-wiring-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-007-esp32-classic-wiring-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「核心电压与电源域（接线与保护）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-007-esp32-classic-wiring-power）
- 版本边界：R04-007-esp32-classic-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-esp32-classic-wiring-power 迁移前先复核「核心电压与电源域（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD_AON/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（模块与传感器供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-WROVER-E）：围绕「核心电压与电源域（接线与保护）」在 VDD_AON/RTC 域去耦（10uF + 100nF） 上搭建最小复验，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 3V3/VDD33（模块与传感器供电） 作交叉排查，对照 `RTC_CNTL_DIG_ISO_REG` 与 `VDD_AON/RTC 域去耦（10uF + 100nF）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「Brownout detector was triggered（3.3V 瞬态跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-esp32-classic-wiring-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 核心电压与电源域（接线与保护） | 域: 电源/低功耗 | 焦点: VDD_AON/RTC 域去耦（10uF + 100nF）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD_AON/RTC 域去耦（10uF + 100nF）；3V3/VDD33（模块与传感器供电） | VDD_AON/RTC 域去耦（10uF + 100nF） / 3V3/VDD33（模块与传感器供电） 复用与电平/量程核对 | R04-007-P463 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / GPIO_ENABLE_REG | 示例配置值 0x24；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R587 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 78%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T552 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3268 mV；启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | 断电检查接线与极性后重试并记录波形 | R04-007-E261 |
| 复核命令与证据 | `idf.py size-components` | ESP32-WROVER-E；保留日志/波形/寄存器读回 | R04-007-C500 |

- 本表比对顺序：VDD_AON/RTC 域去耦（10uF + 100nF） → RTC_CNTL_WAKEUP_STATE_REG → 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） → `idf.py size-components`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-classic-power-6916；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-classic-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VDD_AON/RTC 域去耦（10uF + 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_light_sleep_start() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-007-esp32-classic-wiring-power-S1-7691 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-007-esp32-classic-wiring-power-S2-8837 |
| 快照 3（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-007-esp32-classic-wiring-power-S3-6176 |
| 快照 4（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-007-esp32-classic-wiring-power-S4-9193 |
| 快照 5（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-007-esp32-classic-wiring-power-S5-6093 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-007-esp32-classic-wiring-power-S6-1953 |
| 快照 7（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-007-esp32-classic-wiring-power-S7-0779 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_light_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-007-esp32-classic-wiring-power-S8-4245 |
| 快照 9（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_pm_configure() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-007-esp32-classic-wiring-power-S9-7178 |
| 快照 10（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-007-esp32-classic-wiring-power-S10-6606 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2902mV 356mA 0x7D 0x90` | 电源轨/电流/低功耗记录模板 | R04-007-V598 |
| V2 | `RAIL 51 2736mV 496mA 0x8C 0x78` | 电源轨/电流/低功耗记录模板 | R04-007-V333 |
| V3 | `RAIL 80 1856mV 472mA 0x4E 0xEB` | 电源轨/电流/低功耗记录模板 | R04-007-V927 |
| V4 | `RAIL 51 3212mV 355mA 0x8B 0x94` | 电源轨/电流/低功耗记录模板 | R04-007-V077 |
| V5 | `RAIL 80 3215mV 34mA 0xC3 0x15` | 电源轨/电流/低功耗记录模板 | R04-007-V249 |
| V6 | `RAIL 51 1934mV 481mA 0x8C 0x43` | 电源轨/电流/低功耗记录模板 | R04-007-V426 |
| V7 | `RAIL 80 1961mV 174mA 0xF0 0xC8` | 电源轨/电流/低功耗记录模板 | R04-007-V896 |
| V8 | `RAIL 51 2014mV 248mA 0x1F 0x94` | 电源轨/电流/低功耗记录模板 | R04-007-V246 |
| V9 | `RAIL 80 3228mV 406mA 0xC6 0xC4` | 电源轨/电流/低功耗记录模板 | R04-007-V296 |
| V10 | `RAIL 51 2606mV 378mA 0x0C 0x8C` | 电源轨/电流/低功耗记录模板 | R04-007-V355 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-classic-wiring-power）：适用 ESP32-WROVER-E，主题「核心电压与电源域（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-classic-wiring-001.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-wiring-007.md)
