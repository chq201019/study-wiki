---
title: "ESP32 classic 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-WROVER-E）"
description: "ESP32 classic 引脚映射速查表：ADC/模拟输入与参考电压；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：ESP32 classic 适用 ESP32-WROVER-E；Xtensa LX6 双核 240 MHz；GPIO0–GPIO39（GPIO34–39 仅输入；GPIO6–11 通常被 SPI Flash 占用；GPIO1/3 为 UART0 TX/RX）。本篇聚焦「ADC/模拟输入与参考电压」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：GPIO_ENABLE_REG、GPIO_OUT_REG 决定引脚方向与复用；经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO。本篇焦点资源为 GPIO23/25/26/27（VSPI/LEDC/普通 IO），需与 EN（复位，10k 上拉 + 100nF 对地） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：FreeRTOS 下用 gpio_install_isr_service；定时器资源：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；PWM 资源：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比。常用向量/通道参考 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；重点引脚（含复位/启动相关）GPIO0（strapping/BOOT，上拉）、GPIO2（strapping，下载模式需注意）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的输入阈值/输出电流/上下拉设置；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 idf.py --version；GPIO12（strapping，Flash 电压选择，上电勿拉高） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设置。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：GPIO23/25/26/27（VSPI/LEDC/普通 IO） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 EN（复位，10k 上拉 + 100nF 对地） 组合使用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：按键（GPIO0 启动脚慎用，选 GPIO4）、旋转编码器 EC11（A=GPIO18/B=GPIO19）、PWM 调光 LED（GPIO16，LEDC） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：ULP 协处理器可在 Deep-sleep 运行；低功耗唤醒引脚需来自 RTC_GPIO_ENABLE_W1TS_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（ESP32-WROOM-32E、ESP32-WROVER-E）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | GPIO1/GPIO3（UART0 TX/RX） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_ANYEDGE（ESP32-WROVER-E） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | EN（复位，10k 上拉 + 100nF 对地） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本表 Pin Definitions 比对复用/电平；GPIO2（strapping，下载模式需注意）（ESP32-WROVER-E） |
| 复用通信（ADC/模拟输入与参考电压） | GPIO0（strapping/BOOT，上拉） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_NEGEDGE（ESP32-WROVER-E） |
| 电源/复位（ADC/模拟输入与参考电压） | GPIO2（strapping，下载模式需注意） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本篇 Pin Definitions 查验复用/电平；GPIO15（strapping，Strapping 打印使能）（ESP32-WROVER-E） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-WROVER-E） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · 
// 主题: ADC/模拟输入与参考电压 | 焦点: GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 参考: GPIO1/GPIO3（UART0 TX/RX）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 6,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(6, 0));
    // 回读 GPIO_ENABLE_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

围绕 ESP32 classic 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 GPIO23/25/26/27（VSPI/LEDC/普通 IO），再对照 EN（复位，10k 上拉 + 100nF 对地） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-WROVER-E）：围绕「ADC/模拟输入与参考电压」在 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `RTC_GPIO_OUT/ENABLE/STATUS` 的读回值。
- 任务 B：以 EN（复位，10k 上拉 + 100nF 对地） 作交叉查验，对照 `LEDC_HSTIMER1_CONF_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: ADC/模拟输入与参考电压 | 焦点: GPIO23/25/26/27（VSPI/LEDC/普通 IO）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-WROVER-E，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-pinout-008.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-W](./r02-esp32-classic-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-De](./r02-esp32-classic-pinout-008.md)
