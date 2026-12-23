---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：ADC 单次读取（ESP32-C61）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：ADC 单次读取；适用 ESP32-C61 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 官方 SDK API 参考与例程（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：ADC 单次读取（ESP32-C61）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C61）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C61（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：API 对照（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 单次读取**：Arduino-ESP32：`Arduino: analogRead(pin); analogReadMilliVolts(pin)`；ESP-IDF：`ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali`；差异/注意：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1。
2. **PWM (LEDC)** — Arduino-ESP32 写法：Arduino: ledcSetup(channel, freq, resolution); ledcAttachPin(pin, channel); ledcWrite(channel, duty)；ESP-IDF 写法：ESP-IDF: ledc_timer_config; ledc_channel_config; ledc_set_duty+ledc_update_duty；迁移边界：通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约；注意初始化顺序/时钟与错误返回。
3. **深度睡眠/唤醒**：Arduino-ESP32 → Arduino: esp_sleep_enable_timer_wakeup; esp_deep_sleep_start 或 ESP.deepSleep(us)；ESP-IDF → ESP-IDF: esp_sleep_enable_timer_wakeup/esp_sleep_enable_gpio_wakeup 等；esp_deep_sleep_start；关键差异：唤醒源/GPIO 域随型号不同（RTC GPIO vs LP GPIO）；唤醒后重启从 setup/app_main 开始；封装时保留统一错误码与超时。
4. **看门狗**：Arduino-ESP32：`Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset()`；ESP-IDF：`ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置`；差异/注意：IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位。
5. **I2C 初始化/读写** — Arduino-ESP32 写法：Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write; Wire.endTransmission; Wire.requestFrom；ESP-IDF 写法：ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device; i2c_master_transmit/i2c_master_receive；迁移边界：IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理；注意初始化顺序/时钟与错误返回。
6. **定时器/延时**：Arduino-ESP32 → Arduino: millis; delay(ms); micros; esp_timer_get_time；ESP-IDF → ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms))；关键差异：delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay；封装时保留统一错误码与超时。
7. **外部中断**：Arduino-ESP32：`Arduino: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING); detachInterrupt()`；ESP-IDF：`ESP-IDF: gpio_config(); gpio_install_isr_service(); gpio_isr_handler_add(pin, isr, arg)`；差异/注意：IDF ISR 中不能阻塞/调用非 ISR 安全 API；Arduino 回调也在 ISR 上下文；需处理抖动。
8. **RMT/WS2812** — Arduino-ESP32 写法：Arduino: Adafruit_NeoPixel / FastLED（可能用 RMT 或 bit-bang）；ESP-IDF 写法：ESP-IDF: rmt_tx 新 API（rmt_new_tx_channel/rmt_transmit）或 SPI 驱动；迁移边界：RMT 通道资源有限；旧 rmt_write_items 已弃用；3.3V 驱动 5V 灯带电平/电源问题；注意初始化顺序/时钟与错误返回。
9. **efuse/芯片信息**：Arduino-ESP32 → Arduino: ESP.getEfuseMac; ESP.getFlashChipSize; ESP.getChipModel；ESP-IDF → ESP-IDF: esp_efuse_mac_get_default; esp_flash_get_size; esp_chip_info；关键差异：MAC/Flash 容量/芯片 revision 来源不同；安全 eFuse 需谨慎写入；封装时保留统一错误码与超时。
10. **NVS 键值存储**：Arduino-ESP32：`Arduino: Preferences prefs; prefs.begin("ns"); prefs.putString(key,val); prefs.getString()`；ESP-IDF：`ESP-IDF: nvs_flash_init(); nvs_open(); nvs_set_str(); nvs_commit(); nvs_get_str()`；差异/注意：NVS 分区需存在；key ≤15 字符；命名空间/类型；flash 加密下透明加密。
11. **FreeRTOS 任务** — Arduino-ESP32 写法：Arduino: xTaskCreatePinnedToCore(task, "task", stack, arg, prio, &handle, core)；ESP-IDF 写法：ESP-IDF: xTaskCreate/xTaskCreatePinnedToCore + vTaskDelay/队列/信号量；迁移边界：双核 Xtensa/单核 RISC-V 核数不同；任务栈大小/优先级/看门狗注册；Arduino loop 本身是任务；注意初始化顺序/时钟与错误返回。
12. **TWAI/CAN**：Arduino-ESP32 → Arduino: 第三方 TWAI 库（ESP32 有内置 TWAI 驱动封装）；ESP-IDF → ESP-IDF: twai_driver_install; twai_start; twai_transmit; twai_receive；关键差异：需外部 CAN 收发器与 120Ω 终端；经典 CAN 2.0 非 FD；总线错误/bus-off 恢复；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino-ESP32） | API B（ESP-IDF） | 差异/注意 |
| --- | --- | --- | --- |
| ADC 单次读取 | Arduino: analogRead(pin); analogReadMilliVolts(pin) | ESP-IDF: adc_oneshot_new_unit/adc_oneshot_config_channel/adc_oneshot_read + adc_cali | IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1 |
| PWM (LEDC) | Arduino: ledcSetup(channel, freq, resolution); ledcAttachPin(pin, channel); ledcWrite(channel, duty) | ESP-IDF: ledc_timer_config; ledc_channel_config; ledc_set_duty+ledc_update_duty | 通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约 |
| 深度睡眠/唤醒 | Arduino: esp_sleep_enable_timer_wakeup; esp_deep_sleep_start 或 ESP.deepSleep(us) | ESP-IDF: esp_sleep_enable_timer_wakeup/esp_sleep_enable_gpio_wakeup 等；esp_deep_sleep_start | 唤醒源/GPIO 域随型号不同（RTC GPIO vs LP GPIO）；唤醒后重启从 setup/app_main 开始 |
| 看门狗 | Arduino: esp_task_wdt_init(timeout, panic); esp_task_wdt_add(NULL); esp_task_wdt_reset | ESP-IDF: esp_task_wdt_init/add/reset；或 TWDT 配置 | IDF v5 默认初始化可能自动启用；长任务需喂狗或按任务注册；panic 日志定位 |
| I2C 初始化/读写 | Arduino: Wire.begin(sda, scl, 400000); Wire.beginTransmission(addr); Wire.write; Wire.endTransmission; Wire.requestFrom | ESP-IDF v5: i2c_new_master_bus(&bus_cfg); i2c_master_bus_add_device; i2c_master_transmit/i2c_master_receive | IDF 新驱动与旧 i2c_param_config 不同；Arduino 默认引脚按板卡；需上拉；超时/错误返回处理 |
| 定时器/延时 | Arduino: millis; delay(ms); micros; esp_timer_get_time | ESP-IDF: esp_timer_create/start_periodic/one_shot；vTaskDelay(pdMS_TO_TICKS(ms)) | delay 阻塞任务；esp_timer 高分辨率回调；IDF 中避免在 ISR 用 vTaskDelay |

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
// 备注：ADC 单次读取
```

## 使用与核验建议

把本表当作 ESP32-C2/C5/C61/H2/P4 的「ADC 单次读取」检查单：硬件上先查 ESP32-C61 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：IDF 需配置衰减与校准；Arduino 封装内部校准；ADC2 与 Wi-Fi 冲突（classic）；C3/C6 仅 ADC1。
- 边界条件：通道数按型号；Arduino 3.x API 可能变为 ledcAttach(pin, freq, res)；频率/分辨率互相制约。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「ADC 单次读取」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC 单次读取」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-esp32-others-api-001](./r01-esp32-others-api-001.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：定时器/延时（ESP32-C5](./r01-esp32-others-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：efuse/芯片信息（ESP32](./r01-esp32-others-api-009.md)
