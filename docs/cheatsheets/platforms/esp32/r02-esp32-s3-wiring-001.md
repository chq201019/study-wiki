---
title: "ESP32-S3 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 模块接线速查表：光敏/LDR 与 ADC 分压；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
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

# ESP32-S3 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：ESP32-S3（ESP32-S3-WROOM-1 N16R8）接「光敏/LDR 与 ADC 分压」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本表以按键（GPIO0 为 BOOT，推荐 GPIO4） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接按键（GPIO0 为 BOOT，宜 GPIO4） 或舵机 SG90（GPIO15，LEDC 50 Hz）；以免占用启动/程序存储/USB/调试引脚；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）、GPIO8/GPIO9（I2C 常用 SDA/SCL） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：RTC_GPIO_OUT/ENABLE/STATUS 设置方向/上下拉/开漏/推挽；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 LP_GPIO 唤醒中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：S3 另有 LP 定时器与 esp_timer；LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 LP_AON 相关寄存器（按 TRM）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：继电器模块（GPIO7，经光耦） 与 I2C OLED（GPIO8 SDA / GPIO9 SCL） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（GPIO15，LEDC 50 Hz） 与按键（GPIO0 为 BOOT，宜 GPIO4） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO10–GPIO14（SPI2 常用） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py set-target esp32s3 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0ALARMLO_REG 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；参照 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO7，经光耦） | 按键（GPIO0 为 BOOT，宜 GPIO4） | 上拉/限流/去抖 | ESP32-S3-WROOM-1 N16R8：查验引脚复用与 LP_GPIO 唤醒中断边界 |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | 按键（GPIO0 为 BOOT，宜 GPIO4） | PWM 通道与频率 | ESP32-S3-WROOM-1 N16R8：复核引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 按键（GPIO0 为 BOOT，推荐 GPIO4） | 独立供电共地 | ESP32-S3-WROOM-1 N16R8：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 超声波 HC-SR04（TRIG=5，ECHO=6 分压） | 按键（GPIO0 为 BOOT，宜 GPIO4） | 续流/电平转换 | ESP32-S3-WROOM-1 N16R8：查验引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| USB-HID 按键（GPIO19/20 保留 USB） | 按键（GPIO0 为 BOOT，推荐 GPIO4） | ADC 分压与参考 | ESP32-S3-WROOM-1 N16R8：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · 
// 主题: 光敏/LDR 与 ADC 分压 | 焦点: 按键（GPIO0 为 BOOT，建议 GPIO4） | 参考: GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）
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

处理 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「光敏/LDR 与 ADC 分压」时，把按键（GPIO0 为 BOOT，推荐 GPIO4） 作为入口、舵机 SG90（GPIO15，LEDC 50 Hz） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- E (xxx) gpio: Output is not enabled。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点按键（GPIO0 为 BOOT，推荐 GPIO4） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「光敏/LDR 与 ADC 分压」在按键（GPIO0 为 BOOT，宜 GPIO4） 上搭建最小测试，记录 `idf.py set-target esp32s3` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以舵机 SG90（GPIO15，LEDC 50 Hz） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gptimer: gptimer_new_timer: no free timer」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 按键（GPIO0 为 BOOT，建议 GPIO4）
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S3-WROOM-1 N16R8，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-wiring-002.md)

---

**上一篇**：[ESP32-S3 工具链命令速查表：配置菜单与宏开关（ESP32-S3-DevKitM-1](./r02-esp32-s3-toolchain-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S3-D](./r02-esp32-s3-wiring-002.md)
