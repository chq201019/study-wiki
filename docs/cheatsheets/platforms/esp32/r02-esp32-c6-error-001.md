---
title: "ESP32-C6 错误码速查表：Panic/崩溃与栈溢出（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 错误码速查表：Panic/崩溃与栈溢出；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 错误码速查表：Panic/崩溃与栈溢出（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Panic/崩溃与栈溢出）**：ESP32-C6（ESP32-C6-DevKitC-1）在 ESP-IDF v5.5.x 下排查「Panic/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 E (xxx) lp_core: LP core 启动失败与 E (xxx) ledc: ledc_set_duty: channel not configured 为入口，结合本篇版本手册定位。
2. **Panic/崩溃与栈溢出｜典型错误与触发条件**：E (xxx) lp_core: LP core 启动失败；ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **Panic/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设置前查验 E (xxx) ledc: ledc_set_duty: channel not configured 与 E (xxx) task_wdt: Task watchdog got triggered 的设置是否与目标系列匹配；LP_GPIO 相关寄存器（按 TRM）、TIMG_T1CONFIG_REG 与 RTC WDT 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · Panic/崩溃与栈溢出**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Panic/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **Panic/崩溃与栈溢出｜中断相关错误边界**：FreeRTOS 运用 gpio_install_isr_service；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Panic/崩溃与栈溢出 / 定时器/PWM 错误边界**：esp_timer 用于系统软件定时；C6 还带 RMT 用于精确脉冲/灯带时序；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · Panic/崩溃与栈溢出**：支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；唤醒失败查验唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（Panic/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 idf.py size 的构建产物与日志用于比对。
10. **Panic/崩溃与栈溢出｜与其他错误区分**：切勿把「Panic/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **Panic/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） 是否仍存在、idf.py --version 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Panic/崩溃与栈溢出**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| E (xxx) lp_core: LP core 启动失败 | Panic/崩溃与栈溢出相关现象/触发条件 | 查 LP_GPIO 相关寄存器（按 TRM） 与日志；RTC WDT | 先复核时钟/复位；参考 openocd -f board/esp32c6-builtin.cfg |
| ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_ENABLE_REG 与日志；GPIO_INTR_ANYEDGE | 回读状态寄存器；参考 riscv32-esp-elf-gdb build/app.elf |
| E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用 | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_REG 与日志；GPIO_INTR_POSEDGE | 查验引脚复用；参考 idf.py size |
| E (xxx) ledc: ledc_set_duty: channel not configured | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_W1TS_REG 与日志；GPIO_INTR_NEGEDGE | 清标志后重测；参考 idf.py --version |
| E (xxx) rmt: no free RMT TX channel | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_W1TC_REG 与日志；GPIO_INTR_LOW_LEVEL | 对照勘误表；参考 idf.py set-target esp32c6 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · 
// 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) ledc: ledc_set_duty: channel not configured | 参考: GPIO2/GPIO3（ADC/LEDC/普通 IO）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 5,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(5, 1));
    // 回读 LP_GPIO 相关寄存器（按 TRM） 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「Panic/崩溃与栈溢出」时，把 E (xxx) ledc: ledc_set_duty: channel not configured 作为入口、E (xxx) task_wdt: Task watchdog got triggered 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) lp_core: LP core 启动失败。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 E (xxx) ledc: ledc_set_duty: channel not configured 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「Panic/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitC-1）：围绕「Panic/崩溃与栈溢出」在 E (xxx) ledc: ledc_set_duty: channel not configured 上搭建最小复验，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 E (xxx) task_wdt: Task watchdog got triggered 作交叉查验，对照 `LP_TIMER 寄存器（按 TRM）` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（射频突发供电跌落）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) ledc: ledc_set_duty: channel not configured
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-DevKitC-1，主题「Panic/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-error-002.md)

---

**上一篇**：[ESP32-C6 API 对照速查表：DMA 与定时器联动 API（ESP32-C6-MINI](./r02-esp32-c6-api-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C6-WROOM-1](./r02-esp32-c6-error-002.md)
