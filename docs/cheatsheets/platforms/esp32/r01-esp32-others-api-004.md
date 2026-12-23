---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发（ESP32-H2）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发；适用 ESP32-H2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 官方 SDK API 参考与例程（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发（ESP32-H2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-H2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 初始化/收发**：Arduino-ESP32：`Arduino: Serial.begin(115200); Serial.print(); Serial.readStringUntil()`；ESP-IDF：`ESP-IDF: uart_param_config(); uart_set_pin(); uart_driver_install(); uart_write_bytes()/uart_read_bytes()`；差异/注意：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化。
2. **RMT/WS2812** — Arduino-ESP32 写法：Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang）；ESP-IDF 写法：ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动；迁移边界：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题；注意初始化顺序/时钟与错误返回。
3. **SPI 初始化/收发**：Arduino-ESP32 → Arduino: SPI.begin(sck, miso, mosi, ss); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)；ESP-IDF → ESP-IDF: spi_bus_initialize; spi_bus_add_device; spi_device_transmit/spi_device_polling_transmit；关键差异：IDF 需配置 DMA/队列/片选；Arduino 封装引脚/模式；SPI Flash 占用引脚不可用；封装时保留统一错误码与超时。
4. **分区表/文件系统**：Arduino-ESP32：`Arduino: SPIFFS/LittleFS.begin()/open()/write()`；ESP-IDF：`ESP-IDF: esp_vfs_spiffs_register()/esp_littlefs 或 FATFS + 分区表`；差异/注意：SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用。
5. **深度睡眠/唤醒** — Arduino-ESP32 写法：Arduino: esp_sleep_enable_timer_wakeup; esp_deep_sleep_start 或 ESP.deepSleep(us)；ESP-IDF 写法：ESP-IDF: esp_sleep_enable_timer_wakeup/esp_sleep_enable_gpio_wakeup 等；esp_deep_sleep_start；迁移边界：唤醒源/GPIO 域随型号不同（RTC GPIO vs LP GPIO）；唤醒后重启从 setup/app_main 开始；注意初始化顺序/时钟与错误返回。
6. **I2C 初始化/读写**：Arduino-ESP32 → Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write; Wire.endTransmission; Wire.requestFrom；ESP-IDF → ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device; i2c_master_transmit/i2c_master_receive；关键差异：IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理；封装时保留统一错误码与超时。
7. **Wi-Fi STA 连接**：Arduino-ESP32：`Arduino: WiFi.mode(WIFI_STA); WiFi.begin(ssid, pass); while(WiFi.status()!=WL_CONNECTED) delay(); WiFi.localIP()`；ESP-IDF：`ESP-IDF: esp_netif_init(); esp_event_loop_create_default(); esp_wifi_init(); esp_wifi_set_mode(STA); esp_wifi_set_config(); esp_wifi_start(); 事件回调等 IP`；差异/注意：IDF 事件驱动；Wi-Fi/BLE 内存占用与共存配置；C6 支持 Wi-Fi 6；S2 无蓝牙。
8. **PWM (LEDC)** — Arduino-ESP32 写法：Arduino: ledcSetup(channel, freq, resolution); ledcAttachPin(pin, channel); ledcWrite(channel, duty)；ESP-IDF 写法：ESP-IDF: ledc_timer_config; ledc_channel_config; ledc_set_duty+ledc_update_duty；迁移边界：通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约；注意初始化顺序/时钟与错误返回。
9. **GPIO 初始化/输出**：Arduino-ESP32 → Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP-IDF → ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1)；关键差异：IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出；封装时保留统一错误码与超时。
10. **定时器/延时**：Arduino-ESP32：`Arduino: millis(); delay(ms); micros(); esp_timer_get_time()`；ESP-IDF：`ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms))`；差异/注意：delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay。
11. **NVS 键值存储** — Arduino-ESP32 写法：Arduino: Preferences prefs; prefs.begin("ns"); prefs.putString(key,val); prefs.getString；ESP-IDF 写法：ESP-IDF: nvs_flash_init; nvs_open; nvs_set_str; nvs_commit; nvs_get_str；迁移边界：NVS 分区需存在；key ≤15 字符；命名空间/类型；flash 加密下透明加密；注意初始化顺序/时钟与错误返回。
12. **看门狗**：Arduino-ESP32 → Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset；ESP-IDF → ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置；关键差异：IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| UART 初始化/收发 | Arduino: Serial.begin(115200); Serial.print; Serial.readStringUntil | ESP-IDF: uart_param_config; uart_set_pin; uart_driver_install; uart_write_bytes/uart_read_bytes | Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化 |
| RMT/WS2812 | Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang） | ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动 | RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题 |
| SPI 初始化/收发 | Arduino: SPI.begin(sck, miso, mosi, ss); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data) | ESP-IDF: spi_bus_initialize; spi_bus_add_device; spi_device_transmit/spi_device_polling_transmit | IDF 需配置 DMA/队列/片选；Arduino 封装引脚/模式；SPI Flash 占用引脚不可用 |
| 分区表/文件系统 | Arduino: SPIFFS/LittleFS.begin/open/write | ESP-IDF: esp_vfs_spiffs_register/esp_littlefs 或 FATFS + 分区表 | SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用 |
| 深度睡眠/唤醒 | Arduino: esp_sleep_enable_timer_wakeup; esp_deep_sleep_start 或 ESP.deepSleep(us) | ESP-IDF: esp_sleep_enable_timer_wakeup/esp_sleep_enable_gpio_wakeup 等；esp_deep_sleep_start | 唤醒源/GPIO 域随型号不同（RTC GPIO vs LP GPIO）；唤醒后重启从 setup/app_main 开始 |
| I2C 初始化/读写 | Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write; Wire.endTransmission; Wire.requestFrom | ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device; i2c_master_transmit/i2c_master_receive | IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理 |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：UART 初始化/收发
```

## 使用与核验建议

排查 ESP32-C2/C5/C61/H2/P4 的「UART 初始化/收发」问题时，先对照本表确认 ESP32-H2 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化。
- 边界条件：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「UART 初始化/收发」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 初始化/收发」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-esp32-others-api-003](./r01-esp32-others-api-003.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：TWAI/CAN（ESP32-C](./r01-esp32-others-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：RMT/WS2812（ESP32](./r01-esp32-others-api-005.md)
