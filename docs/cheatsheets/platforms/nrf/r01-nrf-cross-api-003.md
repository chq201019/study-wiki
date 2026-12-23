---
title: "nRF52/53/54 跨系列 API 对照速查表：NFC（nRF52840 vs nRF5340 vs nRF54L15）"
description: "nRF52/53/54 跨系列 API 对照速查表：NFC；适用 nRF52840 vs nRF5340 vs nRF54L15 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52840 vs nRF5340 vs nRF54L15 / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 官方 SDK API 参考与例程（2026-12 核验）"
---

# nRF52/53/54 跨系列 API 对照速查表：NFC（nRF52840 vs nRF5340 vs nRF54L15）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52840 vs nRF5340 vs nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 vs nRF5340 vs nRF54L15（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：API 对照（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NFC**：nRF5 SDK：`nRF5 SDK: nrf_drv_nfct_init(); nrf_nfct_t2t_emulation 例程`；nRF Connect SDK/Zephyr：`Zephyr: NFC T2T/NFC 库（按 NCS 支持）；设备树 nfct 节点`；差异/注意：nRF52/53 NFCT；nRF54 按型号；天线调谐/引脚不可 GPIO；NFC-A 标签/reader 模式。
2. **Timer/定时任务** — nRF5 SDK 写法：nRF5 SDK: app_timer_create/start；nrf_drv_timer；nRF Connect SDK/Zephyr 写法：Zephyr: k_timer_init/k_timer_start；k_work_delayable；k_sleep(K_MSEC)；迁移边界：app_timer 基于 RTC 低功耗；Zephyr k_timer 低功耗实现依赖 RTC；高精度周期用 TIMER/PPI；注意初始化顺序/时钟与错误返回。
3. **PPI/事件联动**：nRF5 SDK → nRF5 SDK: nrf_drv_ppi_channel_alloc/assign/enable；GPIOTE/TIMER/SAADC 事件；nRF Connect SDK/Zephyr → Zephyr/nrfx: nrfx_dppi / nrfx_ppi + 设备树；或 Zephyr 外设自带触发配置；关键差异：nRF52 用 PPI，nRF53/54 用 DPPIC；事件/任务寄存器地址需绑定；硬件联动省 CPU/功耗；封装时保留统一错误码与超时。
4. **PWM 输出**：nRF5 SDK：`nRF5 SDK: nrf_drv_pwm_init/config/play (或 app_pwm)`；nRF Connect SDK/Zephyr：`Zephyr: pwm_set_dt()/pwm_set_cycles() + pwm_channel_setup_dt()；pwm-leds`；差异/注意：PWM 外设实例按型号与引脚；频率/占空比/极性；EasyDMA 序列；低功耗停止。
5. **I2C 读写** — nRF5 SDK 写法：nRF5 SDK: nrf_drv_twi_tx(&twi, addr, tx, len, false); nrf_drv_twi_rx(&twi, addr, rx, len)；nRF Connect SDK/Zephyr 写法：Zephyr: i2c_write_dt/i2c_read_dt/i2c_write_read_dt；i2c_burst_read_dt；迁移边界：TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 `status = "okay"`；NACK/错误处理；nRF54 差异；注意初始化顺序/时钟与错误返回。
6. **UART 收发**：nRF5 SDK → nRF5 SDK: app_uart_init/app_uart_put/app_uart_get 或 nrf_drv_uarte；nRF Connect SDK/Zephyr → Zephyr: device tree chosen `zephyr,console`/uart；uart_poll_out；uart_rx_enable/中断/DMA；printk/LOG_*；关键差异：Zephyr 控制台可能用 UART0/RTT；nRF5340 应用核/网络核各有 UART；DK VCOM 引脚 P0.06/P0.08；封装时保留统一错误码与超时。
7. **日志/调试**：nRF5 SDK：`nRF5 SDK: RTT/SEGGER_RTT_printf；UART；nrf_log`；nRF Connect SDK/Zephyr：`Zephyr/NCS: LOG_INF/LOG_ERR + RTT/UART backend；printk；`west debug`/J-Link`；差异/注意：日志缓冲/后端配置；RTT 需 J-Link；低功耗日志影响电流/时序；生产日志裁剪/异步。
8. **线程/调度** — nRF5 SDK 写法：nRF5 SDK: 主循环 + app_scheduler / app_timer / SoftDevice 事件；nRF Connect SDK/Zephyr 写法：Zephyr/NCS: k_thread/k_work/k_timer/消息队列；多线程优先级；迁移边界：Zephyr 内核对象与栈大小；ISR 与线程同步（k_sem/k_mutex）；SoftDevice 事件模型不同；注意初始化顺序/时钟与错误返回。
9. **Flash/NVS 存储**：nRF5 SDK → nRF5 SDK: fds/fstorage + fds_record_write/update/delete；nRF Connect SDK/Zephyr → Zephyr/NCS: Zephyr NVS（nvs_write/nvs_read）或 settings 子系统；LittleFS/FAT；关键差异：Flash 擦写寿命/分区；fds 与 Zephyr NVS 不兼容；固件升级数据迁移；FRAM/RRAM 型号差异；封装时保留统一错误码与超时。
10. **SPI/I2C 共享与引脚映射**：nRF5 SDK：`nRF5 SDK: sdk_config.h 配置 NRFX_SPIM/TWIM 实例与 PSEL 宏`；nRF Connect SDK/Zephyr：`Zephyr: 设备树 pinctrl 选择实例与引脚；overlay 修改`；差异/注意：同实例 SPI/I2C 不能同时使用；nRF52840 有多个 TWIM/SPIM 实例；DK 引脚按 board dts。
11. **时钟/定时基准** — nRF5 SDK 写法：nRF5 SDK: nrf_drv_clock_init; nrf_drv_clock_hfclk_request/lfclk_start；nRF Connect SDK/Zephyr 写法：Zephyr: clock_control_on(DEVICE_DT_GET(DT_NODELABEL(clock))...)；系统自动管理部分时钟；迁移边界：BLE/Radio 需 HFCLK；RTC/低功耗需 LFCLK；LFCLK 源精度/起振；nRF54 时钟树不同；注意初始化顺序/时钟与错误返回。
12. **GPIO 输入/中断**：nRF5 SDK → nRF5: nrf_gpio_cfg_input(pin, NRF_GPIO_PIN_PULLUP); nrf_gpio_pin_read; GPIOTE；nRF Connect SDK/Zephyr → Zephyr: gpio_pin_configure_dt(&btn, GPIO_INPUT|GPIO_PULL_UP); gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE); GPIO callback；关键差异：中断回调在 ISR 上下文；需去抖；Zephyr `gpio_add_callback`；低功耗唤醒配置；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（nRF5 SDK） | API B（nRF Connect SDK/Zephyr） | 差异/注意 |
| --- | --- | --- | --- |
| NFC | nRF5 SDK: nrf_drv_nfct_init; nrf_nfct_t2t_emulation 例程 | Zephyr: NFC T2T/NFC 库（按 NCS 支持）；设备树 nfct 节点 | nRF52/53 NFCT；nRF54 按型号；天线调谐/引脚不可 GPIO；NFC-A 标签/reader 模式 |
| Timer/定时任务 | nRF5 SDK: app_timer_create/start；nrf_drv_timer | Zephyr: k_timer_init/k_timer_start；k_work_delayable；k_sleep(K_MSEC) | app_timer 基于 RTC 低功耗；Zephyr k_timer 低功耗实现依赖 RTC；高精度周期用 TIMER/PPI |
| PPI/事件联动 | nRF5 SDK: nrf_drv_ppi_channel_alloc/assign/enable；GPIOTE/TIMER/SAADC 事件 | Zephyr/nrfx: nrfx_dppi / nrfx_ppi + 设备树；或 Zephyr 外设自带触发配置 | nRF52 用 PPI，nRF53/54 用 DPPIC；事件/任务寄存器地址需绑定；硬件联动省 CPU/功耗 |
| PWM 输出 | nRF5 SDK: nrf_drv_pwm_init/config/play (或 app_pwm) | Zephyr: pwm_set_dt/pwm_set_cycles + pwm_channel_setup_dt；pwm-leds | PWM 外设实例按型号与引脚；频率/占空比/极性；EasyDMA 序列；低功耗停止 |
| I2C 读写 | nRF5 SDK: nrf_drv_twi_tx(&twi, addr, tx, len, false); nrf_drv_twi_rx(&twi, addr, rx, len) | Zephyr: i2c_write_dt/i2c_read_dt/i2c_write_read_dt；i2c_burst_read_dt | TWIM 引脚映射/上拉 4.7kΩ；Zephyr 设备树 'status = "okay"'；NACK/错误处理；nRF54 差异 |
| UART 收发 | nRF5 SDK: app_uart_init/app_uart_put/app_uart_get 或 nrf_drv_uarte | Zephyr: device tree chosen 'zephyr,console'/uart；uart_poll_out；uart_rx_enable/中断/DMA；printk/LOG_* | Zephyr 控制台可能用 UART0/RTT；nRF5340 应用核/网络核各有 UART；DK VCOM 引脚 P0.06/P0.08 |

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
    // 备注：NFC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

在 nRF52840 vs nRF5340 vs nRF54L15 上落实「NFC」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：nRF52/53 NFCT；nRF54 按型号；天线调谐/引脚不可 GPIO；NFC-A 标签/reader 模式。
- 边界条件：app_timer 基于 RTC 低功耗；Zephyr k_timer 低功耗实现依赖 RTC；高精度周期用 TIMER/PPI。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「NFC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NFC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-nrf-cross-api-004](./r01-nrf-cross-api-004.md)

---

**上一篇**：[nRF52/53/54 跨系列 API 对照速查表：SAADC 采样（nRF52-DK vs n](./r01-nrf-cross-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列 API 对照速查表：Timer/定时任务（nRF52-DK vs](./r01-nrf-cross-api-004.md)
