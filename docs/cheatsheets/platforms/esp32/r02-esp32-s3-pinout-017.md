---
title: "ESP32-S3 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 引脚映射速查表：电机驱动/舵机 PWM 引脚；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-S3 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（电机驱动/舵机 PWM 引脚）**：ESP32-S3 适用 ESP32-S3-DevKitC-1；Xtensa LX7 双核 240 MHz + AI 向量指令；GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）。本篇聚焦「电机驱动/舵机 PWM 引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **电机驱动/舵机 PWM 引脚｜复用与方向设置机制**：IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 决定引脚方向与复用；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致。本表焦点资源为 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），需与 GPIO10–GPIO14（SPI2 常用） 一并比对是否共享同一端口/定时器/中断组。
3. **电机驱动/舵机 PWM 引脚 / 中断/定时器/PWM 引脚**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出。常用向量/通道参考 RTC WDT、LP_GPIO 唤醒中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 电机驱动/舵机 PWM 引脚**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）、GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「电机驱动/舵机 PWM 引脚」的首要排查项。
5. **GPIO 电气与驱动能力（电机驱动/舵机 PWM 引脚）**：设置前排查 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 的输入阈值/输出电流/上下拉设置；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **电机驱动/舵机 PWM 引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 idf.py build；GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设定。
7. **电机驱动/舵机 PWM 引脚 / 焦点引脚/资源细查**：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO10–GPIO14（SPI2 常用） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 电机驱动/舵机 PWM 引脚**：舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT）、WS2812 灯带（GPIO21，RMT TX） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束（电机驱动/舵机 PWM 引脚）**：Light-sleep / Deep-sleep；低功耗唤醒引脚需来自 RTC_GPIO_ENABLE_W1TS_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **电机驱动/舵机 PWM 引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-S3-WROOM-1 N16R8、ESP32-S3-DevKitC-1）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **电机驱动/舵机 PWM 引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 电机驱动/舵机 PWM 引脚**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（电机驱动/舵机 PWM 引脚） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 按本篇 Pin Definitions 查验复用/电平；RTC WDT（ESP32-S3-DevKitC-1） |
| PWM/定时器输出（电机驱动/舵机 PWM 引脚） | GPIO10–GPIO14（SPI2 常用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 按本篇 Pin Definitions 复核复用/电平；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）（ESP32-S3-DevKitC-1） |
| 复用通信（电机驱动/舵机 PWM 引脚） | GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_ANYEDGE（ESP32-S3-DevKitC-1） |
| 电源/复位（电机驱动/舵机 PWM 引脚） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 按本篇 Pin Definitions 比对复用/电平；GPIO47/GPIO48（按模组与封装比对）（ESP32-S3-DevKitC-1） |
| 模拟/调试或扩展（电机驱动/舵机 PWM 引脚） | GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_NEGEDGE（ESP32-S3-DevKitC-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3-DevKitC-1 · 
// 主题: 电机驱动/舵机 PWM 引脚 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 6, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 350
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「电机驱动/舵机 PWM 引脚」时，把 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 作为入口、GPIO10–GPIO14（SPI2 常用） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「电机驱动/舵机 PWM 引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-DevKitC-1）：围绕「电机驱动/舵机 PWM 引脚」在 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO10–GPIO14（SPI2 常用） 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_LOW_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_new_unit: no free PCNT units」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 电机驱动/舵机 PWM 引脚 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S3 的 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 与 GPIO10–GPIO14（SPI2 常用） 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-pinout-018.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-S3-WROOM-1 N1](./r02-esp32-s3-pinout-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：LCD/射频/高速接口占用（ESP32-S3-DevKitM](./r02-esp32-s3-pinout-018.md)
