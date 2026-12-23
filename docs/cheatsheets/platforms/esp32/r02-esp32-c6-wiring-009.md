---
title: "ESP32-C6 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-C6-MINI-1）"
description: "ESP32-C6 模块接线速查表：模拟传感器 I2C/SPI 读取；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（模拟传感器 I2C/SPI 读出）**：ESP32-C6（ESP32-C6-MINI-1）接「模拟传感器 I2C/SPI 读出」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本篇以 WS2812 灯带（GPIO8，RMT TX） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **模拟传感器 I2C/SPI 获取｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 WS2812 灯带（GPIO8，RMT TX） 或 I2C OLED（GPIO6 SDA / GPIO7 SCL）；以免占用启动/程序存储/USB/调试引脚；3V3/GND（电源）、LP GPIO 子集（唤醒源） 可作候选但需复核复用。
3. **模拟传感器 I2C/SPI 获取 / GPIO 设定与驱动方式**：GPIO_OUT_W1TS_REG 设定方向/上下拉/开漏/推挽；部分引脚带模拟/ADC 功能须查 DS 表；C6 引脚编号 0–30。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 模拟传感器 I2C/SPI 获取**：GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_NEGEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（模拟传感器 I2C/SPI 获取）**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **模拟传感器 I2C/SPI 读出｜电平转换与保护电路**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **模拟传感器 I2C/SPI 读出 / 低功耗与唤醒接线**：Modem-sleep / Light-sleep / Deep-sleep；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 LP_AON / LP_IO 相关寄存器（按 TRM）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 模拟传感器 I2C/SPI 获取**：光敏 ADC（GPIO0/1/2 等 ADC 引脚） 与 LP 唤醒按键（LP GPIO，低功耗域） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（GPIO6 SDA / GPIO7 SCL） 与 WS2812 灯带（GPIO8，RMT TX） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（模拟传感器 I2C/SPI 读出）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO0/GPIO1（ADC/普通 IO） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **模拟传感器 I2C/SPI 获取｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py set-target esp32c6 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_RTCCALICFG_REG 设置与实测频率。
11. **模拟传感器 I2C/SPI 读出 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 模拟传感器 I2C/SPI 获取**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | WS2812 灯带（GPIO8，RMT TX） | 上拉/限流/去抖 | ESP32-C6-MINI-1：复核引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| LP 唤醒按键（LP GPIO，低功耗域） | WS2812 灯带（GPIO8，RMT TX） | PWM 通道与频率 | ESP32-C6-MINI-1：比对引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | WS2812 灯带（GPIO8，RMT TX） | 独立供电共地 | ESP32-C6-MINI-1：查验引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| PWM 调光 LED（GPIO4，LEDC） | WS2812 灯带（GPIO8，RMT TX） | 续流/电平转换 | ESP32-C6-MINI-1：比对引脚复用与 LP_GPIO 唤醒中断边界 |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | WS2812 灯带（GPIO8，RMT TX） | ADC 分压与参考 | ESP32-C6-MINI-1：比对引脚复用与 TWDT 任务看门狗边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-C6-MINI-1 · 
// 主题: 模拟传感器 I2C/SPI 读取 | 焦点: WS2812 灯带（GPIO8，RMT TX）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1200, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-MINI-1）的「模拟传感器 I2C/SPI 获取」时，把 WS2812 灯带（GPIO8，RMT TX） 作为入口、I2C OLED（GPIO6 SDA / GPIO7 SCL） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 WS2812 灯带（GPIO8，RMT TX） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「模拟传感器 I2C/SPI 读出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-MINI-1）：围绕「模拟传感器 I2C/SPI 获取」在 WS2812 灯带（GPIO8，RMT TX） 上搭建最小复验，记录 `idf.py set-target esp32c6` 的输出，并比对 `GPIO_OUT_REG` 的读回值。
- 任务 B：以 I2C OLED（GPIO6 SDA / GPIO7 SCL） 作交叉复核，对照 `TIMG_T0CONFIG_REG` 与 `RTC WDT` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 模拟传感器 I2C/SPI 读取 | 焦点: WS2812 灯带（GPIO8，RMT TX）
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：本篇围绕「模拟传感器 I2C/SPI 获取」整理，焦点 WS2812 灯带（GPIO8，RMT TX）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-wiring-001.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：看门狗复位与外部复位电路（ESP32-C6-DevKitM-1](./r02-esp32-c6-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic API 对照速查表：低功耗进入与唤醒 API（ESP32-WROOM](./r02-esp32-classic-api-001.md)
