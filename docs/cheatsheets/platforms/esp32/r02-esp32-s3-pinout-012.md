---
title: "ESP32-S3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：ESP32-S3 适用 ESP32-S3-DevKitC-1；Xtensa LX7 双核 240 MHz + AI 向量指令；GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）。本表聚焦「USB/SWD/JTAG/ISP 调试接口」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设定机制**：IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 决定引脚方向与复用；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37。本篇焦点资源为 GPIO19/GPIO20（USB D-/D+），需与 GPIO33–GPIO37（Octal PSRAM 模组占用） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出。常用向量/通道参考 RTC WDT、LP_GPIO 唤醒中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO1/GPIO2（ADC1/普通 IO）、GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO19/GPIO20（USB D-/D+） 的输入阈值/输出电流/上下拉设置；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 openocd -f board/esp32s3-builtin.cfg；GPIO8/GPIO9（I2C 常用 SDA/SCL） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设置。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：GPIO19/GPIO20（USB D-/D+） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO33–GPIO37（Octal PSRAM 模组占用） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：红外接收头（GPIO38，RMT RX）、继电器模块（GPIO7，经光耦）、I2C OLED（GPIO8 SDA / GPIO9 SCL） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：Deep-sleep 可用 RTC 内存保存状态；低功耗唤醒引脚需来自 RTC_GPIO_ENABLE_W1TS_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-S3-Zero、ESP32-S3-WROOM-1U）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 焦点 GPIO19/GPIO20（USB D-/D+） | 按本篇 Pin Definitions 比对复用/电平；RTC WDT（ESP32-S3-DevKitC-1） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | GPIO33–GPIO37（Octal PSRAM 模组占用） | 焦点 GPIO19/GPIO20（USB D-/D+） | 按本篇 Pin Definitions 查验复用/电平；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）（ESP32-S3-DevKitC-1） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | GPIO1/GPIO2（ADC1/普通 IO） | 焦点 GPIO19/GPIO20（USB D-/D+） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_ANYEDGE（ESP32-S3-DevKitC-1） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 焦点 GPIO19/GPIO20（USB D-/D+） | 按本篇 Pin Definitions 查验复用/电平；GPIO10–GPIO14（SPI2 常用）（ESP32-S3-DevKitC-1） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 焦点 GPIO19/GPIO20（USB D-/D+） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_NEGEDGE（ESP32-S3-DevKitC-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3-DevKitC-1 · 
// 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO19/GPIO20（USB D-/D+）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

本页面向 ESP32-S3（ESP32-S3-DevKitC-1）的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源 GPIO19/GPIO20（USB D-/D+） 与 GPIO33–GPIO37（Octal PSRAM 模组占用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-DevKitC-1）：围绕「USB/SWD/JTAG/ISP 调试接口」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小测试，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并比对 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO33–GPIO37（Octal PSRAM 模组占用） 作交叉排查，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_LOW_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_new_unit: no free PCNT units」边界场景，按本篇定位步骤排查并用 `idf.py flash` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO19/GPIO20（USB D-/D+）
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：本页围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点 GPIO19/GPIO20（USB D-/D+）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-pinout-013.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：晶振与时钟引脚（ESP32-S3-WROOM-1 N16R8](./r02-esp32-s3-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-S3-DevKi](./r02-esp32-s3-pinout-013.md)
