---
title: "ESP32 家族跨型号 API 对照速查表：ADC 单次读取（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号 API 对照速查表：ADC 单次读取；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号 API 对照速查表：ADC 单次读取（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 单次读取**：Arduino-ESP32：`Arduino: analogRead(pin); analogReadMilliVolts(pin)`；ESP-IDF：`ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali`；差异/注意：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1。
2. **Wi-Fi STA 连接** — Arduino-ESP32 写法：Arduino: WiFi.mode(WIFI_STA); WiFi.begin(ssid, pass); while(WiFi.status!=WL_CONNECTED) delay; WiFi.localIP；ESP-IDF 写法：ESP-IDF: esp_netif_init; esp_event_loop_create_default; esp_wifi_init; esp_wifi_set_mode(STA); esp_wifi_set_config; esp_wifi_start; 事件回调等 IP；迁移边界：IDF 事件驱动；Wi-Fi/BLE 内存占用与共存配置；C6 支持 Wi-Fi 6；S2 无蓝牙；注意初始化顺序/时钟与错误返回。
3. **Bluetooth LE / 蓝牙**：Arduino-ESP32 → Arduino: BLEDevice/BLEServer 或 BluetoothSerial（classic）；ESP-IDF → ESP-IDF: NimBLE/Bluedroid GATT API（esp_bt_controller_init/bluedroid 或 nimble_port_init）；关键差异：classic 才有 BT Classic；S2 无蓝牙；S3/C3/C6 仅 BLE；协议栈内存/Flash 占用大；封装时保留统一错误码与超时。
4. **PWM (LEDC)**：Arduino-ESP32：`Arduino: ledcSetup(channel, freq, resolution); ledcAttachPin(pin, channel); ledcWrite(channel, duty)`；ESP-IDF：`ESP-IDF: ledc_timer_config(); ledc_channel_config(); ledc_set_duty()+ledc_update_duty()`；差异/注意：通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约。
5. **NVS 键值存储** — Arduino-ESP32 写法：Arduino: Preferences prefs; prefs.begin("ns"); prefs.putString(key,val); prefs.getString；ESP-IDF 写法：ESP-IDF: nvs_flash_init; nvs_open; nvs_set_str; nvs_commit; nvs_get_str；迁移边界：NVS 分区需存在；key ≤15 字符；命名空间/类型；flash 加密下透明加密；注意初始化顺序/时钟与错误返回。
6. **RMT/WS2812**：Arduino-ESP32 → Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang）；ESP-IDF → ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动；关键差异：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题；封装时保留统一错误码与超时。
7. **efuse/芯片信息**：Arduino-ESP32：`Arduino: ESP.getEfuseMac(); ESP.getFlashChipSize(); ESP.getChipModel()`；ESP-IDF：`ESP-IDF: esp_efuse_mac_get_default(); esp_flash_get_size(); esp_chip_info()`；差异/注意：MAC/Flash 容量/芯片 revision 来源不同；安全 eFuse 需谨慎写入。
8. **深度睡眠/唤醒** — Arduino-ESP32 写法：Arduino: esp_sleep_enable_timer_wakeup; esp_deep_sleep_start 或 ESP.deepSleep(us)；ESP-IDF 写法：ESP-IDF: esp_sleep_enable_timer_wakeup/esp_sleep_enable_gpio_wakeup 等；esp_deep_sleep_start；迁移边界：唤醒源/GPIO 域随型号不同（RTC GPIO vs LP GPIO）；唤醒后重启从 setup/app_main 开始；注意初始化顺序/时钟与错误返回。
9. **外部中断**：Arduino-ESP32 → Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt；ESP-IDF → ESP-IDF: gpio_config; gpio_install_isr_service; gpio_isr_handler_add(pin, isr, arg)；关键差异：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动；封装时保留统一错误码与超时。
10. **OTA 固件升级**：Arduino-ESP32：`Arduino: ArduinoOTA / Update.begin(size); Update.write(); Update.end()`；ESP-IDF：`ESP-IDF: esp_ota_begin(); esp_ota_write(); esp_ota_end(); esp_ota_set_boot_partition()`；差异/注意：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险。
11. **看门狗** — Arduino-ESP32 写法：Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset；ESP-IDF 写法：ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置；迁移边界：IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位；注意初始化顺序/时钟与错误返回。
12. **UART 初始化/收发**：Arduino-ESP32 → Arduino: Serial.begin(115200); Serial.print; Serial.readStringUntil；ESP-IDF → ESP-IDF: uart_param_config; uart_set_pin; uart_driver_install; uart_write_bytes/uart_read_bytes；关键差异：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| ADC 单次读取 | Arduino: analogRead(pin); analogReadMilliVolts(pin) | ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali | IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1 |
| Wi-Fi STA 连接 | Arduino: WiFi.mode(WIFI_STA); WiFi.begin(ssid, pass); while(WiFi.status!=WL_CONNECTED) delay; WiFi.localIP | ESP-IDF: esp_netif_init; esp_event_loop_create_default; esp_wifi_init; esp_wifi_set_mode(STA); esp_wifi_set_config; esp_wifi_start; 事件回调等 IP | IDF 事件驱动；Wi-Fi/BLE 内存占用与共存配置；C6 支持 Wi-Fi 6；S2 无蓝牙 |
| Bluetooth LE / 蓝牙 | Arduino: BLEDevice/BLEServer 或 BluetoothSerial（classic） | ESP-IDF: NimBLE/Bluedroid GATT API（esp_bt_controller_init/bluedroid 或 nimble_port_init） | classic 才有 BT Classic；S2 无蓝牙；S3/C3/C6 仅 BLE；协议栈内存/Flash 占用大 |
| PWM (LEDC) | Arduino: ledcSetup(channel, freq, resolution); ledcAttachPin(pin, channel); ledcWrite(channel, duty) | ESP-IDF: ledc_timer_config; ledc_channel_config; ledc_set_duty+ledc_update_duty | 通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约 |
| NVS 键值存储 | Arduino: Preferences prefs; prefs.begin("ns"); prefs.putString(key,val); prefs.getString | ESP-IDF: nvs_flash_init; nvs_open; nvs_set_str; nvs_commit; nvs_get_str | NVS 分区需存在；key ≤15 字符；命名空间/类型；flash 加密下透明加密 |
| RMT/WS2812 | Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang） | ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动 | RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题 |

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
// 备注：ADC 单次读取
```

## 使用与核验建议

在 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上落实「ADC 单次读取」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1。
- 边界条件：IDF 事件驱动；Wi-Fi/BLE 内存占用与共存配置；C6 支持 Wi-Fi 6；S2 无蓝牙。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ADC 单次读取」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC 单次读取」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-esp32-cross-api-002](./r01-esp32-cross-api-002.md)

---

**上一篇**：[ESP32 家族跨型号 API 对照速查表：Bluetooth LE / 蓝牙（ESP32 cl](./r01-esp32-cross-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或](./r01-esp32-cross-error-001.md)
