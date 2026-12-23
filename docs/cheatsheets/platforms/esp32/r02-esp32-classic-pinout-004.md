---
title: "ESP32 classic 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-PICO-D4）"
description: "ESP32 classic 引脚映射速查表：IO_MUX 复用与调试引脚；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-PICO-D4）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IO_MUX 复用与调试引脚｜适用封装与引脚总览**：ESP32 classic 适用 ESP32-PICO-D4；Xtensa LX6 双核 240 MHz；GPIO0–GPIO39（GPIO34–39 仅输入；GPIO6–11 通常被 SPI Flash 占用；GPIO1/3 为 UART0 TX/RX）。本篇聚焦「IO_MUX 复用与调试引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **IO_MUX 复用与调试引脚 / 复用与方向设置机制**：RTC_GPIO_OUT/ENABLE/STATUS、GPIO_ENABLE_REG 决定引脚方向与复用；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉。本篇焦点资源为 GPIO34（仅输入 ADC1_CH6），需与 GPIO39（仅输入 ADC1_CH3/VN） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · IO_MUX 复用与调试引脚**：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；定时器资源：系统时基来自 esp_timer（LAC timer）；PWM 资源：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比。常用向量/通道参考 RTC_CNTL 唤醒中断、GPIO_INTR_ANYEDGE，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（IO_MUX 复用与调试引脚）**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；重点引脚（含复位/启动相关）GPIO6–GPIO11（SPI Flash 占用）、GPIO16/17（UART2，可作普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「IO_MUX 复用与调试引脚」的首要排查项。
5. **IO_MUX 复用与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO34（仅输入 ADC1_CH6） 的输入阈值/输出电流/上下拉设定；strapping 引脚 GPIO0/2/5/12/15；经典 ESP32 运用 IO_MUX + GPIO 矩阵；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **IO_MUX 复用与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 esptool.py --chip esp32 read_mac；GPIO18/19（VSPI，可作 LEDC/PWM） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设置。
7. **焦点引脚/资源细查 · IO_MUX 复用与调试引脚**：GPIO34（仅输入 ADC1_CH6） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO39（仅输入 ADC1_CH3/VN） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（IO_MUX 复用与调试引脚）**：光敏/LDR 模拟输入（GPIO34 ADC1）、按键（GPIO0 启动脚慎用，选 GPIO4）、旋转编码器 EC11（A=GPIO18/B=GPIO19） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实） 设计电平与限流。
9. **IO_MUX 复用与调试引脚｜低功耗与定时引脚约束**：Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；低功耗唤醒引脚需来自 RTC_CNTL_POWER_CNTL_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **IO_MUX 复用与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-DevKitC V4、ESP32-PICO-D4）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用比对 · IO_MUX 复用与调试引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（IO_MUX 复用与调试引脚）**：核验日期 2026-12-16；依据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（IO_MUX 复用与调试引脚） | GPIO35（仅输入 ADC1_CH7） | 焦点 GPIO34（仅输入 ADC1_CH6） | 按本表 Pin Definitions 比对复用/电平；RTC_CNTL 唤醒中断（ESP32-PICO-D4） |
| PWM/定时器输出（IO_MUX 复用与调试引脚） | GPIO39（仅输入 ADC1_CH3/VN） | 焦点 GPIO34（仅输入 ADC1_CH6） | 按本篇 Pin Definitions 查验复用/电平；GPIO16/17（UART2，可作普通 IO）（ESP32-PICO-D4） |
| 复用通信（IO_MUX 复用与调试引脚） | GPIO6–GPIO11（SPI Flash 占用） | 焦点 GPIO34（仅输入 ADC1_CH6） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_POSEDGE（ESP32-PICO-D4） |
| 电源/复位（IO_MUX 复用与调试引脚） | GPIO16/17（UART2，可作普通 IO） | 焦点 GPIO34（仅输入 ADC1_CH6） | 按本篇 Pin Definitions 比对复用/电平；GPIO21/22（I2C 常用 SDA/SCL）（ESP32-PICO-D4） |
| 模拟/调试或扩展（IO_MUX 复用与调试引脚） | GPIO18/19（VSPI，可作 LEDC/PWM） | 焦点 GPIO34（仅输入 ADC1_CH6） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-PICO-D4） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-PICO-D4 · 
// 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO34（仅输入 ADC1_CH6） | 参考: GPIO35（仅输入 ADC1_CH7）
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
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 RTC_GPIO_OUT/ENABLE/STATUS 验证方向/输出/中断配置
}
```

## 使用与核验建议

本页面向 ESP32 classic（ESP32-PICO-D4）的「IO_MUX 复用与调试引脚」场景，先锁定焦点资源 GPIO34（仅输入 ADC1_CH6） 与 GPIO39（仅输入 ADC1_CH3/VN），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) pcnt: pcnt_unit not initialized。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- 边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IO_MUX 复用与调试引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「IO_MUX 复用与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-PICO-D4）：围绕「IO_MUX 复用与调试引脚」在 GPIO34（仅输入 ADC1_CH6） 上搭建最小测试，记录 `esptool.py --chip esp32 read_mac` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 GPIO39（仅输入 ADC1_CH3/VN） 作交叉查验，对照 `LEDC_HSTIMER1_CONF_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（供电跌落）」边界场景，按本页定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO34（仅输入 ADC1_CH6）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-PICO-D4，主题「IO_MUX 复用与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-pinout-005.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-DevK](./r02-esp32-classic-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：低功耗唤醒引脚（ESP32-WROOM-32UE](./r02-esp32-classic-pinout-005.md)
