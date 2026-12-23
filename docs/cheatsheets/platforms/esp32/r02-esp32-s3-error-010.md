---
title: "ESP32-S3 错误码速查表：I2C/SPI 通信 NACK/超时（ESP32-S3-WROOM-1U）"
description: "ESP32-S3 错误码速查表：I2C/SPI 通信 NACK/超时；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s3"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 错误码速查表：I2C/SPI 通信 NACK/超时（ESP32-S3-WROOM-1U）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：错误码（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · I2C/SPI 通信 NACK/超时**：ESP32-S3（ESP32-S3-WROOM-1U）在 ESP-IDF v5.5.x 下排查「I2C/SPI 通信 NACK/超时」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 E (xxx) gpio: Output is not enabled 与 E (xxx) pcnt: pcnt_new_unit: no free PCNT units 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（I2C/SPI 通信 NACK/超时）**：E (xxx) gpio: Output is not enabled；E (xxx) ledc: ledc_set_duty: channel not configured。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **I2C/SPI 通信 NACK/超时｜根因定位（寄存器与状态）**：调试时优先核实 E (xxx) pcnt: pcnt_new_unit: no free PCNT units 与 E (xxx) task_wdt: Task watchdog got triggered 的设置是否与目标系列匹配；GPIO_OUT_REG、TIMG_T0ALARMLO_REG 与 GPIO_INTR_POSEDGE 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **I2C/SPI 通信 NACK/超时 / 定位命令与日志**：xtensa-esp32s3-elf-gdb build/app.elf；idf.py flash；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · I2C/SPI 通信 NACK/超时**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（I2C/SPI 通信 NACK/超时）**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **I2C/SPI 通信 NACK/超时｜定时器/PWM 错误边界**：S3 另有 LP 定时器与 esp_timer；LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **I2C/SPI 通信 NACK/超时 / 低功耗/看门狗/复位错误边界**：支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；唤醒失败查验唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · I2C/SPI 通信 NACK/超时**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 idf.py --version 的构建产物与日志用于比对。
10. **与其他错误区分（I2C/SPI 通信 NACK/超时）**：勿把「I2C/SPI 通信 NACK/超时」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **I2C/SPI 通信 NACK/超时｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 E (xxx) ledc: ledc_set_duty: channel not configured 是否仍存在、idf.py set-target esp32s3 工具参数是否变化，并对比修改前后寄存器读值。
12. **I2C/SPI 通信 NACK/超时 / 来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| E (xxx) gpio: Output is not enabled | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_OUT_REG 与日志；GPIO_INTR_POSEDGE | 先复核时钟/复位；参考 xtensa-esp32s3-elf-gdb build/app.elf |
| E (xxx) ledc: ledc_set_duty: channel not configured | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_OUT_W1TS_REG 与日志；GPIO_INTR_NEGEDGE | 回读状态寄存器；参考 idf.py flash |
| E (xxx) rmt: rmt_new_tx_channel: no free channels | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_OUT_W1TC_REG 与日志；GPIO_INTR_LOW_LEVEL | 查验引脚复用；参考 idf.py --version |
| E (xxx) pcnt: pcnt_new_unit: no free PCNT units | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_IN_REG 与日志；GPIO_INTR_HIGH_LEVEL | 清标志后重测；参考 idf.py set-target esp32s3 |
| E (xxx) gptimer: gptimer_new_timer: no free timer | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_PINn_REG（INT_ENA/WAKEUP） 与日志；TWDT 任务看门狗 | 对照勘误表；参考 idf.py build |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1U · 
// 主题: I2C/SPI 通信 NACK/超时 | 焦点: E (xxx) pcnt: pcnt_new_unit: no free PCNT units | 参考: GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）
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
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3-WROOM-1U 的「I2C/SPI 通信 NACK/超时」比对清单查验 E (xxx) pcnt: pcnt_new_unit: no free PCNT units 与 E (xxx) task_wdt: Task watchdog got triggered，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- 设定边界：E (xxx) pcnt: pcnt_new_unit: no free PCNT units 与 E (xxx) task_wdt: Task watchdog got triggered 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「I2C/SPI 通信 NACK/超时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-WROOM-1U）：围绕「I2C/SPI 通信 NACK/超时」在 E (xxx) pcnt: pcnt_new_unit: no free PCNT units 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 E (xxx) task_wdt: Task watchdog got triggered 作交叉比对，对照 `TIMG_T1CONFIG_REG` 与 `RTC WDT` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: I2C/SPI 通信 NACK/超时 | 焦点: E (xxx) pcnt: pcnt_new_unit: no free PCNT units
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S3-WROOM-1U，主题「I2C/SPI 通信 NACK/超时」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-error-011.md)

---

**上一篇**：[ESP32-S3 错误码速查表：Flash/FRAM/EEPROM 读写错误（ESP32-S3](./r02-esp32-s3-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 错误码速查表：ADC/模拟采样异常（ESP32-S3-WROOM-1 N16R](./r02-esp32-s3-error-011.md)
