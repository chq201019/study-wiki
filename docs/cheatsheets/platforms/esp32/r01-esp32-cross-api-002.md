---
title: "ESP32 家族跨型号 API 对照速查表：GPIO 输入/上下拉（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号 API 对照速查表：GPIO 输入/上下拉；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 官方 SDK API 参考与例程（2026-12 核验）"
---

# ESP32 家族跨型号 API 对照速查表：GPIO 输入/上下拉（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 输入/上下拉**：Arduino-ESP32：`Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)`；ESP-IDF：`ESP-IDF: gpio_config({mode=GPIO_MODE_INPUT, pull_up_en=1, pull_down_en=0}); gpio_get_level(pin)`；差异/注意：仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同。
2. **ADC 单次读取** — Arduino-ESP32 写法：Arduino: analogRead(pin); analogReadMilliVolts(pin)；ESP-IDF 写法：ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali；迁移边界：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1；注意初始化顺序/时钟与错误返回。
3. **OTA 固件升级**：Arduino-ESP32 → Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end；ESP-IDF → ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition；关键差异：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险；封装时保留统一错误码与超时。
4. **外部中断**：Arduino-ESP32：`Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt()`；ESP-IDF：`ESP-IDF: gpio_config(); gpio_install_isr_service(); gpio_isr_handler_add(pin, isr, arg)`；差异/注意：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动。
5. **TWAI/CAN** — Arduino-ESP32 写法：Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装）；ESP-IDF 写法：ESP-IDF: twai_driver_install; twai_start; twai_transmit; twai_receive；迁移边界：需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复；注意初始化顺序/时钟与错误返回。
6. **FreeRTOS 任务**：Arduino-ESP32 → Arduino: xTaskCreatePinnedToCore(task, "task", stack, arg, prio, &handle, core)；ESP-IDF → ESP-IDF: xTaskCreate/xTaskCreatePinnedToCore + vTaskDelay/队列/信号量；关键差异：双核 Xtensa/单核 RISC-V 核数不同；任务栈大小/优先级/看门狗注册；Arduino loop 本身是任务；封装时保留统一错误码与超时。
7. **看门狗**：Arduino-ESP32：`Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset()`；ESP-IDF：`ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置`；差异/注意：IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位。
8. **efuse/芯片信息** — Arduino-ESP32 写法：Arduino: ESP.getEfuseMac; ESP.getFlashChipSize; ESP.getChipModel；ESP-IDF 写法：ESP-IDF: esp_efuse_mac_get_default; esp_flash_get_size; esp_chip_info；迁移边界：MAC/Flash 容量/芯片 revision 来源不同；安全 eFuse 需谨慎写入；注意初始化顺序/时钟与错误返回。
9. **RMT/WS2812**：Arduino-ESP32 → Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang）；ESP-IDF → ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动；关键差异：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题；封装时保留统一错误码与超时。
10. **定时器/延时**：Arduino-ESP32：`Arduino: millis(); delay(ms); micros(); esp_timer_get_time()`；ESP-IDF：`ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms))`；差异/注意：delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay。
11. **分区表/文件系统** — Arduino-ESP32 写法：Arduino: SPIFFS/LittleFS.begin/open/write；ESP-IDF 写法：ESP-IDF: esp_vfs_spiffs_register/esp_littlefs 或 FATFS + 分区表；迁移边界：SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用；注意初始化顺序/时钟与错误返回。
12. **GPIO 初始化/输出**：Arduino-ESP32 → Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP-IDF → ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1)；关键差异：IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 输入/上下拉 | Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin) | ESP-IDF: gpio_config({mode=GPIO_MODE_INPUT, pull_up_en=1, pull_down_en=0}); gpio_get_level(pin) | 仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同 |
| ADC 单次读取 | Arduino: analogRead(pin); analogReadMilliVolts(pin) | ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali | IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1 |
| OTA 固件升级 | Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end | ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition | 需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险 |
| 外部中断 | Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt | ESP-IDF: gpio_config; gpio_install_isr_service; gpio_isr_handler_add(pin, isr, arg) | IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动 |
| TWAI/CAN | Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装） | ESP-IDF: twai_driver_install; twai_start; twai_transmit; twai_receive | 需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复 |
| FreeRTOS 任务 | Arduino: xTaskCreatePinnedToCore(task, "task", stack, arg, prio, &handle, core) | ESP-IDF: xTaskCreate/xTaskCreatePinnedToCore + vTaskDelay/队列/信号量 | 双核 Xtensa/单核 RISC-V 核数不同；任务栈大小/优先级/看门狗注册；Arduino loop 本身是任务 |

## 命令 / 代码片段

```c
// ESP32 家族跨型号 GPIO / 外设初始化片段（ESP-IDF v5.5，）
#include "driver/gpio.h"
void board_pin_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,          // 以 GPIO4 为例，按表替换
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE
    };
    gpio_config(&io);
    gpio_set_level(GPIO_NUM_4, 1);
    // 外设时钟/驱动按目标外设单独初始化；strapping 引脚先核对启动电平
}
// 备注：GPIO 输入/上下拉
```

## 使用与核验建议

本表用于 ESP32 家族跨型号的「GPIO 输入/上下拉」核对：先确认供电/共地与 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同。
- 边界条件：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 输入/上下拉」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 输入/上下拉」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-esp32-cross-api-001](./r01-esp32-cross-api-001.md)

---

**上一篇**：[ESP32 家族跨型号 API 对照速查表：外部中断（ESP32 classic / S2 /](./r01-esp32-cross-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号 API 对照速查表：Bluetooth LE / 蓝牙（ESP32 cl](./r01-esp32-cross-api-003.md)
