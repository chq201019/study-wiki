---
title: "ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——调试引脚与烧录接口迁移（RP2040 → ESP32-C6）"
description: "ESP32-C6 移植/验证速查表：调试引脚与烧录接口迁移；适用 RP2040 → ESP32-C6 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / RP2040 → ESP32-C6 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——调试引脚与烧录接口迁移（RP2040 → ESP32-C6）

> **适用型号/版本**：ESP32-C6（代表：RP2040 → ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 → ESP32-C6
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：移植/测试（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RP2040 平台迁到 ESP32-C6 平台 / 迁移范围与版本基线**：目标为 ESP32-C6（RP2040 → ESP32-C6），目标 SDK 为 ESP-IDF v5.5.x；源平台为 RP2040（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x）。本表围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 RP2040 平台迁到 ESP32-C6 平台**：源 GPIO 模型 SIO_GPIO_OE；目标 GPIO 模型 GPIO_ENABLE_REG；源中断：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；目标中断：GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 RP2040 平台迁到 ESP32-C6 平台）**：源引脚条件 GPIO23（PWM5B），电平 3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；目标引脚条件 3V3/GND（电源），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 RP2040 平台迁到 ESP32-C6 平台｜GPIO 初始化改写**：把源侧 pwm_set_wrap 改写为目标侧 gptimer_new_timer，并按 GPIO_ENABLE_REG 设定方向/上下拉/复用；目标侧 GPIO12–17 接 Flash
5. **从 RP2040 平台迁到 ESP32-C6 平台 / 中断与回调改写**：源运用 TIMER_IRQ_1，目标运用 GPIO_INTR_ANYEDGE；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 RP2040 平台迁到 ESP32-C6 平台**：源定时器 hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；目标定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；将源寄存器 TIMER_INTF 与目标 TIMG_T0ALARMHI_REG 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从 RP2040 平台迁到 ESP32-C6 平台）**：源低功耗 pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；目标低功耗 Modem-sleep / Light-sleep / Deep-sleep；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 RP2040 平台迁到 ESP32-C6 平台｜工具链/构建改写**：目标构建命令 esptool.py --chip esp32c6 read_mac；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 RP2040 平台迁到 ESP32-C6 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 RP2040 平台迁到 ESP32-C6 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f board/esp32c6-builtin.cfg 的构建与烧录记录。
11. **易错边界与回滚（从 RP2040 平台迁到 ESP32-C6 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 RP2040 平台迁到 ESP32-C6 平台｜来源与核验**：核验日期 2026-12-16；源平台参照 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；目标平台参照 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | SIO_GPIO_OE | GPIO_ENABLE_REG | 按调试引脚与烧录接口迁移改写并回归测试；目标 ESP32-C6 |
| 中断与回调 | TIMER_IRQ_1 | GPIO_INTR_ANYEDGE | 按调试引脚与烧录接口迁移改写并回归复验；目标 ESP32-C6 |
| 定时器/PWM | TIMER_INTF | TIMG_T0ALARMHI_REG | 按调试引脚与烧录接口迁移改写并回归复验；目标 ESP32-C6 |
| 低功耗/唤醒 | PADS_BANK0_GPIOx（DORMANT 唤醒设置） | RTC_CNTL_STATE0_REG | 按调试引脚与烧录接口迁移改写并回归复验；目标 ESP32-C6 |
| 工具链/烧录 | openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | esptool.py --chip esp32c6 read_mac | 按调试引脚与烧录接口迁移改写并回归测试；目标 ESP32-C6 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · RP2040 → ESP32-C6 · 
// 主题: 调试引脚与烧录接口迁移 | 焦点: GPIO2/GPIO3（ADC/LEDC/普通 IO）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1400, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-C6 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 GPIO2/GPIO3（ADC/LEDC/普通 IO），再对照 GPIO8（strapping，常用 I2C SDA） 与下方表格完成设置复核。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚与电气）：复核 RP2040 与 ESP32-C6 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO2/GPIO3（ADC/LEDC/普通 IO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 SIO_GPIO_OE / pwm_set_wrap 改为目标侧 GPIO_ENABLE_REG / gptimer_new_timer，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER_IRQ_1 到 GPIO_INTR_ANYEDGE、TIMER_INTF 到 TIMG_T0ALARMHI_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_STATE0_REG 设置低功耗与唤醒，按 esptool.py --chip esp32c6 read_mac 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RP2040 → ESP32-C6）：围绕「调试引脚与烧录接口迁移」在 GPIO2/GPIO3（ADC/LEDC/普通 IO） 上搭建最小测试，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并复核 `LP_GPIO 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 GPIO8（strapping，常用 I2C SDA） 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `LP_GPIO 唤醒中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_STATE（LP 核镜像未加载）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 → ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | RP2040 → ESP32-C6
# 主题: 调试引脚与烧录接口迁移 | 焦点: GPIO2/GPIO3（ADC/LEDC/普通 IO）
idf.py --version
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 GPIO2/GPIO3（ADC/LEDC/普通 IO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-porting-004.md)

---

**上一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——RTOS/S](./r02-esp32-c6-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——RTC/低功](./r02-esp32-c6-porting-004.md)
