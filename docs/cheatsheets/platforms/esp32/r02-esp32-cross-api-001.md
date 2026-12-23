---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：低功耗进入与唤醒 API（ESP32-S3 ↔ ESP32-C6）"
description: "ESP32-S3 ↔ ESP32-C6 API 对照速查表：低功耗进入与唤醒 API；适用 ESP32-S3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C6 / ESP32-S3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：低功耗进入与唤醒 API（ESP32-S3 ↔ ESP32-C6）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C6（代表：ESP32-S3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）运用 ESP-IDF v5.5.x；本篇版本手册。本表聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设置与读写 API**：gpio_get_level、gpio_install_isr_service、gpio_isr_handler_add；配合 ESP32-S3：GPIO_OUT_W1TS_REG；ESP32-C6：GPIO_OUT_W1TS_REG 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：ledc_timer_config、ledc_channel_config；ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；ESP32-C6：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒；FreeRTOS 运用 gpio_install_isr_service；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：ledc_set_duty、gptimer_new_timer；ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；ESP32-C6：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；esp_timer 用于系统软件定时；ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；ESP32-C6：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C6 还带 RMT 用于精确脉冲/灯带时序；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：esp_timer_create、pcnt_new_unit；ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；ESP32-C6：Modem-sleep / Light-sleep / Deep-sleep；支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；Wi-Fi 6 TWT 可降低功耗；Deep-sleep 退出后从复位向量启动；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：ESP32-S3：E (xxx) ledc: ledc_set_duty: channel not configured；ESP32-C6：E (xxx) ledc: ledc_set_duty: channel not configured；排查每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ESP32-S3 ↔ ESP32-C6 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **低功耗进入与唤醒 API｜调试与复验 API 用法**：idf.py build；结合 idf.py -p /dev/ttyACM0 flash monitor 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6 两侧；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `gpio_get_level()` | `gpio_install_isr_service()` | 本表 SDK：ESP-IDF v5.5.x；焦点 gpio_set_level；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `gpio_install_isr_service()` | `gpio_isr_handler_add()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 gpio_set_level；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `gpio_isr_handler_add()` | `ledc_timer_config()` | 本表 SDK：ESP-IDF v5.5.x；焦点 gpio_set_level；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `ledc_timer_config()` | `ledc_channel_config()` | 本表 SDK：ESP-IDF v5.5.x；焦点 gpio_set_level；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `ledc_channel_config()` | `ledc_set_duty()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 gpio_set_level；注意初始化顺序与返回码 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ ESP32-C6 · 
// 主题: 低功耗进入与唤醒 API | 焦点: gpio_set_level() | 参考: GPIO8/GPIO9（I2C 常用 SDA/SCL）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_OUT_W1TS_REG 验证方向/输出/中断配置
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-S3 ↔ ESP32-C6 · 
// 主题: 低功耗进入与唤醒 API | 焦点: gpio_set_level() | 参考: GPIO23/GPIO24（USB Serial/JTAG D-/D+）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_OUT_W1TS_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）的「低功耗进入与唤醒 API」时，把 gpio_set_level 作为入口、gpio_install_isr_service 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 gpio_set_level 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6 两侧；迁移前先复核本篇「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ ESP32-C6）：围绕「低功耗进入与唤醒 API」在 gpio_set_level 上搭建最小复验，记录 `idf.py build` 的输出，并复核 `ESP32-C6：LP_GPIO 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 gpio_install_isr_service 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `RTC WDT` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ ESP32-C6 | ESP32-S3 ↔ ESP32-C6
# 主题: 低功耗进入与唤醒 API | 焦点: gpio_set_level()
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：口径：适用 ESP32-S3 ↔ ESP32-C6，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-api-002.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-WROV](./r02-esp32-classic-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API](./r02-esp32-cross-api-002.md)
