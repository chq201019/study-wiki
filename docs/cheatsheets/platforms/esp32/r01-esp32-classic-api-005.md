---
title: "ESP32 classic API 对照速查表：定时器/延时（ESP32-WROOM-32E）"
description: "ESP32 classic API 对照速查表：定时器/延时；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 官方 SDK API 参考与例程（2026-12 核验）"
---

# ESP32 classic API 对照速查表：定时器/延时（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/延时**：Arduino-ESP32：`Arduino: millis(); delay(ms); micros(); esp_timer_get_time()`；ESP-IDF：`ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms))`；差异/注意：delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay。
2. **OTA 固件升级** — Arduino-ESP32 写法：Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end；ESP-IDF 写法：ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition；迁移边界：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险；注意初始化顺序/时钟与错误返回。
3. **FreeRTOS 任务**：Arduino-ESP32 → Arduino: xTaskCreatePinnedToCore(task, "task", stack, arg, prio, &handle, core)；ESP-IDF → ESP-IDF: xTaskCreate/xTaskCreatePinnedToCore + vTaskDelay/队列/信号量；关键差异：双核 Xtensa/单核 RISC-V 核数不同；任务栈大小/优先级/看门狗注册；Arduino loop 本身是任务；封装时保留统一错误码与超时。
4. **Bluetooth LE / 蓝牙**：Arduino-ESP32：`Arduino: BLEDevice/BLEServer 或 BluetoothSerial（classic）`；ESP-IDF：`ESP-IDF: NimBLE/Bluedroid GATT API（esp_bt_controller_init/bluedroid 或 nimble_port_init）`；差异/注意：classic 才有 BT Classic；S2 无蓝牙；S3/C3/C6 仅 BLE；协议栈内存/Flash 占用大。
5. **ADC 单次读取** — Arduino-ESP32 写法：Arduino: analogRead(pin); analogReadMilliVolts(pin)；ESP-IDF 写法：ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali；迁移边界：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1；注意初始化顺序/时钟与错误返回。
6. **GPIO 初始化/输出**：Arduino-ESP32 → Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP-IDF → ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1)；关键差异：IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出；封装时保留统一错误码与超时。
7. **efuse/芯片信息**：Arduino-ESP32：`Arduino: ESP.getEfuseMac(); ESP.getFlashChipSize(); ESP.getChipModel()`；ESP-IDF：`ESP-IDF: esp_efuse_mac_get_default(); esp_flash_get_size(); esp_chip_info()`；差异/注意：MAC/Flash 容量/芯片 revision 来源不同；安全 eFuse 需谨慎写入。
8. **Wi-Fi STA 连接** — Arduino-ESP32 写法：Arduino: WiFi.mode(WIFI_STA); WiFi.begin(ssid, pass); while(WiFi.status!=WL_CONNECTED) delay; WiFi.localIP；ESP-IDF 写法：ESP-IDF: esp_netif_init; esp_event_loop_create_default; esp_wifi_init; esp_wifi_set_mode(STA); esp_wifi_set_config; esp_wifi_start; 事件回调等 IP；迁移边界：IDF 事件驱动；Wi-Fi/BLE 内存占用与共存配置；C6 支持 Wi-Fi 6；S2 无蓝牙；注意初始化顺序/时钟与错误返回。
9. **NVS 键值存储**：Arduino-ESP32 → Arduino: Preferences prefs; prefs.begin("ns"); prefs.putString(key,val); prefs.getString；ESP-IDF → ESP-IDF: nvs_flash_init; nvs_open; nvs_set_str; nvs_commit; nvs_get_str；关键差异：NVS 分区需存在；key ≤15 字符；命名空间/类型；flash 加密下透明加密；封装时保留统一错误码与超时。
10. **I2C 初始化/读写**：Arduino-ESP32：`Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write(); Wire.endTransmission(); Wire.requestFrom()`；ESP-IDF：`ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device(); i2c_master_transmit()/i2c_master_receive()`；差异/注意：IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理。
11. **RMT/WS2812** — Arduino-ESP32 写法：Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang）；ESP-IDF 写法：ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动；迁移边界：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题；注意初始化顺序/时钟与错误返回。
12. **看门狗**：Arduino-ESP32 → Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset；ESP-IDF → ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置；关键差异：IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| 定时器/延时 | Arduino: millis; delay(ms); micros; esp_timer_get_time | ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms)) | delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay |
| OTA 固件升级 | Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end | ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition | 需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险 |
| FreeRTOS 任务 | Arduino: xTaskCreatePinnedToCore(task, "task", stack, arg, prio, &handle, core) | ESP-IDF: xTaskCreate/xTaskCreatePinnedToCore + vTaskDelay/队列/信号量 | 双核 Xtensa/单核 RISC-V 核数不同；任务栈大小/优先级/看门狗注册；Arduino loop 本身是任务 |
| Bluetooth LE / 蓝牙 | Arduino: BLEDevice/BLEServer 或 BluetoothSerial（classic） | ESP-IDF: NimBLE/Bluedroid GATT API（esp_bt_controller_init/bluedroid 或 nimble_port_init） | classic 才有 BT Classic；S2 无蓝牙；S3/C3/C6 仅 BLE；协议栈内存/Flash 占用大 |
| ADC 单次读取 | Arduino: analogRead(pin); analogReadMilliVolts(pin) | ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali | IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1 |
| GPIO 初始化/输出 | Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1) | IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出 |

## 命令 / 代码片段

```c
// ESP32 classic GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：定时器/延时
```

## 使用与核验建议

本页聚焦 ESP32 classic 的「定时器/延时」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-WROOM-32E 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay。
- 边界条件：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「定时器/延时」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器/延时」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- ESP32 classic 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-esp32-classic-api-001](./r01-esp32-classic-api-001.md)

---

**上一篇**：[ESP32 classic API 对照速查表：GPIO 输入/上下拉（ESP32-PICO-D](./r01-esp32-classic-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic API 对照速查表：I2C 初始化/读写（ESP32-WROVER](./r01-esp32-classic-api-006.md)
