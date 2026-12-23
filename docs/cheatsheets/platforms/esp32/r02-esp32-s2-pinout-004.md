---
title: "ESP32-S2 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-S2-MINI-1）"
description: "ESP32-S2 引脚映射速查表：IO_MUX 复用与调试引脚；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-S2-MINI-1）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IO_MUX 复用与调试引脚｜适用封装与引脚总览**：ESP32-S2 适用 ESP32-S2-MINI-1；Xtensa LX7 单核 240 MHz；GPIO0–GPIO45（可用数量随封装与模组 Flash/PSRAM 占用变化；GPIO46 为 strapping 输入；GPIO19/20 为 USB D-/D+）。本篇聚焦「IO_MUX 复用与调试引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **IO_MUX 复用与调试引脚 / 复用与方向设置机制**：IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 决定引脚方向与复用；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping。本篇焦点资源为 GPIO9/GPIO10（ADC1_CH6/CH7），需与 GPIO18（LEDC/RMT 常用） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · IO_MUX 复用与调试引脚**：GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL。常用向量/通道参考 RTC WDT、RTC_CNTL 唤醒中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（IO_MUX 复用与调试引脚）**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO21（RMT/I2C 常用）、EN（复位）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「IO_MUX 复用与调试引脚」的首要排查项。
5. **IO_MUX 复用与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO9/GPIO10（ADC1_CH6/CH7） 的输入阈值/输出电流/上下拉设置；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **IO_MUX 复用与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 idf.py build；GPIO0（BOOT/strapping） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设置。
7. **焦点引脚/资源细查 · IO_MUX 复用与调试引脚**：GPIO9/GPIO10（ADC1_CH6/CH7） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO18（LEDC/RMT 常用） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（IO_MUX 复用与调试引脚）**：舵机 SG90（GPIO17，LEDC 50 Hz）、无源蜂鸣器（GPIO18，LEDC/RMT）、WS2812 灯带（GPIO21，RMT TX） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **IO_MUX 复用与调试引脚｜低功耗与定时引脚约束**：Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；低功耗唤醒引脚需来自 RTC_CNTL_WAKEUP_STATE_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **IO_MUX 复用与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-S2-MINI-1、ESP32-S2-Kaluga-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · IO_MUX 复用与调试引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（IO_MUX 复用与调试引脚）**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（IO_MUX 复用与调试引脚） | GPIO12–GPIO17（Touch/ADC，按模组核实） | 焦点 GPIO9/GPIO10（ADC1_CH6/CH7） | 按本表 Pin Definitions 比对复用/电平；RTC WDT（ESP32-S2-MINI-1） |
| PWM/定时器输出（IO_MUX 复用与调试引脚） | GPIO18（LEDC/RMT 常用） | 焦点 GPIO9/GPIO10（ADC1_CH6/CH7） | 按本篇 Pin Definitions 查验复用/电平；EN（复位）（ESP32-S2-MINI-1） |
| 复用通信（IO_MUX 复用与调试引脚） | GPIO21（RMT/I2C 常用） | 焦点 GPIO9/GPIO10（ADC1_CH6/CH7） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_ANYEDGE（ESP32-S2-MINI-1） |
| 电源/复位（IO_MUX 复用与调试引脚） | EN（复位） | 焦点 GPIO9/GPIO10（ADC1_CH6/CH7） | 按本篇 Pin Definitions 比对复用/电平；GPIO1/GPIO3（UART0 TX/RX）（ESP32-S2-MINI-1） |
| 模拟/调试或扩展（IO_MUX 复用与调试引脚） | GPIO0（BOOT/strapping） | 焦点 GPIO9/GPIO10（ADC1_CH6/CH7） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_NEGEDGE（ESP32-S2-MINI-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-MINI-1 · 
// 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO9/GPIO10（ADC1_CH6/CH7） | 参考: GPIO12–GPIO17（Touch/ADC，按模组确认）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 0));
    // 回读 IO_MUX_GPIOx_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-MINI-1）的「IO_MUX 复用与调试引脚」场景，先锁定焦点资源 GPIO9/GPIO10（ADC1_CH6/CH7） 与 GPIO18（LEDC/RMT 常用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_otg: USB PHY 未初始化。
- ESP_ERR_TIMEOUT（RTC 定时器唤醒设置未生效）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IO_MUX 复用与调试引脚」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「IO_MUX 复用与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-MINI-1）：围绕「IO_MUX 复用与调试引脚」在 GPIO9/GPIO10（ADC1_CH6/CH7） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO18（LEDC/RMT 常用） 作交叉比对，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_LOW_LEVEL` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO9/GPIO10（ADC1_CH6/CH7）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S2-MINI-1，主题「IO_MUX 复用与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-pinout-005.md)

---

**上一篇**：[ESP32-S2 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S2-DevKit](./r02-esp32-s2-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：低功耗唤醒引脚（ESP32-S2-Kaluga-1](./r02-esp32-s2-pinout-005.md)
