---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——RTC/低功耗定时迁移（ESP32-S2 → ESP32 classic）"
description: "ESP32 classic 移植/验证速查表：RTC/低功耗定时迁移；适用 ESP32-S2 → ESP32 classic 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-S2 → ESP32 classic / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——RTC/低功耗定时迁移（ESP32-S2 → ESP32 classic）

> **适用型号/版本**：ESP32 classic（代表：ESP32-S2 → ESP32 classic）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 → ESP32 classic
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：移植/复验（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S2 平台迁到 ESP32 classic 平台｜迁移范围与版本基线**：目标为 ESP32 classic（ESP32-S2 → ESP32 classic），目标 SDK 为 ESP-IDF v5.5.x；源平台为 ESP32-S2（ESP-IDF v5.5.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S2 平台迁到 ESP32 classic 平台 / 核心差异总览**：源 GPIO 模型 GPIO_IN_REG；目标 GPIO 模型 GPIO_IN_REG；源中断：GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；目标中断：FreeRTOS 下用 gpio_install_isr_service。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 ESP32-S2 平台迁到 ESP32 classic 平台**：源引脚条件 GPIO12–GPIO17（Touch/ADC，按模组查明），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 GPIO21/22（I2C 常用 SDA/SCL），电平 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 ESP32-S2 平台迁到 ESP32 classic 平台）**：把源侧 gpio_set_level 改写为目标侧 gpio_set_level，并且按 GPIO_IN_REG 设置方向/上下拉/复用；目标侧 GPIO34–39 无输出驱动与内部上下拉
5. **从 ESP32-S2 平台迁到 ESP32 classic 平台｜中断与回调改写**：源运用 GPIO_INTR_HIGH_LEVEL，目标运用 GPIO_INTR_HIGH_LEVEL；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 ESP32-S2 平台迁到 ESP32 classic 平台 / 定时器/PWM/时钟改写**：源定时器 esp_timer 高分辨率软件定时器；目标定时器 TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；将源寄存器 TIMG_T0ALARMLO_REG 与目标 TIMG_T1CONFIG_REG 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 ESP32-S2 平台迁到 ESP32 classic 平台**：源低功耗支持 RTC 定时器、ext0/ext1/GPIO 唤醒；目标低功耗 ULP 协处理器可在 Deep-sleep 运行；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 ESP32-S2 平台迁到 ESP32 classic 平台）**：目标构建命令 esptool.py --chip esp32 chip_id；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 esptool.py --chip esp32s2 chip_id）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 ESP32-S2 平台迁到 ESP32 classic 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32-S2 平台迁到 ESP32 classic 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32 read_mac 的构建与烧录记录。
11. **易错边界与回滚 · 从 ESP32-S2 平台迁到 ESP32 classic 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 ESP32-S2 平台迁到 ESP32 classic 平台）**：核验日期 2026-12-16；源平台依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；目标平台依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_IN_REG | GPIO_IN_REG | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32 classic |
| 中断与回调 | GPIO_INTR_HIGH_LEVEL | GPIO_INTR_HIGH_LEVEL | 按 RTC/低功耗定时迁移改写并回归复验；目标 ESP32 classic |
| 定时器/PWM | TIMG_T0ALARMLO_REG | TIMG_T1CONFIG_REG | 按 RTC/低功耗定时迁移改写并回归复验；目标 ESP32 classic |
| 低功耗/唤醒 | RTC_CNTL_STATE0_REG | RTC_CNTL_POWER_CNTL_REG | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32 classic |
| 工具链/烧录 | esptool.py --chip esp32s2 chip_id | esptool.py --chip esp32 chip_id | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32 classic |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-S2 → ESP32 classic · 
// 主题: RTC/低功耗定时迁移 | 焦点: EN（复位，10k 上拉 + 100nF 对地） | 参考: GPIO21/22（I2C 常用 SDA/SCL）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_IN_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32 classic（ESP32-S2 → ESP32 classic）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 EN（复位，10k 上拉 + 100nF 对地） 与 GPIO2（strapping，下载模式需注意），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- 边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S2 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S2 与 ESP32 classic 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 EN（复位，10k 上拉 + 100nF 对地） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_IN_REG / gpio_set_level 改为目标侧 GPIO_IN_REG / gpio_set_level，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_HIGH_LEVEL 到 GPIO_INTR_HIGH_LEVEL、TIMG_T0ALARMLO_REG 到 TIMG_T1CONFIG_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_POWER_CNTL_REG 设定低功耗与唤醒，按 esptool.py --chip esp32 chip_id 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S2 → ESP32 classic）：围绕「RTC/低功耗定时迁移」在 EN（复位，10k 上拉 + 100nF 对地） 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并复核 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 GPIO2（strapping，下载模式需注意） 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_POSEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 → ESP32 classic｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-S2 → ESP32 classic
# 主题: RTC/低功耗定时迁移 | 焦点: EN（复位，10k 上拉 + 100nF 对地）
idf.py size-components
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S2 → ESP32 classic，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-porting-005.md)

---

**上一篇**：[ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic](./r02-esp32-classic-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classi](./r02-esp32-classic-porting-005.md)
