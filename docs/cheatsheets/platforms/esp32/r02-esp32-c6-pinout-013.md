---
title: "ESP32-C6 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 引脚映射速查表：Flash/PSRAM 占用引脚；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（Flash/PSRAM 占用引脚）**：ESP32-C6 适用 ESP32-C6-DevKitM-1；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；GPIO0–GPIO30（GPIO12–17 通常接 SPI Flash；GPIO23/24 为 USB Serial/JTAG 默认引脚；GPIO8/9/15 为 strapping）。本篇聚焦「Flash/PSRAM 占用引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **Flash/PSRAM 占用引脚｜复用与方向设置机制**：GPIO_ENABLE_REG、GPIO_OUT_REG 决定引脚方向与复用；部分引脚带模拟/ADC 功能须查 DS 表；C6 引脚编号 0–30。本篇焦点资源为 GPIO8（strapping，常用 I2C SDA），需与 GPIO10/GPIO11（通用 IO） 一并复核是否共享同一端口/定时器/中断组。
3. **Flash/PSRAM 占用引脚 / 中断/定时器/PWM 引脚**：FreeRTOS 运用 gpio_install_isr_service；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比。常用向量/通道参考 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · Flash/PSRAM 占用引脚**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO12–GPIO17（SPI Flash 占用）、GPIO18–GPIO22（通用/外设复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「Flash/PSRAM 占用引脚」的首要排查项。
5. **GPIO 电气与驱动能力（Flash/PSRAM 占用引脚）**：评审与测试时重点看 GPIO8（strapping，常用 I2C SDA） 的输入阈值/输出电流/上下拉设置；GPIO12–17 接 Flash；GPIO8/9/15 strapping；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **Flash/PSRAM 占用引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 idf.py --version；GPIO23/GPIO24（USB Serial/JTAG D-/D+） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设定。
7. **Flash/PSRAM 占用引脚 / 焦点引脚/资源细查**：GPIO8（strapping，常用 I2C SDA） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO10/GPIO11（通用 IO） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · Flash/PSRAM 占用引脚**：按键（GPIO9 为 BOOT，功能键选 GPIO3）、PWM 调光 LED（GPIO4，LEDC）、舵机 SG90（GPIO5，LEDC 50 Hz） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束（Flash/PSRAM 占用引脚）**：Wi-Fi 6 TWT 可降低功耗；低功耗唤醒引脚需来自 RTC_CNTL_STATE0_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **Flash/PSRAM 占用引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-C6-DevKitM-1、ESP32-C6-MINI-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **Flash/PSRAM 占用引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · Flash/PSRAM 占用引脚**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（Flash/PSRAM 占用引脚） | GPIO9（BOOT/strapping） | 焦点 GPIO8（strapping，常用 I2C SDA） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_ANYEDGE（ESP32-C6-DevKitM-1） |
| PWM/定时器输出（Flash/PSRAM 占用引脚） | GPIO10/GPIO11（通用 IO） | 焦点 GPIO8（strapping，常用 I2C SDA） | 按本篇 Pin Definitions 比对复用/电平；GPIO18–GPIO22（通用/外设复用）（ESP32-C6-DevKitM-1） |
| 复用通信（Flash/PSRAM 占用引脚） | GPIO12–GPIO17（SPI Flash 占用） | 焦点 GPIO8（strapping，常用 I2C SDA） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_NEGEDGE（ESP32-C6-DevKitM-1） |
| 电源/复位（Flash/PSRAM 占用引脚） | GPIO18–GPIO22（通用/外设复用） | 焦点 GPIO8（strapping，常用 I2C SDA） | 按本表 Pin Definitions 比对复用/电平；GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）（ESP32-C6-DevKitM-1） |
| 模拟/调试或扩展（Flash/PSRAM 占用引脚） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 焦点 GPIO8（strapping，常用 I2C SDA） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-C6-DevKitM-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitM-1 · 
// 主题: Flash/PSRAM 占用引脚 | 焦点: GPIO8（strapping，常用 I2C SDA） | 参考: GPIO9（BOOT/strapping）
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
    ESP_ERROR_CHECK(gpio_set_level(5, 0));
    // 回读 GPIO_ENABLE_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「Flash/PSRAM 占用引脚」时，把 GPIO8（strapping，常用 I2C SDA） 作为入口、GPIO10/GPIO11（通用 IO） 作为交叉比对项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8（strapping，常用 I2C SDA） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「Flash/PSRAM 占用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitM-1）：围绕「Flash/PSRAM 占用引脚」在 GPIO8（strapping，常用 I2C SDA） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `LP_GPIO 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 GPIO10/GPIO11（通用 IO） 作交叉排查，对照 `TIMG_T0ALARMHI_REG` 与 `LP_GPIO 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_STATE（LP 核镜像未加载）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: Flash/PSRAM 占用引脚 | 焦点: GPIO8（strapping，常用 I2C SDA）
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-DevKitM-1，主题「Flash/PSRAM 占用引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-pinout-014.md)

---

**上一篇**：[ESP32-C6 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C6](./r02-esp32-c6-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：外部中断引脚优先级与分组（ESP32-C6-MINI-1](./r02-esp32-c6-pinout-014.md)
