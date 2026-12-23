---
title: "nRF52/53/54 跨系列 API 对照速查表：SAADC 采样（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）"
description: "nRF52/53/54 跨系列 API 对照速查表：SAADC 采样；适用 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52-DK vs nRF5340-DK vs nRF54L15-DK / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 官方 SDK API 参考与例程（2026-12 核验）"
---

# nRF52/53/54 跨系列 API 对照速查表：SAADC 采样（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：API 对照（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SAADC 采样**：nRF5 SDK：`nRF5 SDK: nrf_drv_saadc_init(); nrf_drv_saadc_config_t; nrf_drv_saadc_sample_convert()/buffer`；nRF Connect SDK/Zephyr：`Zephyr: adc_read()/adc_read_async() + adc_channel_setup_dt()/adc_sequence_init_dt()`；差异/注意：增益/参考/分辨率/采样时间；EasyDMA 缓冲；Zephyr adc 通道 `zephyr,gain`/`zephyr,reference` 设备树属性。
2. **日志/调试** — nRF5 SDK 写法：nRF5 SDK: RTT/SEGGER_RTT_printf；UART；nrf_log；nRF Connect SDK/Zephyr 写法：Zephyr/NCS: LOG_INF/LOG_ERR + RTT/UART backend；printk；`west debug`/J-Link；迁移边界：日志缓冲/后端配置；RTT 需 J-Link；低功耗日志影响电流/时序；生产日志裁剪/异步；注意初始化顺序/时钟与错误返回。
3. **Flash/NVS 存储**：nRF5 SDK → nRF5 SDK: fds/fstorage + fds_record_write/update/delete；nRF Connect SDK/Zephyr → Zephyr/NCS: Zephyr NVS（nvs_write/nvs_read）或 settings 子系统；LittleFS/FAT；关键差异：Flash 擦写寿命/分区；fds 与 Zephyr NVS 不兼容；固件升级数据迁移；FRAM/RRAM 型号差异；封装时保留统一错误码与超时。
4. **PWM 输出**：nRF5 SDK：`nRF5 SDK: nrf_drv_pwm_init/config/play (或 app_pwm)`；nRF Connect SDK/Zephyr：`Zephyr: pwm_set_dt()/pwm_set_cycles() + pwm_channel_setup_dt()；pwm-leds`；差异/注意：PWM 外设实例按型号与引脚；频率/占空比/极性；EasyDMA 序列；低功耗停止。
5. **BLE 广播/连接** — nRF5 SDK 写法：nRF5 SDK: ble_advdata_set; sd_ble_gap_adv_start/sd_ble_gap_connect + SoftDevice 事件；nRF Connect SDK/Zephyr 写法：Zephyr/NCS: bt_enable; bt_le_adv_start; bt_conn_cb；GATT 服务定义（BT_GATT_SERVICE_DEFINE）；迁移边界：nRF53 网络核运行控制器；nRF54 新特性；NCS 使用 Zephyr Bluetooth API；广播/连接参数/内存配置；注意初始化顺序/时钟与错误返回。
6. **I2C 读写**：nRF5 SDK → nRF5 SDK: nrf_drv_twi_tx(&twi, addr, tx, len, false); nrf_drv_twi_rx(&twi, addr, rx, len)；nRF Connect SDK/Zephyr → Zephyr: i2c_write_dt/i2c_read_dt/i2c_write_read_dt；i2c_burst_read_dt；关键差异：TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 `status = "okay"`；NACK/错误处理；nRF54 差异；封装时保留统一错误码与超时。
7. **GPIO 输入/中断**：nRF5 SDK：`nRF5: nrf_gpio_cfg_input(pin, NRF_GPIO_PIN_PULLUP); nrf_gpio_pin_read(); GPIOTE`；nRF Connect SDK/Zephyr：`Zephyr: gpio_pin_configure_dt(&btn, GPIO_INPUT|GPIO_PULL_UP); gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE); GPIO callback`；差异/注意：中断回调在 ISR 上下文；需去抖；Zephyr `gpio_add_callback`；低功耗唤醒配置。
8. **SPI/I2C 共享与引脚映射** — nRF5 SDK 写法：nRF5 SDK: sdk_config.h 配置 NRFX_SPIM/TWIM 实例与 PSEL 宏；nRF Connect SDK/Zephyr 写法：Zephyr: 设备树 pinctrl 选择实例与引脚；overlay 修改；迁移边界：同实例 SPI/I2C 不能同时使用；nRF52840 有多个 TWIM/SPIM 实例；DK 引脚按 board dts；注意初始化顺序/时钟与错误返回。
9. **Bootloader/DFU**：nRF5 SDK → nRF5 SDK: Secure DFU bootloader + nrfutil/nRF Connect App；nRF Connect SDK/Zephyr → NCS: MCUboot + west sign + nrfutil dfu（串口/BLE）；分区表/overlay；关键差异：nRF52 旧 DFU 与新 MCUboot 不混用；签名密钥/升级包；APPROTECT/安全启动；nRF53 双核固件；封装时保留统一错误码与超时。
10. **掉电检测/复位**：nRF5 SDK：`nRF5 SDK: POWER->RESETREAS 读复位原因；GPREGRET 保存标志；看门狗 WDT`；nRF Connect SDK/Zephyr：`Zephyr: hwinfo_get_reset_cause()/hwinfo_clear_reset_cause()；看门狗 wdt API`；差异/注意：GPREGRET 在复位/系统 OFF 保持；看门狗超时复位；APPROTECT/调试影响；启动原因日志。
11. **SPI 收发** — nRF5 SDK 写法：nRF5 SDK: nrf_drv_spi_transfer(&spi, tx, len, rx, len)；nRF Connect SDK/Zephyr 写法：Zephyr: spi_write_dt/spi_transceive_dt + `spi_config`；SPIM EasyDMA；设备树 pinctrl；迁移边界：片选由设备树/驱动管理或手动；SPIM/TWIM 共享外设资源；模式/频率按从设备；EasyDMA 缓冲；注意初始化顺序/时钟与错误返回。
12. **PPI/事件联动**：nRF5 SDK → nRF5 SDK: nrf_drv_ppi_channel_alloc/assign/enable；GPIOTE/TIMER/SAADC 事件；nRF Connect SDK/Zephyr → Zephyr/nrfx: nrfx_dppi / nrfx_ppi + 设备树；或 Zephyr 外设自带触发配置；关键差异：nRF52 用 PPI，nRF53/54 用 DPPIC；事件/任务寄存器地址需绑定；硬件联动省 CPU/功耗；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（nRF5 SDK） | API B（nRF Connect SDK/Zephyr） | 差异/注意 |
| --- | --- | --- | --- |
| SAADC 采样 | nRF5 SDK: nrf_drv_saadc_init; nrf_drv_saadc_config_t; nrf_drv_saadc_sample_convert/buffer | Zephyr: adc_read/adc_read_async + adc_channel_setup_dt/adc_sequence_init_dt | 增益/参考/分辨率/采样时间；EasyDMA 缓冲；Zephyr adc 通道 'zephyr,gain'/'zephyr,reference' 设备树属性 |
| 日志/调试 | nRF5 SDK: RTT/SEGGER_RTT_printf；UART；nrf_log | Zephyr/NCS: LOG_INF/LOG_ERR + RTT/UART backend；printk；'west debug'/J-Link | 日志缓冲/后端配置；RTT 需 J-Link；低功耗日志影响电流/时序；生产日志裁剪/异步 |
| Flash/NVS 存储 | nRF5 SDK: fds/fstorage + fds_record_write/update/delete | Zephyr/NCS: Zephyr NVS（nvs_write/nvs_read）或 settings 子系统；LittleFS/FAT | Flash 擦写寿命/分区；fds 与 Zephyr NVS 不兼容；固件升级数据迁移；FRAM/RRAM 型号差异 |
| PWM 输出 | nRF5 SDK: nrf_drv_pwm_init/config/play (或 app_pwm) | Zephyr: pwm_set_dt/pwm_set_cycles + pwm_channel_setup_dt；pwm-leds | PWM 外设实例按型号与引脚；频率/占空比/极性；EasyDMA 序列；低功耗停止 |
| BLE 广播/连接 | nRF5 SDK: ble_advdata_set; sd_ble_gap_adv_start/sd_ble_gap_connect + SoftDevice 事件 | Zephyr/NCS: bt_enable; bt_le_adv_start; bt_conn_cb；GATT 服务定义（BT_GATT_SERVICE_DEFINE） | nRF53 网络核运行控制器；nRF54 新特性；NCS 使用 Zephyr Bluetooth API；广播/连接参数/内存配置 |
| I2C 读写 | nRF5 SDK: nrf_drv_twi_tx(&twi, addr, tx, len, false); nrf_drv_twi_rx(&twi, addr, rx, len) | Zephyr: i2c_write_dt/i2c_read_dt/i2c_write_read_dt；i2c_burst_read_dt | TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 'status = "okay"'；NACK/错误处理；nRF54 差异 |

## 命令 / 代码片段

```c
/* nRF52/53/54 跨系列 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：SAADC 采样；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF52/53/54 跨系列的「SAADC 采样」检查单：硬件上先查 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：增益/参考/分辨率/采样时间；EasyDMA 缓冲；Zephyr adc 通道 `zephyr,gain`/`zephyr,reference` 设备树属性。
- 边界条件：日志缓冲/后端配置；RTT 需 J-Link；低功耗日志影响电流/时序；生产日志裁剪/异步。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「SAADC 采样」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SAADC 采样」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-nrf-cross-api-001](./r01-nrf-cross-api-001.md)

---

**上一篇**：[nRF52/53/54 跨系列 API 对照速查表：UART 收发（nRF52840 vs nR](./r01-nrf-cross-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列 API 对照速查表：NFC（nRF52840 vs nRF534](./r01-nrf-cross-api-003.md)
