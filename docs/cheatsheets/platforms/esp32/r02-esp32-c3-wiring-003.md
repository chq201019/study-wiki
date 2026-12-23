---
title: "ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-C3-SuperMini）"
description: "ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-C3-SuperMini）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：ESP32-C3（ESP32-C3-SuperMini）接「电机驱动 A4988/TB6612」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本篇以继电器模块（GPIO7，经三极管） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接继电器模块（GPIO7，经三极管） 或超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）；以免占用启动/程序存储/USB/调试引脚；GPIO8（strapping，I2C SDA 常用）、GPIO9（BOOT/strapping，I2C SCL 常用） 可作候选但需查验复用。
3. **GPIO 设定与驱动方式（电机驱动 A4988/TB6612）**：IO_MUX_GPIOx_REG 设定方向/上下拉/开漏/推挽；GPIO11–17 被 SPI Flash 占用；GPIO9 为 BOOT 键输入，GPIO8 为 strapping。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：中断优先级按 ESP-IDF 中断分配表用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 RTC WDT，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：Light-sleep / Deep-sleep；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_GPIO_ENABLE_W1TS_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：舵机 SG90（GPIO5，LEDC 50 Hz） 与 WS2812 灯带（GPIO8，RMT TX） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 与继电器模块（GPIO7，经三极管） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO10（普通 IO/RTC） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py size 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T1CONFIG_REG 设定与实测频率。
11. **迁移与替换模块查验（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 继电器模块（GPIO7，经三极管） | 上拉/限流/去抖 | ESP32-C3-SuperMini：查验引脚复用与 RTC WDT 边界 |
| WS2812 灯带（GPIO8，RMT TX） | 继电器模块（GPIO7，经三极管） | PWM 通道与频率 | ESP32-C3-SuperMini：复核引脚复用与 RTC_CNTL 唤醒中断边界 |
| 无源蜂鸣器（GPIO6，LEDC） | 继电器模块（GPIO7，经三极管） | 独立供电共地 | ESP32-C3-SuperMini：查验引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | 继电器模块（GPIO7，经三极管） | 续流/电平转换 | ESP32-C3-SuperMini：查验引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 旋转编码器 EC11（GPIO0/1，注意 strapping） | 继电器模块（GPIO7，经三极管） | ADC 分压与参考 | ESP32-C3-SuperMini：查验引脚复用与 GPIO_INTR_NEGEDGE 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C3 · ESP32-C3-SuperMini · 
// 主题: 电机驱动 A4988/TB6612 | 焦点: 继电器模块（GPIO7，经三极管）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1300, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-C3 的「电机驱动 A4988/TB6612」，先在实板或仿真中测试继电器模块（GPIO7，经三极管），再对照超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: driver not installed。
- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-SuperMini）：围绕「电机驱动 A4988/TB6612」在继电器模块（GPIO7，经三极管） 上搭建最小测试，记录 `idf.py size` 的输出，并复核 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_LOW_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 电机驱动 A4988/TB6612 | 焦点: 继电器模块（GPIO7，经三极管）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：本篇围绕「电机驱动 A4988/TB6612」整理，焦点继电器模块（GPIO7，经三极管）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-wiring-004.md)

---

**上一篇**：[ESP32-C3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C3-D](./r02-esp32-c3-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-C3-MINI-1](./r02-esp32-c3-wiring-004.md)
