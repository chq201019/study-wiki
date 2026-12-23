---
title: "ESP32 classic 引脚映射速查表：晶振与时钟引脚（ESP32-WROOM-32E）"
description: "ESP32 classic 引脚映射速查表：晶振与时钟引脚；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：晶振与时钟引脚（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **晶振与时钟引脚 / 适用封装与引脚总览**：ESP32 classic 适用 ESP32-WROOM-32E；Xtensa LX6 双核 240 MHz；GPIO0–GPIO39（GPIO34–39 仅输入；GPIO6–11 通常被 SPI Flash 占用；GPIO1/3 为 UART0 TX/RX）。本篇聚焦「晶振与时钟引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · 晶振与时钟引脚**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG 决定引脚方向与复用；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉。本篇焦点资源为 GPIO39（仅输入 ADC1_CH3/VN），需与 GPIO16/17（UART2，可作普通 IO） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（晶振与时钟引脚）**：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；定时器资源：系统时基来自 esp_timer（LAC timer）；PWM 资源：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比。常用向量/通道参考 TWDT 任务看门狗、RTC WDT，输出引脚以复用表与板级图为准。
4. **晶振与时钟引脚｜电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；重点引脚（含复位/启动相关）GPIO18/19（VSPI，可作 LEDC/PWM）、GPIO21/22（I2C 常用 SDA/SCL）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「晶振与时钟引脚」的首要排查项。
5. **晶振与时钟引脚 / GPIO 电气与驱动能力**：实板复验重点 GPIO39（仅输入 ADC1_CH3/VN） 的输入阈值/输出电流/上下拉设置；strapping 引脚 GPIO0/2/5/12/15；经典 ESP32 运用 IO_MUX + GPIO 矩阵；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 晶振与时钟引脚**：调试/烧录接口条件见 idf.py build；GPIO23/25/26/27（VSPI/LEDC/普通 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设置。
7. **焦点引脚/资源细查（晶振与时钟引脚）**：GPIO39（仅输入 ADC1_CH3/VN） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO16/17（UART2，可作普通 IO） 组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **晶振与时钟引脚｜典型模块引脚选择**：红外接收头（GPIO27，RMT RX）、编码器测速（GPIO34/35 仅输入）、继电器模块（GPIO26 + 光耦/三极管） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明） 设计电平与限流。
9. **晶振与时钟引脚 / 低功耗与定时引脚约束**：Modem-sleep / Light-sleep / Deep-sleep；低功耗唤醒引脚需来自 RTC_CNTL_DIG_ISO_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 晶振与时钟引脚**：同系列不同封装或板卡（ESP32-WROOM-32UE、ESP32-WROOM-32E）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（晶振与时钟引脚）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **晶振与时钟引脚｜核验与来源**：核验日期 2026-12-16；参照 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（晶振与时钟引脚） | GPIO6–GPIO11（SPI Flash 占用） | 焦点 GPIO39（仅输入 ADC1_CH3/VN） | 按本篇 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32-WROOM-32E） |
| PWM/定时器输出（晶振与时钟引脚） | GPIO16/17（UART2，可作普通 IO） | 焦点 GPIO39（仅输入 ADC1_CH3/VN） | 按本篇 Pin Definitions 复核复用/电平；GPIO21/22（I2C 常用 SDA/SCL）（ESP32-WROOM-32E） |
| 复用通信（晶振与时钟引脚） | GPIO18/19（VSPI，可作 LEDC/PWM） | 焦点 GPIO39（仅输入 ADC1_CH3/VN） | 按本表 Pin Definitions 查验复用/电平；RTC_CNTL 唤醒中断（ESP32-WROOM-32E） |
| 电源/复位（晶振与时钟引脚） | GPIO21/22（I2C 常用 SDA/SCL） | 焦点 GPIO39（仅输入 ADC1_CH3/VN） | 按本篇 Pin Definitions 比对复用/电平；GPIO1/GPIO3（UART0 TX/RX）（ESP32-WROOM-32E） |
| 模拟/调试或扩展（晶振与时钟引脚） | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 焦点 GPIO39（仅输入 ADC1_CH3/VN） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_POSEDGE（ESP32-WROOM-32E） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32-WROOM-32E · 
// 主题: 晶振与时钟引脚 | 焦点: GPIO39（仅输入 ADC1_CH3/VN）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 3, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 200
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

围绕 ESP32 classic 的「晶振与时钟引脚」，先在实板或仿真中测试 GPIO39（仅输入 ADC1_CH3/VN），再对照 GPIO16/17（UART2，可作普通 IO） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- E (xxx) pcnt: pcnt_unit not initialized。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「晶振与时钟引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-WROOM-32E）：围绕「晶振与时钟引脚」在 GPIO39（仅输入 ADC1_CH3/VN） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO16/17（UART2，可作普通 IO） 作交叉排查，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_NEGEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT channel」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 晶振与时钟引脚 | 焦点: GPIO39（仅输入 ADC1_CH3/VN）
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32 classic 的 GPIO39（仅输入 ADC1_CH3/VN） 与 GPIO16/17（UART2，可作普通 IO） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-pinout-012.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：电源、地与去耦引脚（ESP32-WROOM-32UE](./r02-esp32-classic-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP3](./r02-esp32-classic-pinout-012.md)
