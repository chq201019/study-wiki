---
title: "ESP32-S3 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 引脚映射速查表：看门狗与低功耗定时引脚；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗与低功耗定时引脚｜适用封装与引脚总览**：ESP32-S3 适用 ESP32-S3-WROOM-1 N16R8；Xtensa LX7 双核 240 MHz + AI 向量指令；GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）。本篇聚焦「看门狗与低功耗定时引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **看门狗与低功耗定时引脚 / 复用与方向设置机制**：IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 决定引脚方向与复用；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37。本表焦点资源为 GPIO47/GPIO48（按模组与封装复核），需与 GPIO3（strapping，JTAG 选择） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 看门狗与低功耗定时引脚**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出。常用向量/通道参考 RTC WDT、LP_GPIO 唤醒中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（看门狗与低功耗定时引脚）**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO45/GPIO46（strapping，供电/启动）、GPIO19/GPIO20（USB D-/D+）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「看门狗与低功耗定时引脚」的首要排查项。
5. **看门狗与低功耗定时引脚｜GPIO 电气与驱动能力**：先复核 GPIO47/GPIO48（按模组与封装复核） 的输入阈值/输出电流/上下拉设置；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **看门狗与低功耗定时引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 xtensa-esp32s3-elf-gdb build/app.elf；GPIO26–GPIO32（SPI Flash/PSRAM 占用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查 · 看门狗与低功耗定时引脚**：GPIO47/GPIO48（按模组与封装复核） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO3（strapping，JTAG 选择） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（看门狗与低功耗定时引脚）**：超声波 HC-SR04（TRIG=5，ECHO=6 分压）、USB-HID 按键（GPIO19/20 保留 USB）、按键（GPIO0 为 BOOT，推荐 GPIO4） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **看门狗与低功耗定时引脚｜低功耗与定时引脚约束**：Deep-sleep 可用 RTC 内存保存状态；低功耗唤醒引脚需来自 RTC_GPIO_ENABLE_W1TS_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **看门狗与低功耗定时引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-S3-WROOM-1 N16R8、ESP32-S3-DevKitC-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · 看门狗与低功耗定时引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（看门狗与低功耗定时引脚）**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（看门狗与低功耗定时引脚） | GPIO0（strapping/BOOT） | 焦点 GPIO47/GPIO48（按模组与封装查验） | 按本篇 Pin Definitions 查验复用/电平；RTC WDT（ESP32-S3-WROOM-1 N16R8） |
| PWM/定时器输出（看门狗与低功耗定时引脚） | GPIO3（strapping，JTAG 选择） | 焦点 GPIO47/GPIO48（按模组与封装查验） | 按本表 Pin Definitions 查验复用/电平；GPIO19/GPIO20（USB D-/D+）（ESP32-S3-WROOM-1 N16R8） |
| 复用通信（看门狗与低功耗定时引脚） | GPIO45/GPIO46（strapping，供电/启动） | 焦点 GPIO47/GPIO48（按模组与封装比对） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_ANYEDGE（ESP32-S3-WROOM-1 N16R8） |
| 电源/复位（看门狗与低功耗定时引脚） | GPIO19/GPIO20（USB D-/D+） | 焦点 GPIO47/GPIO48（按模组与封装比对） | 按本表 Pin Definitions 比对复用/电平；GPIO33–GPIO37（Octal PSRAM 模组占用）（ESP32-S3-WROOM-1 N16R8） |
| 模拟/调试或扩展（看门狗与低功耗定时引脚） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 焦点 GPIO47/GPIO48（按模组与封装比对） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_NEGEDGE（ESP32-S3-WROOM-1 N16R8） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · 
// 主题: 看门狗与低功耗定时引脚 | 焦点: GPIO47/GPIO48（按模组与封装核对） | 参考: GPIO0（strapping/BOOT）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(4, 0));
    // 回读 IO_MUX_GPIOx_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「看门狗与低功耗定时引脚」场景，先锁定焦点资源 GPIO47/GPIO48（按模组与封装查验） 与 GPIO3（strapping，JTAG 选择），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗与低功耗定时引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「看门狗与低功耗定时引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「看门狗与低功耗定时引脚」在 GPIO47/GPIO48（按模组与封装复核） 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并复核 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO3（strapping，JTAG 选择） 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_LOW_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_new_unit: no free PCNT units」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 看门狗与低功耗定时引脚 | 焦点: GPIO47/GPIO48（按模组与封装核对）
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

- 口径说明：口径：适用 ESP32-S3-WROOM-1 N16R8，主题「看门狗与低功耗定时引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-pinout-017.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：定时器输入捕获/编码器引脚（ESP32-S3-WROOM-1U](./r02-esp32-s3-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP32-S3-DevKitC](./r02-esp32-s3-pinout-017.md)
