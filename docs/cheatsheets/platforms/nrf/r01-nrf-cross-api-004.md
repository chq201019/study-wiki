---
title: "nRF52/53/54 跨系列 API 对照速查表：Timer/定时任务（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）"
description: "nRF52/53/54 跨系列 API 对照速查表：Timer/定时任务；适用 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52/53/54 跨系列 API 对照速查表：Timer/定时任务（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：API 对照（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Timer/定时任务**：nRF5 SDK：`nRF5 SDK: app_timer_create/start；nrf_drv_timer`；nRF Connect SDK/Zephyr：`Zephyr: k_timer_init/k_timer_start；k_work_delayable；k_sleep(K_MSEC)`；差异/注意：app_timer 基于 RTC 低功耗；Zephyr k_timer 低功耗实现依赖 RTC；高精度周期用 TIMER/PPI。
2. **I2C 读写** — nRF5 SDK 写法：nRF5 SDK: nrf_drv_twi_tx(&twi, addr, tx, len, false); nrf_drv_twi_rx(&twi, addr, rx, len)；nRF Connect SDK/Zephyr 写法：Zephyr: i2c_write_dt/i2c_read_dt/i2c_write_read_dt；i2c_burst_read_dt；迁移边界：TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 `status = "okay"`；NACK/错误处理；nRF54 差异；注意初始化顺序/时钟与错误返回。
3. **Bootloader/DFU**：nRF5 SDK → nRF5 SDK: Secure DFU bootloader + nrfutil/nRF Connect App；nRF Connect SDK/Zephyr → NCS: MCUboot + west sign + nrfutil dfu（串口/BLE）；分区表/overlay；关键差异：nRF52 旧 DFU 与新 MCUboot 不混用；签名密钥/升级包；APPROTECT/安全启动；nRF53 双核固件；封装时保留统一错误码与超时。
4. **SAADC 采样**：nRF5 SDK：`nRF5 SDK: nrf_drv_saadc_init(); nrf_drv_saadc_config_t; nrf_drv_saadc_sample_convert()/buffer`；nRF Connect SDK/Zephyr：`Zephyr: adc_read()/adc_read_async() + adc_channel_setup_dt()/adc_sequence_init_dt()`；差异/注意：增益/参考/分辨率/采样时间；EasyDMA 缓冲；Zephyr adc 通道 `zephyr,gain`/`zephyr,reference` 设备树属性。
5. **BLE 自定义 GATT** — nRF5 SDK 写法：nRF5 SDK: ble_gatts_char_add/services 初始化 + BLE_GATTS_EVT_WRITE；nRF Connect SDK/Zephyr 写法：Zephyr: BT_GATT_SERVICE_DEFINE / bt_gatt_notify；GATT 回调；迁移边界：NCS 推荐 Zephyr API；MTU/通知/订阅；协议栈缓冲配置；min/max 连接间隔；注意初始化顺序/时钟与错误返回。
6. **GPIO 输入/中断**：nRF5 SDK → nRF5: nrf_gpio_cfg_input(pin, NRF_GPIO_PIN_PULLUP); nrf_gpio_pin_read; GPIOTE；nRF Connect SDK/Zephyr → Zephyr: gpio_pin_configure_dt(&btn, GPIO_INPUT|GPIO_PULL_UP); gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE); GPIO callback；关键差异：中断回调在 ISR 上下文；需去抖；Zephyr `gpio_add_callback`；低功耗唤醒配置；封装时保留统一错误码与超时。
7. **低功耗/电源管理**：nRF5 SDK：`nRF5 SDK: sd_power_system_off(); __WFE()/nrf_pwr_mgmt_run()；sd_power_mode_set()`；nRF Connect SDK/Zephyr：`Zephyr: 自动 idle；pm_state_force/系统 suspend；`CONFIG_PM`；sys_poweroff()`；差异/注意：nRF5 需管理 SoftDevice 电源事件；Zephyr PM 配置/设备约束；System OFF 唤醒源；测电流断开调试器。
8. **掉电检测/复位** — nRF5 SDK 写法：nRF5 SDK: POWER->RESETREAS 读复位原因；GPREGRET 保存标志；看门狗 WDT；nRF Connect SDK/Zephyr 写法：Zephyr: hwinfo_get_reset_cause/hwinfo_clear_reset_cause；看门狗 wdt API；迁移边界：GPREGRET 在复位/系统 OFF 保持；看门狗超时复位；APPROTECT/调试影响；启动原因日志；注意初始化顺序/时钟与错误返回。
9. **PWM 输出**：nRF5 SDK → nRF5 SDK: nrf_drv_pwm_init/config/play (或 app_pwm)；nRF Connect SDK/Zephyr → Zephyr: pwm_set_dt/pwm_set_cycles + pwm_channel_setup_dt；pwm-leds；关键差异：PWM 外设实例按型号与引脚；频率/占空比/极性；EasyDMA 序列；低功耗停止；封装时保留统一错误码与超时。
10. **PPI/事件联动**：nRF5 SDK：`nRF5 SDK: nrf_drv_ppi_channel_alloc/assign/enable；GPIOTE/TIMER/SAADC 事件`；nRF Connect SDK/Zephyr：`Zephyr/nrfx: nrfx_dppi / nrfx_ppi + 设备树；或 Zephyr 外设自带触发配置`；差异/注意：nRF52 用 PPI，nRF53/54 用 DPPIC；事件/任务寄存器地址需绑定；硬件联动省 CPU/功耗。
11. **时钟/定时基准** — nRF5 SDK 写法：nRF5 SDK: nrf_drv_clock_init; nrf_drv_clock_hfclk_request/lfclk_start；nRF Connect SDK/Zephyr 写法：Zephyr: clock_control_on(DEVICE_DT_GET(DT_NODELABEL(clock))...)；系统自动管理部分时钟；迁移边界：BLE/Radio 需 HFCLK；RTC/低功耗需 LFCLK；LFCLK 源精度/起振；nRF54 时钟树不同；注意初始化顺序/时钟与错误返回。
12. **GPIO 配置/输出**：nRF5 SDK → nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；nRF Connect SDK/Zephyr → nRF Connect SDK (Zephyr): gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE); gpio_pin_set_dt(&led, 1)；关键差异：Zephyr 使用 device tree gpios + gpio_dt_spec；nRF5 SDK 仅 nRF52；nRF53/54 必须 NCS；引脚 3.3V；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（nRF5 SDK） | API B（nRF Connect SDK/Zephyr） | 差异/注意 |
| --- | --- | --- | --- |
| Timer/定时任务 | nRF5 SDK: app_timer_create/start；nrf_drv_timer | Zephyr: k_timer_init/k_timer_start；k_work_delayable；k_sleep(K_MSEC) | app_timer 基于 RTC 低功耗；Zephyr k_timer 低功耗实现依赖 RTC；高精度周期用 TIMER/PPI |
| I2C 读写 | nRF5 SDK: nrf_drv_twi_tx(&twi, addr, tx, len, false); nrf_drv_twi_rx(&twi, addr, rx, len) | Zephyr: i2c_write_dt/i2c_read_dt/i2c_write_read_dt；i2c_burst_read_dt | TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 'status = "okay"'；NACK/错误处理；nRF54 差异 |
| Bootloader/DFU | nRF5 SDK: Secure DFU bootloader + nrfutil/nRF Connect App | NCS: MCUboot + west sign + nrfutil dfu（串口/BLE）；分区表/overlay | nRF52 旧 DFU 与新 MCUboot 不混用；签名密钥/升级包；APPROTECT/安全启动；nRF53 双核固件 |
| SAADC 采样 | nRF5 SDK: nrf_drv_saadc_init; nrf_drv_saadc_config_t; nrf_drv_saadc_sample_convert/buffer | Zephyr: adc_read/adc_read_async + adc_channel_setup_dt/adc_sequence_init_dt | 增益/参考/分辨率/采样时间；EasyDMA 缓冲；Zephyr adc 通道 'zephyr,gain'/'zephyr,reference' 设备树属性 |
| BLE 自定义 GATT | nRF5 SDK: ble_gatts_char_add/services 初始化 + BLE_GATTS_EVT_WRITE | Zephyr: BT_GATT_SERVICE_DEFINE / bt_gatt_notify；GATT 回调 | NCS 推荐 Zephyr API；MTU/通知/订阅；协议栈缓冲配置；min/max 连接间隔 |
| GPIO 输入/中断 | nRF5: nrf_gpio_cfg_input(pin, NRF_GPIO_PIN_PULLUP); nrf_gpio_pin_read; GPIOTE | Zephyr: gpio_pin_configure_dt(&btn, GPIO_INPUT\|GPIO_PULL_UP); gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE); GPIO callback | 中断回调在 ISR 上下文；需去抖；Zephyr 'gpio_add_callback'；低功耗唤醒配置 |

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
    // 备注：Timer/定时任务；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF52/53/54 跨系列的「Timer/定时任务」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：app_timer 基于 RTC 低功耗；Zephyr k_timer 低功耗实现依赖 RTC；高精度周期用 TIMER/PPI。
- 边界条件：TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 `status = "okay"`；NACK/错误处理；nRF54 差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「Timer/定时任务」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Timer/定时任务」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-nrf-cross-api-002](./r01-nrf-cross-api-002.md)

---

**上一篇**：[nRF52/53/54 跨系列 API 对照速查表：NFC（nRF52840 vs nRF534](./r01-nrf-cross-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列错误码速查表：west flash: Timeout / Fai](./r01-nrf-cross-error-001.md)
