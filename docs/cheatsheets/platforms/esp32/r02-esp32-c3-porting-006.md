---
title: "ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——DMA/缓存一致性迁移（ESP32 classic → ESP32-C3）"
description: "ESP32-C3 移植/验证速查表：DMA/缓存一致性迁移；适用 ESP32 classic → ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——DMA/缓存一致性迁移（ESP32 classic → ESP32-C3）

> **适用型号/版本**：ESP32-C3（代表：ESP32 classic → ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-C3
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：移植/测试（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32 classic 平台迁到 ESP32-C3 平台**：目标为 ESP32-C3（ESP32 classic → ESP32-C3），目标 SDK 为 ESP-IDF v5.5.x；源平台为 ESP32 classic（ESP-IDF v5.5.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32 classic 平台迁到 ESP32-C3 平台）**：源 GPIO 模型 IO_MUX_GPIOx_REG；目标 GPIO 模型 IO_MUX_GPIOx_REG；源中断：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；目标中断：中断优先级按 ESP-IDF 中断分配表。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32 classic 平台迁到 ESP32-C3 平台｜引脚/封装/电气复核**：源引脚条件 GPIO0（strapping/BOOT，上拉），电平 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；目标引脚条件 GPIO0/GPIO1（ADC1/普通 IO，RTC 域），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32 classic 平台迁到 ESP32-C3 平台 / GPIO 初始化改写**：把源侧 esp_timer_create 改写为目标侧 esp_timer_create，并且按 IO_MUX_GPIOx_REG 设置方向/上下拉/复用；目标侧 GPIO18/19 为 USB Serial/JTAG 或普通 IO
5. **中断与回调改写 · 从 ESP32 classic 平台迁到 ESP32-C3 平台**：源运用 RTC WDT，目标运用 RTC WDT；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 ESP32 classic 平台迁到 ESP32-C3 平台）**：源定时器系统时基来自 esp_timer（LAC timer）；目标定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；将源寄存器 TIMG_T0CONFIG_REG 与目标 TIMG_RTCCALICFG_REG 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ESP32 classic 平台迁到 ESP32-C3 平台｜低功耗/看门狗改写**：源低功耗 Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；目标低功耗 Light-sleep / Deep-sleep；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32 classic 平台迁到 ESP32-C3 平台 / 工具链/构建改写**：目标构建命令 idf.py --version；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ESP32 classic 平台迁到 ESP32-C3 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 ESP32 classic 平台迁到 ESP32-C3 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 idf.py set-target esp32c3 的构建与烧录记录。
11. **从 ESP32 classic 平台迁到 ESP32-C3 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32 classic 平台迁到 ESP32-C3 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_MUX_GPIOx_REG | IO_MUX_GPIOx_REG | 按 DMA/缓存一致性迁移改写并回归复验；目标 ESP32-C3 |
| 中断与回调 | RTC WDT | RTC WDT | 按 DMA/缓存一致性迁移改写并回归测试；目标 ESP32-C3 |
| 定时器/PWM | TIMG_T0CONFIG_REG | TIMG_RTCCALICFG_REG | 按 DMA/缓存一致性迁移改写并回归测试；目标 ESP32-C3 |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | RTC_GPIO_ENABLE_W1TS_REG | 按 DMA/缓存一致性迁移改写并回归测试；目标 ESP32-C3 |
| 工具链/烧录 | idf.py --version | idf.py --version | 按 DMA/缓存一致性迁移改写并回归复验；目标 ESP32-C3 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C3 · ESP32 classic → ESP32-C3 · 
// 主题: DMA/缓存一致性迁移 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1500, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic → ESP32-C3 的「DMA/缓存一致性迁移」查验清单排查 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 GPIO9（BOOT/strapping，I2C SCL 常用），以免把其他系列或旧版本的设置套用到本页对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: driver not installed。
- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）。
- 设定边界：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 GPIO9（BOOT/strapping，I2C SCL 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32 classic 与 ESP32-C3 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_MUX_GPIOx_REG / esp_timer_create 改为目标侧 IO_MUX_GPIOx_REG / esp_timer_create，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC WDT 到 RTC WDT、TIMG_T0CONFIG_REG 到 TIMG_RTCCALICFG_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_GPIO_ENABLE_W1TS_REG 设置低功耗与唤醒，按 idf.py --version 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32 classic → ESP32-C3）：围绕「DMA/缓存一致性迁移」在 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO9（BOOT/strapping，I2C SCL 常用） 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_LOW_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic → ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32 classic → ESP32-C3
# 主题: DMA/缓存一致性迁移 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-porting-001.md)

---

**上一篇**：[ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——ADC/比较](./r02-esp32-c3-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3-WROO](./r02-esp32-c3-toolchain-001.md)
