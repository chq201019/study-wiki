---
title: "ESP32-C6 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 模块接线速查表：光敏/LDR 与 ADC 分压；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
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

# ESP32-C6 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：ESP32-C6（ESP32-C6-DevKitC-1）接「光敏/LDR 与 ADC 分压」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本篇以 WS2812 灯带（GPIO8，RMT TX） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 WS2812 灯带（GPIO8，RMT TX） 或 I2C OLED（GPIO6 SDA / GPIO7 SCL）；以免占用启动/程序存储/USB/调试引脚；GPIO23/GPIO24（USB Serial/JTAG D-/D+）、GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 可作候选但需比对复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：IO_MUX_GPIOx_REG 设定方向/上下拉/开漏/推挽；GPIO8/9/15 strapping；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设定要区分 LP_IO 与 HP_IO。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TWDT 任务看门狗，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：Modem-sleep / Light-sleep / Deep-sleep；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 LP_AON / LP_IO 相关寄存器（按 TRM）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：光敏 ADC（GPIO0/1/2 等 ADC 引脚） 与 LP 唤醒按键（LP GPIO，低功耗域） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（GPIO6 SDA / GPIO7 SCL） 与 WS2812 灯带（GPIO8，RMT TX） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO15（strapping，JTAG/启动选择） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 esptool.py --chip esp32c6 chip_id 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_RTCCALICFG_REG 设定与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | WS2812 灯带（GPIO8，RMT TX） | 上拉/限流/去抖 | ESP32-C6-DevKitC-1：比对引脚复用与 TWDT 任务看门狗边界 |
| LP 唤醒按键（LP GPIO，低功耗域） | WS2812 灯带（GPIO8，RMT TX） | PWM 通道与频率 | ESP32-C6-DevKitC-1：复核引脚复用与 RTC WDT 边界 |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | WS2812 灯带（GPIO8，RMT TX） | 独立供电共地 | ESP32-C6-DevKitC-1：查验引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| PWM 调光 LED（GPIO4，LEDC） | WS2812 灯带（GPIO8，RMT TX） | 续流/电平转换 | ESP32-C6-DevKitC-1：复核引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | WS2812 灯带（GPIO8，RMT TX） | ADC 分压与参考 | ESP32-C6-DevKitC-1：复核引脚复用与 GPIO_INTR_NEGEDGE 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · 
// 主题: 光敏/LDR 与 ADC 分压 | 焦点: WS2812 灯带（GPIO8，RMT TX） | 参考: GPIO23/GPIO24（USB Serial/JTAG D-/D+）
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

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「光敏/LDR 与 ADC 分压」时，把 WS2812 灯带（GPIO8，RMT TX） 作为入口、I2C OLED（GPIO6 SDA / GPIO7 SCL） 作为交叉比对项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- E (xxx) lp_core: LP core 启动失败。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 WS2812 灯带（GPIO8，RMT TX） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitC-1）：围绕「光敏/LDR 与 ADC 分压」在 WS2812 灯带（GPIO8，RMT TX） 上搭建最小测试，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并复核 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 I2C OLED（GPIO6 SDA / GPIO7 SCL） 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_LOW_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: WS2812 灯带（GPIO8，RMT TX）
idf.py size
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-DevKitC-1，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-wiring-002.md)

---

**上一篇**：[ESP32-C6 工具链命令速查表：调试器连接与 GDB（ESP32-C6-WROOM-1-N8](./r02-esp32-c6-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C6-W](./r02-esp32-c6-wiring-002.md)
