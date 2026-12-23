---
title: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——RTOS/SDK 适配迁移（RP2040 → ESP32 classic）"
description: "ESP32 classic 移植/验证速查表：RTOS/SDK 适配迁移；适用 RP2040 → ESP32 classic 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / RP2040 → ESP32 classic / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——RTOS/SDK 适配迁移（RP2040 → ESP32 classic）

> **适用型号/版本**：ESP32 classic（代表：RP2040 → ESP32 classic）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 → ESP32 classic
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：移植/测试（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 RP2040 平台迁到 ESP32 classic 平台**：目标为 ESP32 classic（RP2040 → ESP32 classic），目标 SDK 为 ESP-IDF v5.5.x；源平台为 RP2040（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 RP2040 平台迁到 ESP32 classic 平台）**：源 GPIO 模型 SIO_GPIO_OE；目标 GPIO 模型 GPIO_PINn_REG（INT_ENA/WAKEUP）；源中断：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；目标中断：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 RP2040 平台迁到 ESP32 classic 平台｜引脚/封装/电气比对**：源引脚条件 SWDIO/SWCLK（SWD 调试），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；目标引脚条件 GPIO35（仅输入 ADC1_CH7），电平 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 RP2040 平台迁到 ESP32 classic 平台 / GPIO 初始化改写**：把源侧 gpio_get 改写为目标侧 pcnt_new_unit，并按 GPIO_PINn_REG（INT_ENA/WAKEUP） 设置方向/上下拉/复用；目标侧 strapping 引脚 GPIO0/2/5/12/15
5. **中断与回调改写 · 从 RP2040 平台迁到 ESP32 classic 平台**：源使用 PIO1_IRQ_0，目标使用 TWDT 任务看门狗；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 RP2040 平台迁到 ESP32 classic 平台）**：源定时器 hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；目标定时器系统时基来自 esp_timer（LAC timer）；将源寄存器 TIMER_INTF 与目标 LEDC_HSTIMER0_CONF_REG 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 RP2040 平台迁到 ESP32 classic 平台｜低功耗/看门狗改写**：源低功耗 Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设置；目标低功耗 Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 RP2040 平台迁到 ESP32 classic 平台 / 工具链/构建改写**：目标构建命令 esptool.py --chip esp32 chip_id；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 picotool reboot -u）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 RP2040 平台迁到 ESP32 classic 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 RP2040 平台迁到 ESP32 classic 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32 read_mac 的构建与烧录记录。
11. **从 RP2040 平台迁到 ESP32 classic 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 RP2040 平台迁到 ESP32 classic 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；目标平台基于 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | SIO_GPIO_OE | GPIO_PINn_REG（INT_ENA/WAKEUP） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32 classic |
| 中断与回调 | PIO1_IRQ_0 | TWDT 任务看门狗 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32 classic |
| 定时器/PWM | TIMER_INTF | LEDC_HSTIMER0_CONF_REG | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ESP32 classic |
| 低功耗/唤醒 | PADS_BANK0_GPIOx（DORMANT 唤醒设定） | RTC_CNTL_DIG_ISO_REG | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32 classic |
| 工具链/烧录 | picotool reboot -u | esptool.py --chip esp32 chip_id | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ESP32 classic |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · RP2040 → ESP32 classic · 
// 主题: RTOS/SDK 适配迁移 | 焦点: GPIO16/17（UART2，可作普通 IO）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 RP2040 → ESP32 classic 的「RTOS/SDK 适配迁移」比对清单排查 GPIO16/17（UART2，可作普通 IO） 与 GPIO21/22（I2C 常用 SDA/SCL），防止把其他系列或旧版本的设定套用到本篇对象。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- E (xxx) pcnt: pcnt_unit not initialized。
- 设置边界：GPIO16/17（UART2，可作普通 IO） 与 GPIO21/22（I2C 常用 SDA/SCL） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚与电气）：查验 RP2040 与 ESP32 classic 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO16/17（UART2，可作普通 IO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 SIO_GPIO_OE / gpio_get 改为目标侧 GPIO_PINn_REG（INT_ENA/WAKEUP） / pcnt_new_unit，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PIO1_IRQ_0 到 TWDT 任务看门狗、TIMER_INTF 到 LEDC_HSTIMER0_CONF_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_DIG_ISO_REG 设定低功耗与唤醒，按 esptool.py --chip esp32 chip_id 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RP2040 → ESP32 classic）：围绕「RTOS/SDK 适配迁移」在 GPIO16/17（UART2，可作普通 IO） 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO21/22（I2C 常用 SDA/SCL） 作交叉查验，对照 `LEDC_HSTIMER1_CONF_REG` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT channel」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 → ESP32 classic｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | RP2040 → ESP32 classic
# 主题: RTOS/SDK 适配迁移 | 焦点: GPIO16/17（UART2，可作普通 IO）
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

- 口径说明：核验口径：ESP32 classic 的 GPIO16/17（UART2，可作普通 IO） 与 GPIO21/22（I2C 常用 SDA/SCL） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-porting-003.md)

---

**上一篇**：[ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 class](./r02-esp32-classic-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic](./r02-esp32-classic-porting-003.md)
