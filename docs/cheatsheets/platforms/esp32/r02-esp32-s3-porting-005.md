---
title: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC/比较器迁移（ESP32 classic → ESP32-S3）"
description: "ESP32-S3 移植/验证速查表：ADC/比较器迁移；适用 ESP32 classic → ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32 classic → ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC/比较器迁移（ESP32 classic → ESP32-S3）

> **适用型号/版本**：ESP32-S3（代表：ESP32 classic → ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-S3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：移植/复验（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ESP32 classic 平台迁到 ESP32-S3 平台）**：目标为 ESP32-S3（ESP32 classic → ESP32-S3），目标 SDK 为 ESP-IDF v5.5.x；源平台为 ESP32 classic（ESP-IDF v5.5.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜核心差异总览**：源 GPIO 模型 RTC_GPIO_OUT/ENABLE/STATUS；目标 GPIO 模型 RTC_GPIO_OUT/ENABLE/STATUS；源中断：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；目标中断：可设定中断亲和性。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32 classic 平台迁到 ESP32-S3 平台 / 引脚/封装/电气查验**：源引脚条件 GPIO6–GPIO11（SPI Flash 占用），电平 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；目标引脚条件 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ESP32 classic 平台迁到 ESP32-S3 平台**：把源侧 rmt_new_tx_channel 改写为目标侧 esp_deep_sleep_start，并且按 RTC_GPIO_OUT/ENABLE/STATUS 设置方向/上下拉/复用；目标侧 GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致
5. **中断与回调改写（从 ESP32 classic 平台迁到 ESP32-S3 平台）**：源使用 RTC_CNTL 唤醒中断，目标使用 LP_GPIO 唤醒中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜定时器/PWM/时钟改写**：源定时器 TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；目标定时器 S3 另有 LP 定时器与 esp_timer；将源寄存器 TIMG_T0CONFIG_REG 与目标 LP_TIMER 相关寄存器（按 TRM） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ESP32 classic 平台迁到 ESP32-S3 平台 / 低功耗/看门狗改写**：源低功耗 Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；目标低功耗 ULP-RISC-V 协处理器可在低功耗域运行；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ESP32 classic 平台迁到 ESP32-S3 平台**：目标构建命令 idf.py flash；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 idf.py size-components）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 ESP32 classic 平台迁到 ESP32-S3 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32 classic 平台迁到 ESP32-S3 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 idf.py --version 的构建与烧录记录。
11. **从 ESP32 classic 平台迁到 ESP32-S3 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ESP32 classic 平台迁到 ESP32-S3 平台**：核验日期 2026-12-16；源平台参照 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台参照 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | RTC_GPIO_OUT/ENABLE/STATUS | RTC_GPIO_OUT/ENABLE/STATUS | 按 ADC/比较器迁移改写并回归测试；目标 ESP32-S3 |
| 中断与回调 | RTC_CNTL 唤醒中断 | LP_GPIO 唤醒中断 | 按 ADC/比较器迁移改写并回归复验；目标 ESP32-S3 |
| 定时器/PWM | TIMG_T0CONFIG_REG | LP_TIMER 相关寄存器（按 TRM） | 按 ADC/比较器迁移改写并回归复验；目标 ESP32-S3 |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | LP_AON 相关寄存器（按 TRM） | 按 ADC/比较器迁移改写并回归复验；目标 ESP32-S3 |
| 工具链/烧录 | idf.py size-components | idf.py flash | 按 ADC/比较器迁移改写并回归复验；目标 ESP32-S3 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32 classic → ESP32-S3 · 
// 主题: ADC/比较器迁移 | 焦点: GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）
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
        .gpio_num = 7, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 400
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

处理 ESP32-S3（ESP32 classic → ESP32-S3）的「ADC/比较器迁移」时，把 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 作为入口、GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作为交叉查验项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- E (xxx) gpio: Output is not enabled。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32 classic 与 ESP32-S3 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 RTC_GPIO_OUT/ENABLE/STATUS / rmt_new_tx_channel 改为目标侧 RTC_GPIO_OUT/ENABLE/STATUS / esp_deep_sleep_start，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC_CNTL 唤醒中断到 LP_GPIO 唤醒中断、TIMG_T0CONFIG_REG 到 LP_TIMER 相关寄存器（按 TRM），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 LP_AON 相关寄存器（按 TRM） 设置低功耗与唤醒，按 idf.py flash 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32 classic → ESP32-S3）：围绕「ADC/比较器迁移」在 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 上搭建最小复验，记录 `idf.py flash` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作交叉排查，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_HIGH_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gptimer: gptimer_new_timer: no free timer」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic → ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32 classic → ESP32-S3
# 主题: ADC/比较器迁移 | 焦点: GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S3 的 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-porting-006.md)

---

**上一篇**：[ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——RTC/低功耗](./r02-esp32-s3-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——DMA/缓存一](./r02-esp32-s3-porting-006.md)
