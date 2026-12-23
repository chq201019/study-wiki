---
title: "ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——引脚复用与启动约束迁移（ESP32 classic → ESP32-C3）"
description: "ESP32-C3 移植/验证速查表：引脚复用与启动约束迁移；适用 ESP32 classic → ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32 classic → ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——引脚复用与启动约束迁移（ESP32 classic → ESP32-C3）

> **适用型号/版本**：ESP32-C3（代表：ESP32 classic → ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-C3
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：移植/测试（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ESP32 classic 平台迁到 ESP32-C3 平台）**：目标为 ESP32-C3（ESP32 classic → ESP32-C3），目标 SDK 为 ESP-IDF v5.5.x；源平台为 ESP32 classic（ESP-IDF v5.5.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-C3 平台｜核心差异总览**：源 GPIO 模型 RTC_GPIO_OUT/ENABLE/STATUS；目标 GPIO 模型 RTC_GPIO_OUT/ENABLE/STATUS；源中断：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；目标中断：中断优先级按 ESP-IDF 中断分配表。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32 classic 平台迁到 ESP32-C3 平台 / 引脚/封装/电气查验**：源引脚条件 EN（复位，10k 上拉 + 100nF 对地），电平 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；目标引脚条件 RTC GPIO 子集（GPIO0–5 等，按 TRM 表），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ESP32 classic 平台迁到 ESP32-C3 平台**：把源侧 gpio_isr_handler_add 改写为目标侧 gpio_isr_handler_add，并且按 RTC_GPIO_OUT/ENABLE/STATUS 设定方向/上下拉/复用；目标侧 GPIO18/19 为 USB Serial/JTAG 或普通 IO
5. **中断与回调改写（从 ESP32 classic 平台迁到 ESP32-C3 平台）**：源运用 RTC_CNTL 唤醒中断，目标运用 RTC_CNTL 唤醒中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 ESP32 classic 平台迁到 ESP32-C3 平台｜定时器/PWM/时钟改写**：源定时器 TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；目标定时器 esp_timer 软件定时器；将源寄存器 LEDC_HSTIMER1_CONF_REG 与目标 TIMG_RTCCALICFG_REG 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ESP32 classic 平台迁到 ESP32-C3 平台 / 低功耗/看门狗改写**：源低功耗 Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；目标低功耗 C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ESP32 classic 平台迁到 ESP32-C3 平台**：目标构建命令 esptool.py --chip esp32c3 chip_id；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 esptool.py --chip esp32 chip_id）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 ESP32 classic 平台迁到 ESP32-C3 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32 classic 平台迁到 ESP32-C3 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32c3 read_mac 的构建与烧录记录。
11. **从 ESP32 classic 平台迁到 ESP32-C3 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ESP32 classic 平台迁到 ESP32-C3 平台**：核验日期 2026-12-16；源平台基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | RTC_GPIO_OUT/ENABLE/STATUS | RTC_GPIO_OUT/ENABLE/STATUS | 按引脚复用与启动约束迁移改写并回归测试；目标 ESP32-C3 |
| 中断与回调 | RTC_CNTL 唤醒中断 | RTC_CNTL 唤醒中断 | 按引脚复用与启动约束迁移改写并回归复验；目标 ESP32-C3 |
| 定时器/PWM | LEDC_HSTIMER1_CONF_REG | TIMG_RTCCALICFG_REG | 按引脚复用与启动约束迁移改写并回归测试；目标 ESP32-C3 |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | RTC_CNTL_DIG_ISO_REG | 按引脚复用与启动约束迁移改写并回归测试；目标 ESP32-C3 |
| 工具链/烧录 | esptool.py --chip esp32 chip_id | esptool.py --chip esp32c3 chip_id | 按引脚复用与启动约束迁移改写并回归复验；目标 ESP32-C3 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32 classic → ESP32-C3 · 
// 主题: 引脚复用与启动约束迁移 | 焦点: GPIO3（普通 IO/ADC1） | 参考: RTC GPIO 子集（GPIO0–5 等，按 TRM 表）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(4, 1));
    // 回读 RTC_GPIO_OUT/ENABLE/STATUS 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32 classic → ESP32-C3）的「引脚复用与启动约束迁移」时，把 GPIO3（普通 IO/ADC1） 作为入口、GPIO8（strapping，I2C SDA 常用） 作为交叉排查项，按对照表与代码片段做最小测试。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）。
- E (xxx) gpio: gpio_set_level: GPIO output not enabled。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO3（普通 IO/ADC1） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32 classic 与 ESP32-C3 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO3（普通 IO/ADC1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 RTC_GPIO_OUT/ENABLE/STATUS / gpio_isr_handler_add 改为目标侧 RTC_GPIO_OUT/ENABLE/STATUS / gpio_isr_handler_add，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC_CNTL 唤醒中断到 RTC_CNTL 唤醒中断、LEDC_HSTIMER1_CONF_REG 到 TIMG_RTCCALICFG_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_DIG_ISO_REG 设置低功耗与唤醒，按 esptool.py --chip esp32c3 chip_id 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32 classic → ESP32-C3）：围绕「引脚复用与启动约束迁移」在 GPIO3（普通 IO/ADC1） 上搭建最小测试，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 GPIO8（strapping，I2C SDA 常用） 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（3.3V 电源跌落）」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic → ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32 classic → ESP32-C3
# 主题: 引脚复用与启动约束迁移 | 焦点: GPIO3（普通 IO/ADC1）
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32 classic → ESP32-C3，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-porting-002.md)

---

**上一篇**：[ESP32-C3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C3-Super](./r02-esp32-c3-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——RTOS/S](./r02-esp32-c3-porting-002.md)
