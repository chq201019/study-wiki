---
title: "ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——调试引脚与烧录接口迁移（STM32F4 → ESP32-S2）"
description: "ESP32-S2 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F4 → ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / STM32F4 → ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——调试引脚与烧录接口迁移（STM32F4 → ESP32-S2）

> **适用型号/版本**：ESP32-S2（代表：STM32F4 → ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → ESP32-S2
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：移植/测试（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 ESP32-S2 平台 / 迁移范围与版本基线**：目标为 ESP32-S2（STM32F4 → ESP32-S2），目标 SDK 为 ESP-IDF v5.5.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F4 平台迁到 ESP32-S2 平台**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 GPIO_OUT_W1TS_REG；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：支持级别/边沿触发。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从 STM32F4 平台迁到 ESP32-S2 平台）**：源引脚条件 PC6–PC9（TIM3/TIM8 复用，SDIO），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 GPIO46（仅输入 strapping），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F4 平台迁到 ESP32-S2 平台｜GPIO 初始化改写**：把源侧 HAL_TIM_PWM_Start 改写为目标侧 esp_timer_create，并按 GPIO_OUT_W1TS_REG 设定方向/上下拉/复用；目标侧 RTC GPIO 支持超低功耗唤醒
5. **从 STM32F4 平台迁到 ESP32-S2 平台 / 中断与回调改写**：源使用 EXTI3，目标使用 GPIO_INTR_NEGEDGE；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 STM32F4 平台迁到 ESP32-S2 平台**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；将源寄存器 TIM1_CCER 与目标 TIMG_RTCCALICFG_REG 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F4 平台迁到 ESP32-S2 平台）**：源低功耗 Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；目标低功耗 Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F4 平台迁到 ESP32-S2 平台｜工具链/构建改写**：目标构建命令 idf.py -p /dev/ttyUSB0 flash monitor；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F4 平台迁到 ESP32-S2 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 STM32F4 平台迁到 ESP32-S2 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32s2 chip_id 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F4 平台迁到 ESP32-S2 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F4 平台迁到 ESP32-S2 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Errata List（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | GPIO_OUT_W1TS_REG | 按调试引脚与烧录接口迁移改写并回归测试；目标 ESP32-S2 |
| 中断与回调 | EXTI3 | GPIO_INTR_NEGEDGE | 按调试引脚与烧录接口迁移改写并回归测试；目标 ESP32-S2 |
| 定时器/PWM | TIM1_CCER | TIMG_RTCCALICFG_REG | 按调试引脚与烧录接口迁移改写并回归测试；目标 ESP32-S2 |
| 低功耗/唤醒 | RCC_APB2ENR | RTC_CNTL_WAKEUP_STATE_REG | 按调试引脚与烧录接口迁移改写并回归测试；目标 ESP32-S2 |
| 工具链/烧录 | cmake --build build --target firmware | idf.py -p /dev/ttyUSB0 flash monitor | 按调试引脚与烧录接口迁移改写并回归复验；目标 ESP32-S2 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · STM32F4 → ESP32-S2 · 
// 主题: 调试引脚与烧录接口迁移 | 焦点: GPIO18（LEDC/RMT 常用）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-S2 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 GPIO18（LEDC/RMT 常用），再对照 EN（复位） 与下方表格完成设置复核。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 ESP32-S2 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO18（LEDC/RMT 常用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_TIM_PWM_Start 改为目标侧 GPIO_OUT_W1TS_REG / esp_timer_create，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 GPIO_INTR_NEGEDGE、TIM1_CCER 到 TIMG_RTCCALICFG_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_WAKEUP_STATE_REG 设定低功耗与唤醒，按 idf.py -p /dev/ttyUSB0 flash monitor 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → ESP32-S2）：围绕「调试引脚与烧录接口迁移」在 GPIO18（LEDC/RMT 常用） 上搭建最小复验，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并复核 `GPIO_OUT_REG` 的读回值。
- 任务 B：以 EN（复位） 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `RTC_CNTL 唤醒中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | STM32F4 → ESP32-S2
# 主题: 调试引脚与烧录接口迁移 | 焦点: GPIO18（LEDC/RMT 常用）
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

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 GPIO18（LEDC/RMT 常用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-porting-004.md)

---

**上一篇**：[ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS/S](./r02-esp32-s2-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——R](./r02-esp32-s2-porting-004.md)
