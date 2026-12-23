---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发（ESP32-P4）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发；适用 ESP32-P4 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 官方 SDK API 参考与例程（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发（ESP32-P4）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-P4（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 初始化/收发**：Arduino-ESP32：`Arduino: Serial.begin(115200); Serial.print(); Serial.readStringUntil()`；ESP-IDF：`ESP-IDF: uart_param_config(); uart_set_pin(); uart_driver_install(); uart_write_bytes()/uart_read_bytes()`；差异/注意：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化。
2. **分区表/文件系统** — Arduino-ESP32 写法：Arduino: SPIFFS/LittleFS.begin/open/write；ESP-IDF 写法：ESP-IDF: esp_vfs_spiffs_register/esp_littlefs 或 FATFS + 分区表；迁移边界：SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用；注意初始化顺序/时钟与错误返回。
3. **外部中断**：Arduino-ESP32 → Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt；ESP-IDF → ESP-IDF: gpio_config; gpio_install_isr_service; gpio_isr_handler_add(pin, isr, arg)；关键差异：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动；封装时保留统一错误码与超时。
4. **OTA 固件升级**：Arduino-ESP32：`Arduino: ArduinoOTA / Update.begin(size); Update.write(); Update.end()`；ESP-IDF：`ESP-IDF: esp_ota_begin(); esp_ota_write(); esp_ota_end(); esp_ota_set_boot_partition()`；差异/注意：需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险。
5. **看门狗** — Arduino-ESP32 写法：Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset；ESP-IDF 写法：ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置；迁移边界：IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位；注意初始化顺序/时钟与错误返回。
6. **Bluetooth LE / 蓝牙**：Arduino-ESP32 → Arduino: BLEDevice/BLEServer 或 BluetoothSerial（classic）；ESP-IDF → ESP-IDF: NimBLE/Bluedroid GATT API（esp_bt_controller_init/bluedroid 或 nimble_port_init）；关键差异：classic 才有 BT Classic；S2 无蓝牙；S3/C3/C6 仅 BLE；协议栈内存/Flash 占用大；封装时保留统一错误码与超时。
7. **PWM (LEDC)**：Arduino-ESP32：`Arduino: ledcSetup(channel, freq, resolution); ledcAttachPin(pin, channel); ledcWrite(channel, duty)`；ESP-IDF：`ESP-IDF: ledc_timer_config(); ledc_channel_config(); ledc_set_duty()+ledc_update_duty()`；差异/注意：通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约。
8. **GPIO 初始化/输出** — Arduino-ESP32 写法：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP-IDF 写法：ESP-IDF: gpio_config(&cfg); gpio_set_level(pin, 1)；迁移边界：IDF 复位后默认输入/高阻；Arduino 封装自动配置；IDF 可直接用 gpio_set_level 前需使能输出；注意初始化顺序/时钟与错误返回。
9. **TWAI/CAN**：Arduino-ESP32 → Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装）；ESP-IDF → ESP-IDF: twai_driver_install; twai_start; twai_transmit; twai_receive；关键差异：需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复；封装时保留统一错误码与超时。
10. **GPIO 输入/上下拉**：Arduino-ESP32：`Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)`；ESP-IDF：`ESP-IDF: gpio_config({mode=GPIO_MODE_INPUT, pull_up_en=1, pull_down_en=0}); gpio_get_level(pin)`；差异/注意：仅输入引脚无内部上下拉（classic 34–39）；不同型号 RTC/上下拉能力不同。
11. **ADC 单次读取** — Arduino-ESP32 写法：Arduino: analogRead(pin); analogReadMilliVolts(pin)；ESP-IDF 写法：ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali；迁移边界：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1；注意初始化顺序/时钟与错误返回。
12. **efuse/芯片信息**：Arduino-ESP32 → Arduino: ESP.getEfuseMac; ESP.getFlashChipSize; ESP.getChipModel；ESP-IDF → ESP-IDF: esp_efuse_mac_get_default; esp_flash_get_size; esp_chip_info；关键差异：MAC/Flash 容量/芯片 revision 来源不同；安全 eFuse 需谨慎写入；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| UART 初始化/收发 | Arduino: Serial.begin(115200); Serial.print; Serial.readStringUntil | ESP-IDF: uart_param_config; uart_set_pin; uart_driver_install; uart_write_bytes/uart_read_bytes | Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化 |
| 分区表/文件系统 | Arduino: SPIFFS/LittleFS.begin/open/write | ESP-IDF: esp_vfs_spiffs_register/esp_littlefs 或 FATFS + 分区表 | SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用 |
| 外部中断 | Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt | ESP-IDF: gpio_config; gpio_install_isr_service; gpio_isr_handler_add(pin, isr, arg) | IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动 |
| OTA 固件升级 | Arduino: ArduinoOTA / Update.begin(size); Update.write; Update.end | ESP-IDF: esp_ota_begin; esp_ota_write; esp_ota_end; esp_ota_set_boot_partition | 需要 OTA 分区表与回滚机制；镜像校验/签名；HTTP 下载完整性；断电风险 |
| 看门狗 | Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset | ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置 | IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位 |
| Bluetooth LE / 蓝牙 | Arduino: BLEDevice/BLEServer 或 BluetoothSerial（classic） | ESP-IDF: NimBLE/Bluedroid GATT API（esp_bt_controller_init/bluedroid 或 nimble_port_init） | classic 才有 BT Classic；S2 无蓝牙；S3/C3/C6 仅 BLE；协议栈内存/Flash 占用大 |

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

本页聚焦 ESP32-C2/C5/C61/H2/P4 的「UART 初始化/收发」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-P4 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Arduino Serial 默认 UART0；IDF 可用任意 UART+GPIO 矩阵；USB Serial/JTAG 需单独初始化。
- 边界条件：SPIFFS 已弃用/限制多，建议 LittleFS/FATFS；分区大小与擦除/日志寿命；SPI 模式与 Flash 占用。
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
- [相关速查表：API 对照 / r01-esp32-others-api-005](./r01-esp32-others-api-005.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：efuse/芯片信息（ESP32](./r01-esp32-others-api-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：FreeRTOS 任务（ESP3](./r01-esp32-others-api-011.md)
