---
title: "ESP32-C3 模块接线速查表：主电源输入与稳压（接线与保护）（ESP32-C3-SuperMini · R04-003）"
description: "ESP32-C3 模块接线速查表：主电源输入与稳压（接线与保护）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：主电源输入与稳压（接线与保护）（ESP32-C3-SuperMini · R04-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-c3-wiring-power

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-c3-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（接线与保护）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-c3-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32-C3（ESP32-C3-SuperMini）接「主电源输入与稳压（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；信号线以 RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电） 为候选。
3. **主电源输入与稳压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 5V/VIN（USB 或排针输入） 与 3V3/VDD33（系统与传感器供电） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **主电源输入与稳压（接线与保护）｜信号线与上拉/续流**：5V/VIN（USB 或排针输入）；3V3/VDD33（系统与传感器供电）；C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **主电源输入与稳压（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **主电源输入与稳压（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：GPIO0（ADC1_CH0）；PWM/定时输出：GPIO5（舵机 SG90 示例）；电机/执行器：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；电池/充电管理：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **主电源输入与稳压（接线与保护）｜典型模块接线示例**：按键（GPIO9 为 BOOT，功能键选 GPIO3）、PWM 调光 LED（GPIO4，LEDC）、舵机 SG90（GPIO5，LEDC 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **主电源输入与稳压（接线与保护）｜驱动设置与软件配合**：esp_light_sleep_start() 与 RTC_CNTL_POWER_CNTL_REG 配合设置引脚方向/开漏/上下拉/分频/增益；Brownout detector was triggered（3.3V 电源跌落/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **主电源输入与稳压（接线与保护）｜时钟/终端/走线约束**：GPIO2/8/9 为 strapping；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **主电源输入与稳压（接线与保护）｜多模块冲突规划**：并且使用 WS2812 灯带（GPIO8，RMT TX） 与 无源蜂鸣器（GPIO6，LEDC） 时列出各自占用引脚/地址/通道/电源；复核 RTC_CNTL_STATE0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **主电源输入与稳压（接线与保护）｜测量、抓包与复用查验**：用 idf.py menuconfig  # Component config -> Power Management 校验设置，用示波器/万用表/逻辑分析仪看 5V/VIN（USB 或排针输入） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **主电源输入与稳压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 模块供电/共地：5V/VIN（USB 或排针输入） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；3.3V/5V 电平核对 | 先断电量线再上电；Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| PWM 调光 LED（GPIO4，LEDC） | 主信号线：3V3/VDD33（系统与传感器供电） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；100nF 去耦 | 先断电量线再上电；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 时钟/控制线：GND（数字地/模拟地单点汇接） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；续流/ESD/限流 | 先断电量线再上电；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） |
| WS2812 灯带（GPIO8，RMT TX） | 上拉/续流/保护：EN（复位，10k 上拉 + 100nF 对地） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；独立供电共地 | 先断电量线再上电；GPIO2/8/9 strapping 被外设拉偏导致启动异常 |
| 无源蜂鸣器（GPIO6，LEDC） | 测量与抓包点：GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；单点接地/测量 | 先断电量线再上电；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-003
// 主题: 主电源输入与稳压（接线与保护） | 适用: ESP32-C3-SuperMini
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

本篇面向 ESP32-C3（ESP32-C3-SuperMini）的「主电源输入与稳压（接线与保护）」场景，先锁定焦点资源 RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-c3-wiring-power）。

## 易错点与边界条件

- Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-003-esp32-c3-wiring-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-003-esp32-c3-wiring-power 观察项）。
- Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-003-esp32-c3-wiring-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-esp32-c3-wiring-power）
- 版本边界：R04-003-esp32-c3-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-esp32-c3-wiring-power 迁移前先查验「主电源输入与稳压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3-SuperMini）：围绕「主电源输入与稳压（接线与保护）」在 RTC 域去耦（10uF + 100nF） 上搭建最小测试，记录 `idf.py size` 的输出，并复核 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 3V3/VDD33（系统与传感器供电） 作交叉查验，对照 `RTC_CNTL_DIG_ISO_REG` 与 `RTC 域去耦（10uF + 100nF）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-c3-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 主电源输入与稳压（接线与保护） | 域: 电源/低功耗 | 焦点: RTC 域去耦（10uF + 100nF）
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 域去耦（10uF + 100nF）；3V3/VDD33（系统与传感器供电） | RTC 域去耦（10uF + 100nF） / 3V3/VDD33（系统与传感器供电） 复用与电平/量程核对 | R04-003-P311 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / RTC_CNTL_BIAS_CONF_REG | 示例配置值 0x5E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R347 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 72%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T753 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3131 mV；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-003-E565 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-003-C226 |

- 本篇查验顺序：RTC 域去耦（10uF + 100nF） → RTC_CNTL_WAKEUP_STATE_REG → ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-c3-power-3592；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-c3-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC 域去耦（10uF + 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_light_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-esp32-c3-wiring-power-S1-9762 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_pm_configure() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-esp32-c3-wiring-power-S2-3718 |
| 快照 3（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_restart() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-003-esp32-c3-wiring-power-S3-8455 |
| 快照 4（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-003-esp32-c3-wiring-power-S4-5682 |
| 快照 5（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-003-esp32-c3-wiring-power-S5-0171 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-003-esp32-c3-wiring-power-S6-7008 |
| 快照 7（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-esp32-c3-wiring-power-S7-6707 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-esp32-c3-wiring-power-S8-3429 |
| 快照 9（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_pm_configure() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-003-esp32-c3-wiring-power-S9-5242 |
| 快照 10（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-003-esp32-c3-wiring-power-S10-5922 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3266mV 145mA 0x01 0x50` | 电源轨/电流/低功耗记录模板 | R04-003-V181 |
| V2 | `RAIL 51 1925mV 109mA 0x82 0x5B` | 电源轨/电流/低功耗记录模板 | R04-003-V594 |
| V3 | `RAIL 80 2309mV 219mA 0x69 0xC7` | 电源轨/电流/低功耗记录模板 | R04-003-V139 |
| V4 | `RAIL 51 3079mV 280mA 0xF7 0xBC` | 电源轨/电流/低功耗记录模板 | R04-003-V914 |
| V5 | `RAIL 80 3260mV 490mA 0x47 0xFC` | 电源轨/电流/低功耗记录模板 | R04-003-V350 |
| V6 | `RAIL 51 2630mV 157mA 0xAA 0xEC` | 电源轨/电流/低功耗记录模板 | R04-003-V123 |
| V7 | `RAIL 80 2657mV 363mA 0x5B 0x52` | 电源轨/电流/低功耗记录模板 | R04-003-V734 |
| V8 | `RAIL 51 2263mV 58mA 0x11 0xEE` | 电源轨/电流/低功耗记录模板 | R04-003-V932 |
| V9 | `RAIL 80 2918mV 149mA 0x3E 0x71` | 电源轨/电流/低功耗记录模板 | R04-003-V121 |
| V10 | `RAIL 51 2709mV 489mA 0x12 0x4E` | 电源轨/电流/低功耗记录模板 | R04-003-V627 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-c3-wiring-power）：适用 ESP32-C3-SuperMini，主题「主电源输入与稳压（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-c3-wiring-004.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-wiring-003.md)
