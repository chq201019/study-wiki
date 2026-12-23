---
title: "ESP32 classic API 对照速查表：OTA 固件升级（ESP32-DevKitC V4）"
description: "ESP32 classic API 对照速查表：OTA 固件升级；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 官方 SDK API 参考与例程（2026-12 核验）"
---

# ESP32 classic API 对照速查表：OTA 固件升级（ESP32-DevKitC V4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **OTA 固件升级**：Arduino-ESP32：`Arduino: ArduinoOTA / Update.begin(size); Update.write(); Update.end()`；ESP-IDF：`ESP-IDF: esp_ota_begin(); esp_ota_write(); esp_ota_end(); esp_ota_set_boot_partition()`；差异/注意：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险。
2. **分区表/文件系统** — Arduino-ESP32 写法：Arduino: SPIFFS/LittleFS.begin/open/write；ESP-IDF 写法：ESP-IDF: esp_vfs_spiffs_register/esp_littlefs 或 FATFS + 分区表；迁移边界：SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用；注意初始化顺序/时钟与错误返回。
3. **ADC 单次读取**：Arduino-ESP32 → Arduino: analogRead(pin); analogReadMilliVolts(pin)；ESP-IDF → ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali；关键差异：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1；封装时保留统一错误码与超时。
4. **UART 初始化/收发**：Arduino-ESP32：`Arduino: Serial.begin(115200); Serial.print(); Serial.readStringUntil()`；ESP-IDF：`ESP-IDF: uart_param_config(); uart_set_pin(); uart_driver_install(); uart_write_bytes()/uart_read_bytes()`；差异/注意：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化。
5. **GPIO 输入/上下拉** — Arduino-ESP32 写法：Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)；ESP-IDF 写法：ESP-IDF: gpio_config({mode=GPIO_MODE_INPUT, pull_up_en=1, pull_down_en=0}); gpio_get_level(pin)；迁移边界：仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同；注意初始化顺序/时钟与错误返回。
6. **I2C 初始化/读写**：Arduino-ESP32 → Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write; Wire.endTransmission; Wire.requestFrom；ESP-IDF → ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device; i2c_master_transmit/i2c_master_receive；关键差异：IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理；封装时保留统一错误码与超时。
7. **外部中断**：Arduino-ESP32：`Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt()`；ESP-IDF：`ESP-IDF: gpio_config(); gpio_install_isr_service(); gpio_isr_handler_add(pin, isr, arg)`；差异/注意：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动。
8. **GPIO 初始化/输出** — Arduino-ESP32 写法：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP-IDF 写法：ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1)；迁移边界：IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出；注意初始化顺序/时钟与错误返回。
9. **RMT/WS2812**：Arduino-ESP32 → Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang）；ESP-IDF → ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动；关键差异：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题；封装时保留统一错误码与超时。
10. **TWAI/CAN**：Arduino-ESP32：`Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装）`；ESP-IDF：`ESP-IDF: twai_driver_install(); twai_start(); twai_transmit(); twai_receive()`；差异/注意：需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复。
11. **SPI 初始化/收发** — Arduino-ESP32 写法：Arduino: SPI.begin(sck, miso, mosi, ss); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)；ESP-IDF 写法：ESP-IDF: spi_bus_initialize; spi_bus_add_device; spi_device_transmit/spi_device_polling_transmit；迁移边界：IDF 需配置 DMA/队列/片选；Arduino 封装引脚/模式；SPI Flash 占用引脚不可用；注意初始化顺序/时钟与错误返回。
12. **深度睡眠/唤醒**：Arduino-ESP32 → Arduino: esp_sleep_enable_timer_wakeup; esp_deep_sleep_start 或 ESP.deepSleep(us)；ESP-IDF → ESP-IDF: esp_sleep_enable_timer_wakeup/esp_sleep_enable_gpio_wakeup 等；esp_deep_sleep_start；关键差异：唤醒源/GPIO 域随型号不同（RTC GPIO vs LP GPIO）；唤醒后重启从 setup/app_main 开始；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| OTA 固件升级 | Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end | ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition | 需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险 |
| 分区表/文件系统 | Arduino: SPIFFS/LittleFS.begin/open/write | ESP-IDF: esp_vfs_spiffs_register/esp_littlefs 或 FATFS + 分区表 | SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用 |
| ADC 单次读取 | Arduino: analogRead(pin); analogReadMilliVolts(pin) | ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali | IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1 |
| UART 初始化/收发 | Arduino: Serial.begin(115200); Serial.print; Serial.readStringUntil | ESP-IDF: uart_param_config; uart_set_pin; uart_driver_install; uart_write_bytes/uart_read_bytes | Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化 |
| GPIO 输入/上下拉 | Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin) | ESP-IDF: gpio_config({mode=GPIO_MODE_INPUT, pull_up_en=1, pull_down_en=0}); gpio_get_level(pin) | 仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同 |
| I2C 初始化/读写 | Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write; Wire.endTransmission; Wire.requestFrom | ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device; i2c_master_transmit/i2c_master_receive | IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理 |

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
// 备注：OTA 固件升级
```

## 使用与核验建议

排查 ESP32 classic 的「OTA 固件升级」问题时，先对照本表确认 ESP32-DevKitC V4 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险。
- 边界条件：SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「OTA 固件升级」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「OTA 固件升级」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-esp32-classic-api-005](./r01-esp32-classic-api-005.md)

---

**上一篇**：[ESP32 classic API 对照速查表：I2C 初始化/读写（ESP32-WROVER](./r01-esp32-classic-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 错误码速查表：E (xxx) nvs: ... / NVS part](./r01-esp32-classic-error-001.md)
