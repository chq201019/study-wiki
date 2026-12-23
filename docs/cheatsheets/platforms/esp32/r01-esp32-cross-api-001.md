---
title: "ESP32 家族跨型号 API 对照速查表：外部中断（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号 API 对照速查表：外部中断；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号 API 对照速查表：外部中断（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外部中断**：Arduino-ESP32：`Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt()`；ESP-IDF：`ESP-IDF: gpio_config(); gpio_install_isr_service(); gpio_isr_handler_add(pin, isr, arg)`；差异/注意：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动。
2. **SPI 初始化/收发** — Arduino-ESP32 写法：Arduino: SPI.begin(sck, miso, mosi, ss); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)；ESP-IDF 写法：ESP-IDF: spi_bus_initialize; spi_bus_add_device; spi_device_transmit/spi_device_polling_transmit；迁移边界：IDF 需配置 DMA/队列/片选；Arduino 封装引脚/模式；SPI Flash 占用引脚不可用；注意初始化顺序/时钟与错误返回。
3. **定时器/延时**：Arduino-ESP32 → Arduino: millis; delay(ms); micros; esp_timer_get_time；ESP-IDF → ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms))；关键差异：delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay；封装时保留统一错误码与超时。
4. **UART 初始化/收发**：Arduino-ESP32：`Arduino: Serial.begin(115200); Serial.print(); Serial.readStringUntil()`；ESP-IDF：`ESP-IDF: uart_param_config(); uart_set_pin(); uart_driver_install(); uart_write_bytes()/uart_read_bytes()`；差异/注意：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化。
5. **GPIO 初始化/输出** — Arduino-ESP32 写法：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP-IDF 写法：ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1)；迁移边界：IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出；注意初始化顺序/时钟与错误返回。
6. **TWAI/CAN**：Arduino-ESP32 → Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装）；ESP-IDF → ESP-IDF: twai_driver_install; twai_start; twai_transmit; twai_receive；关键差异：需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复；封装时保留统一错误码与超时。
7. **efuse/芯片信息**：Arduino-ESP32：`Arduino: ESP.getEfuseMac(); ESP.getFlashChipSize(); ESP.getChipModel()`；ESP-IDF：`ESP-IDF: esp_efuse_mac_get_default(); esp_flash_get_size(); esp_chip_info()`；差异/注意：MAC/Flash 容量/芯片 revision 来源不同；安全 eFuse 需谨慎写入。
8. **ADC 单次读取** — Arduino-ESP32 写法：Arduino: analogRead(pin); analogReadMilliVolts(pin)；ESP-IDF 写法：ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali；迁移边界：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1；注意初始化顺序/时钟与错误返回。
9. **Wi-Fi STA 连接**：Arduino-ESP32 → Arduino: WiFi.mode(WIFI_STA); WiFi.begin(ssid, pass); while(WiFi.status!=WL_CONNECTED) delay; WiFi.localIP；ESP-IDF → ESP-IDF: esp_netif_init; esp_event_loop_create_default; esp_wifi_init; esp_wifi_set_mode(STA); esp_wifi_set_config; esp_wifi_start; 事件回调等 IP；关键差异：IDF 事件驱动；Wi-Fi/BLE 内存占用与共存配置；C6 支持 Wi-Fi 6；S2 无蓝牙；封装时保留统一错误码与超时。
10. **GPIO 输入/上下拉**：Arduino-ESP32：`Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)`；ESP-IDF：`ESP-IDF: gpio_config({mode=GPIO_MODE_INPUT, pull_up_en=1, pull_down_en=0}); gpio_get_level(pin)`；差异/注意：仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同。
11. **OTA 固件升级** — Arduino-ESP32 写法：Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end；ESP-IDF 写法：ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition；迁移边界：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险；注意初始化顺序/时钟与错误返回。
12. **FreeRTOS 任务**：Arduino-ESP32 → Arduino: xTaskCreatePinnedToCore(task, "task", stack, arg, prio, &handle, core)；ESP-IDF → ESP-IDF: xTaskCreate/xTaskCreatePinnedToCore + vTaskDelay/队列/信号量；关键差异：双核 Xtensa/单核 RISC-V 核数不同；任务栈大小/优先级/看门狗注册；Arduino loop 本身是任务；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| 外部中断 | Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt | ESP-IDF: gpio_config; gpio_install_isr_service; gpio_isr_handler_add(pin, isr, arg) | IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动 |
| SPI 初始化/收发 | Arduino: SPI.begin(sck, miso, mosi, ss); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data) | ESP-IDF: spi_bus_initialize; spi_bus_add_device; spi_device_transmit/spi_device_polling_transmit | IDF 需配置 DMA/队列/片选；Arduino 封装引脚/模式；SPI Flash 占用引脚不可用 |
| 定时器/延时 | Arduino: millis; delay(ms); micros; esp_timer_get_time | ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms)) | delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay |
| UART 初始化/收发 | Arduino: Serial.begin(115200); Serial.print; Serial.readStringUntil | ESP-IDF: uart_param_config; uart_set_pin; uart_driver_install; uart_write_bytes/uart_read_bytes | Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化 |
| GPIO 初始化/输出 | Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1) | IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出 |
| TWAI/CAN | Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装） | ESP-IDF: twai_driver_install; twai_start; twai_transmit; twai_receive | 需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复 |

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
// 备注：外部中断
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 家族跨型号的「外部中断」往往牵涉时钟、复用与电平三处约束，ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动。
- 边界条件：IDF 需配置 DMA/队列/片选；Arduino 封装引脚/模式；SPI Flash 占用引脚不可用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「外部中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「外部中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-esp32-cross-api-003](./r01-esp32-cross-api-003.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-DevKit](./r01-esp32-classic-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号 API 对照速查表：GPIO 输入/上下拉（ESP32 classic](./r01-esp32-cross-api-002.md)
