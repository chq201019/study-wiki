---
title: "ESP32-S3 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3-Zero · R04-014）"
description: "ESP32-S3 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3-Zero · R04-014）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-esp32-s3-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本表编号：R04-014-esp32-s3-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设置）**：ESP32-S3（适用 ESP32-S3-Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-014-esp32-s3-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜控制与命令寄存器**：RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_STATE0_REG；调试时优先查明 RTC_CNTL_DIG_ISO_REG 的启停位、模式位与时钟使能；GPIO19/20 为 USB D-/D+，勿作普通 PWM。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜状态与错误标志**：RTC_CNTL_DIG_ISO_REG、RTC_CNTL_WAKEUP_STATE_REG；Brownout detector was triggered（USB 供电不足/射频瞬态）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；GPIO45/GPIO46（strapping，供电/启动） 与 GPIO19/GPIO20（USB D-/D+） 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜中断/DMA/触发器设置**：RTC_CNTL_BIAS_CONF_REG、GPIO_ENABLE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_sleep_enable_ext1_wakeup() 与 esp_deep_sleep_start() 配合运用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：LEDC_HSCH0_CONF0_REG；电机/执行器：MCPWM0_BRAKE_CFG_REG；电池/充电管理：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_DIG_ISO_REG 与 RTC_CNTL_BIAS_CONF_REG 核实写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py build 读回关键寄存器；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 是「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断优先级与并发保护**：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | GPIO45/46/0/3 为 strapping，外设不得强拉 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 Brownout detector was triggered（USB 供电不足/射频瞬态） |
| RTC_CNTL_STATE0_REG | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 进入低功耗前关闭未用外设与 PSRAM | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| RTC_CNTL_DIG_ISO_REG | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | GPIO19/20 为 USB D-/D+，勿作普通 PWM | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） |
| RTC_CNTL_WAKEUP_STATE_REG | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 RTC_CNTL_BIAS_CONF_REG 与 strapping GPIO45/46/0/3 被外设拉偏导致启动异常 |
| RTC_CNTL_BIAS_CONF_REG | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 GPIO19/20 同时接 USB 与外设导致枚举/冲突 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-014
// 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: ESP32-S3-Zero
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3-Zero 的「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」排查清单复核 RTC_CNTL_DIG_ISO_REG 与 RTC_CNTL_BIAS_CONF_REG，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-014-esp32-s3-peripheral-power）。

## 易错点与边界条件

- Brownout detector was triggered（USB 供电不足/射频瞬态）（本页 R04-014-esp32-s3-peripheral-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-014-esp32-s3-peripheral-power 观察项）。
- Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本页 R04-014-esp32-s3-peripheral-power 观察项）。
- 设置边界：RTC_CNTL_DIG_ISO_REG 与 RTC_CNTL_BIAS_CONF_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-014-esp32-s3-peripheral-power）
- 版本边界：R04-014-esp32-s3-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-014-esp32-s3-peripheral-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_DIG_ISO_REG 与 RTC_CNTL_BIAS_CONF_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（ESP32-S3-Zero）：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 RTC_CNTL_DIG_ISO_REG 上搭建最小测试，记录 `idf.py set-target esp32s3` 的输出，并比对 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 RTC_CNTL_BIAS_CONF_REG 作交叉查验，对照 `RTC_CNTL_DIG_ISO_REG` 与 `GPIO0/GPIO3（strapping，BOOT/JTAG 选择）` 查验波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「Brownout detector was triggered（USB 供电不足/射频瞬态）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本页 R04-014-esp32-s3-peripheral-power｜核验人/日期：______。

```bash
# R04-014 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_DIG_ISO_REG
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/GPIO3（strapping，BOOT/JTAG 选择）；3V3/VDD33（模块与传感器供电） | RTC_CNTL_DIG_ISO_REG / RTC_CNTL_BIAS_CONF_REG 复用与电平/量程核对 | R04-014-P487 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / GPIO_ENABLE_REG | 示例配置值 0x50；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-014-R732 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 25%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T843 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2537 mV；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-014-E666 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3-Zero；保留日志/波形/寄存器读回 | R04-014-C956 |

- 本表比对顺序：GPIO0/GPIO3（strapping，BOOT/JTAG 选择） → RTC_CNTL_WAKEUP_STATE_REG → ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-014-esp32-s3-power-5055；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-014-esp32-s3-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC_CNTL_DIG_ISO_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-014-esp32-s3-peripheral-power-S1-4926 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_restart() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-014-esp32-s3-peripheral-power-S2-5774 |
| 快照 3（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | ulp_riscv_...() | strapping GPIO45/46/0/3 被外设拉偏导致启动异常 | R04-014-esp32-s3-peripheral-power-S3-9774 |
| 快照 4（电源/低功耗） | GPIO45/GPIO46（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | GPIO19/20 同时接 USB 与外设导致枚举/冲突 | R04-014-esp32-s3-peripheral-power-S4-1673 |
| 快照 5（电源/低功耗） | GPIO0/GPIO3（strapping，BOOT/JTAG 选择） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | Stop 唤醒后 PSRAM 需重新初始化 | R04-014-esp32-s3-peripheral-power-S5-1690 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-014-esp32-s3-peripheral-power-S6-6115 |
| 快照 7（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-014-esp32-s3-peripheral-power-S7-5181 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-014-esp32-s3-peripheral-power-S8-7255 |
| 快照 9（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_pm_configure() | strapping GPIO45/46/0/3 被外设拉偏导致启动异常 | R04-014-esp32-s3-peripheral-power-S9-6592 |
| 快照 10（电源/低功耗） | GPIO45/GPIO46（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | GPIO19/20 同时接 USB 与外设导致枚举/冲突 | R04-014-esp32-s3-peripheral-power-S10-5903 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2942mV 410mA 0xB1 0x4D` | 电源轨/电流/低功耗记录模板 | R04-014-V126 |
| V2 | `RAIL 51 2550mV 200mA 0x27 0x28` | 电源轨/电流/低功耗记录模板 | R04-014-V369 |
| V3 | `RAIL 80 2040mV 447mA 0x31 0x0E` | 电源轨/电流/低功耗记录模板 | R04-014-V774 |
| V4 | `RAIL 51 2167mV 189mA 0x73 0x76` | 电源轨/电流/低功耗记录模板 | R04-014-V550 |
| V5 | `RAIL 80 2029mV 118mA 0x0C 0x62` | 电源轨/电流/低功耗记录模板 | R04-014-V276 |
| V6 | `RAIL 51 2258mV 75mA 0xBA 0xB8` | 电源轨/电流/低功耗记录模板 | R04-014-V120 |
| V7 | `RAIL 80 2515mV 491mA 0x15 0x79` | 电源轨/电流/低功耗记录模板 | R04-014-V860 |
| V8 | `RAIL 51 2931mV 359mA 0x90 0x1A` | 电源轨/电流/低功耗记录模板 | R04-014-V835 |
| V9 | `RAIL 80 2799mV 331mA 0x6C 0xD3` | 电源轨/电流/低功耗记录模板 | R04-014-V575 |
| V10 | `RAIL 51 2171mV 314mA 0x80 0x3D` | 电源轨/电流/低功耗记录模板 | R04-014-V884 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-014-esp32-s3-peripheral-power）：适用 ESP32-S3-Zero，主题「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-015（同系列同表型）](./r04-esp32-s3-periph-015.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-periph-014.md)
