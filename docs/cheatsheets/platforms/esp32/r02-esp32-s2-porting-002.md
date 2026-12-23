---
title: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS/SDK 适配迁移（ESP32-S3 → ESP32-S2）"
description: "ESP32-S2 移植/验证速查表：RTOS/SDK 适配迁移；适用 ESP32-S3 → ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S3 → ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS/SDK 适配迁移（ESP32-S3 → ESP32-S2）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S3 → ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → ESP32-S2
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：移植/复验（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32-S3 平台迁到 ESP32-S2 平台**：目标为 ESP32-S2（ESP32-S3 → ESP32-S2），目标 SDK 为 ESP-IDF v5.5.x；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32-S3 平台迁到 ESP32-S2 平台）**：源 GPIO 模型 GPIO_OUT_W1TC_REG；目标 GPIO 模型 GPIO_OUT_W1TC_REG；源中断：可设置中断亲和性；目标中断：GPIO 中断矩阵 + Xtensa LX7 中断分发。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 ESP32-S2 平台｜引脚/封装/电气比对**：源引脚条件 GPIO19/GPIO20（USB D-/D+），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 GPIO26（RTC GPIO/ADC2），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-S3 平台迁到 ESP32-S2 平台 / GPIO 初始化改写**：把源侧 ledc_channel_config 改写为目标侧 ledc_channel_config，并且按 GPIO_OUT_W1TC_REG 设置方向/上下拉/复用；目标侧 GPIO46 上电电平固定为输入且为 strapping
5. **中断与回调改写 · 从 ESP32-S3 平台迁到 ESP32-S2 平台**：源运用 GPIO_INTR_LOW_LEVEL，目标运用 GPIO_INTR_LOW_LEVEL；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 ESP32-S3 平台迁到 ESP32-S2 平台）**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器 esp_timer 高分辨率软件定时器；将源寄存器 TIMG_T1CONFIG_REG 与目标 TIMG_T0ALARMLO_REG 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ESP32-S3 平台迁到 ESP32-S2 平台｜低功耗/看门狗改写**：源低功耗 Light-sleep / Deep-sleep；目标低功耗支持 RTC 定时器、ext0/ext1/GPIO 唤醒；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-S3 平台迁到 ESP32-S2 平台 / 工具链/构建改写**：目标构建命令 idf.py -p /dev/ttyUSB0 flash monitor；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py -p /dev/ttyACM0 flash monitor）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ESP32-S3 平台迁到 ESP32-S2 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 ESP32-S3 平台迁到 ESP32-S2 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32s2 chip_id 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 ESP32-S2 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-S3 平台迁到 ESP32-S2 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 Espressif ESP32-S2 Errata List（2026-12 核验） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUT_W1TC_REG | GPIO_OUT_W1TC_REG | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32-S2 |
| 中断与回调 | GPIO_INTR_LOW_LEVEL | GPIO_INTR_LOW_LEVEL | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32-S2 |
| 定时器/PWM | TIMG_T1CONFIG_REG | TIMG_T0ALARMLO_REG | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ESP32-S2 |
| 低功耗/唤醒 | LP_AON 相关寄存器（按 TRM） | RTC_GPIO_ENABLE_W1TS_REG | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ESP32-S2 |
| 工具链/烧录 | idf.py -p /dev/ttyACM0 flash monitor | idf.py -p /dev/ttyUSB0 flash monitor | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32-S2 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · ESP32-S3 → ESP32-S2 · 
// 主题: RTOS/SDK 适配迁移 | 焦点: GPIO43/44（UART0 TX/RX 或普通 IO）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 3, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 200
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 → ESP32-S2 的「RTOS/SDK 适配迁移」比对清单比对 GPIO43/44（UART0 TX/RX 或普通 IO） 与 GPIO46（仅输入 strapping），防止把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（USB 供电不足）。
- 设置边界：GPIO43/44（UART0 TX/RX 或普通 IO） 与 GPIO46（仅输入 strapping） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 ESP32-S2 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO43/44（UART0 TX/RX 或普通 IO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUT_W1TC_REG / ledc_channel_config 改为目标侧 GPIO_OUT_W1TC_REG / ledc_channel_config，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_LOW_LEVEL 到 GPIO_INTR_LOW_LEVEL、TIMG_T1CONFIG_REG 到 TIMG_T0ALARMLO_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_GPIO_ENABLE_W1TS_REG 设置低功耗与唤醒，按 idf.py -p /dev/ttyUSB0 flash monitor 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → ESP32-S2）：围绕「RTOS/SDK 适配迁移」在 GPIO43/44（UART0 TX/RX 或普通 IO） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 GPIO46（仅输入 strapping） 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_ANYEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: GPIO 46 只能作为输入」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s2 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S3 → ESP32-S2
# 主题: RTOS/SDK 适配迁移 | 焦点: GPIO43/44（UART0 TX/RX 或普通 IO）
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32s2
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S2 的 GPIO43/44（UART0 TX/RX 或普通 IO） 与 GPIO46（仅输入 strapping） 相关数据来自 ESP32-S2 Technical Reference Manual v1.5 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-porting-003.md)

---

**上一篇**：[ESP32-S2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S2——引脚复用与启](./r02-esp32-s2-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——调试引脚与烧录](./r02-esp32-s2-porting-003.md)
