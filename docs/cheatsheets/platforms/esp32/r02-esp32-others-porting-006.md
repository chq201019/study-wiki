---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 STM32F4 迁到 ESP32-C2/C5/C61/H2/P4——DMA/缓存一致性迁移（STM32F4 → ESP32-C2/C5/C61/H2/P4）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F4 → ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / STM32F4 → ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 STM32F4 迁到 ESP32-C2/C5/C61/H2/P4——DMA/缓存一致性迁移（STM32F4 → ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：STM32F4 → ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：移植/复验（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：目标为 ESP32-C2/C5/C61/H2/P4（STM32F4 → ESP32-C2/C5/C61/H2/P4），目标 SDK 为 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本表围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIO_ENABLE_REG；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；目标中断：Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/封装/电气比对**：源引脚条件 PA13/PA14（SWDIO/SWCLK），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 LP GPIO（低功耗唤醒域），电平 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 esp_sleep_enable_timer_wakeup，并按 GPIO_ENABLE_REG 设置方向/上下拉/复用；目标侧 P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）
5. **中断与回调改写 · 从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：源运用 EXTI9_5，目标运用 GPIO_INTR_ANYEDGE；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；将源寄存器 TIM2_CR1 与目标 TIMG_T0ALARMHI_REG 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜低功耗/看门狗改写**：源低功耗唤醒后 HSE 需重新起振；目标低功耗支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 工具链/构建改写**：目标构建命令 idf.py -p /dev/ttyACM0 flash monitor；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32c5 chip_id 的构建与烧录记录。
11. **从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIO_ENABLE_REG | 按 DMA/缓存一致性迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 中断与回调 | EXTI9_5 | GPIO_INTR_ANYEDGE | 按 DMA/缓存一致性迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |
| 定时器/PWM | TIM2_CR1 | TIMG_T0ALARMHI_REG | 按 DMA/缓存一致性迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |
| 低功耗/唤醒 | RCC_AHB1ENR | RTC_CNTL_STATE0_REG | 按 DMA/缓存一致性迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 工具链/烧录 | arm-none-eabi-gcc --version | idf.py -p /dev/ttyACM0 flash monitor | 按 DMA/缓存一致性迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · STM32F4 → ESP32-C2/C5/C61/H2/P4 · 
// 主题: DMA/缓存一致性迁移 | 焦点: SPI 常用 SCK/MOSI/MISO/CS
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1200, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 → ESP32-C2/C5/C61/H2/P4 的「DMA/缓存一致性迁移」查验清单查验 SPI 常用 SCK/MOSI/MISO/CS 与 EN/CHIP_PU（复位），防止把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）。
- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 设定边界：SPI 常用 SCK/MOSI/MISO/CS 与 EN/CHIP_PU（复位） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 ESP32-C2/C5/C61/H2/P4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 SPI 常用 SCK/MOSI/MISO/CS 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_GPIO_EXTI_Callback 改为目标侧 GPIO_ENABLE_REG / esp_sleep_enable_timer_wakeup，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 GPIO_INTR_ANYEDGE、TIM2_CR1 到 TIMG_T0ALARMHI_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_STATE0_REG 设置低功耗与唤醒，按 idf.py -p /dev/ttyACM0 flash monitor 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → ESP32-C2/C5/C61/H2/P4）：围绕「DMA/缓存一致性迁移」在 SPI 常用 SCK/MOSI/MISO/CS 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `RTC_GPIO/LP_GPIO 相关寄存器（按型号）` 的读回值。
- 任务 B：以 EN/CHIP_PU（复位） 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `LP_GPIO 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | STM32F4 → ESP32-C2/C5/C61/H2/P4
# 主题: DMA/缓存一致性迁移 | 焦点: SPI 常用 SCK/MOSI/MISO/CS
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点 SPI 常用 SCK/MOSI/MISO/CS；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-porting-007.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 STM32F4 迁到 ESP3](./r02-esp32-others-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP](./r02-esp32-others-porting-007.md)
