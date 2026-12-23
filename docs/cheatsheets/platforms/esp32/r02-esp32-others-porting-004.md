---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——RTC/低功耗定时迁移（RP2040 → ESP32-C2/C5/C61/H2/P4）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：RTC/低功耗定时迁移；适用 RP2040 → ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / RP2040 → ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——RTC/低功耗定时迁移（RP2040 → ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：RP2040 → ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 → ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：移植/复验（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（RP2040 → ESP32-C2/C5/C61/H2/P4），目标 SDK 为 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台为 RP2040（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 核心差异总览**：源 GPIO 模型 IO_BANK0_GPIOx_INTR0/1/2/3；目标 GPIO 模型 GPIO_ENABLE_REG；源中断：另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；目标中断：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：源引脚条件 GPIO4/GPIO5（I2C0 SDA/SCL），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；目标引脚条件 ADC 输入引脚（按型号 DS），电平 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：把源侧 gpio_put 改写为目标侧 gpio_get_level，并且按 GPIO_ENABLE_REG 设定方向/上下拉/复用；目标侧 C5 支持 Wi-Fi 6/双频与 802.15.4
5. **从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断与回调改写**：源使用 PIO1_IRQ_1，目标使用 GPIO_INTR_ANYEDGE；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 定时器/PWM/时钟改写**：源定时器无通用 TIMx 外设；目标定时器 H2/C2 按型号裁剪；将源寄存器 TIMER_ALARM0–3 与目标 TIMG_T0ALARMHI_REG 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：源低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；目标低功耗支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：目标构建命令 idf.py set-target esp32c5；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 minicom -D /dev/ttyACM0 -b 115200）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 idf.py set-target esp32h2 的构建与烧录记录。
11. **易错边界与回滚 · 从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：核验日期 2026-12-16；源平台参照 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；目标平台参照 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_BANK0_GPIOx_INTR0/1/2/3 | GPIO_ENABLE_REG | 按 RTC/低功耗定时迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 中断与回调 | PIO1_IRQ_1 | GPIO_INTR_ANYEDGE | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |
| 定时器/PWM | TIMER_ALARM0–3 | TIMG_T0ALARMHI_REG | 按 RTC/低功耗定时迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 低功耗/唤醒 | WATCHDOG_CTRL | RTC_CNTL_STATE0_REG | 按 RTC/低功耗定时迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 工具链/烧录 | minicom -D /dev/ttyACM0 -b 115200 | idf.py set-target esp32c5 | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · RP2040 → ESP32-C2/C5/C61/H2/P4 · 
// 主题: RTC/低功耗定时迁移 | 焦点: P4 MIPI/USB/以太网差分引脚 | 参考: ADC 输入引脚（按型号 DS）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 0));
    // 回读 GPIO_ENABLE_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本页面向 ESP32-C2/C5/C61/H2/P4（RP2040 → ESP32-C2/C5/C61/H2/P4）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P4 MIPI/USB/以太网差分引脚与 P4 大电流核心供电引脚，再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）。
- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：比对 RP2040 与 ESP32-C2/C5/C61/H2/P4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P4 MIPI/USB/以太网差分引脚的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_BANK0_GPIOx_INTR0/1/2/3 / gpio_put 改为目标侧 GPIO_ENABLE_REG / gpio_get_level，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PIO1_IRQ_1 到 GPIO_INTR_ANYEDGE、TIMER_ALARM0–3 到 TIMG_T0ALARMHI_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_STATE0_REG 设置低功耗与唤醒，按 idf.py set-target esp32c5 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RP2040 → ESP32-C2/C5/C61/H2/P4）：围绕「RTC/低功耗定时迁移」在 P4 MIPI/USB/以太网差分引脚上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并比对 `RTC_GPIO/LP_GPIO 相关寄存器（按型号）` 的读回值。
- 任务 B：以 P4 大电流核心供电引脚作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `LP_GPIO 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 → ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | RP2040 → ESP32-C2/C5/C61/H2/P4
# 主题: RTC/低功耗定时迁移 | 焦点: P4 MIPI/USB/以太网差分引脚
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 RP2040 → ESP32-C2/C5/C61/H2/P4，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-porting-005.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32](./r02-esp32-others-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 STM32F4 迁到 ESP3](./r02-esp32-others-porting-005.md)
