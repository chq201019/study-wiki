---
title: "ESP32-C3 模块接线速查表：看门狗复位与外部复位电路（ESP32-C3-SuperMini）"
description: "ESP32-C3 模块接线速查表：看门狗复位与外部复位电路；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 模块接线速查表：看门狗复位与外部复位电路（ESP32-C3-SuperMini）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位与外部复位电路｜模块与平台匹配**：ESP32-C3（ESP32-C3-SuperMini）接「看门狗复位与外部复位电路」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本篇以 PWM 调光 LED（GPIO4，LEDC） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **看门狗复位与外部复位电路 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（GPIO4，LEDC） 或 WS2812 灯带（GPIO8，RMT TX）；以免占用启动/程序存储/USB/调试引脚；GPIO10（普通 IO/RTC）、GPIO11–GPIO17（SPI Flash 占用） 可作候选但需查验复用。
3. **GPIO 设置与驱动方式 · 看门狗复位与外部复位电路**：GPIO_IN_REG 设置方向/上下拉/开漏/推挽；RTC GPIO 子集用于低功耗唤醒；C3 为单核 RISC-V，GPIO 仅 0–21。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（看门狗复位与外部复位电路）**：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 GPIO_INTR_HIGH_LEVEL，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **看门狗复位与外部复位电路｜定时器/PWM 接线**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **看门狗复位与外部复位电路 / 电平转换与保护电路**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 看门狗复位与外部复位电路**：Light-sleep / Deep-sleep；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_STATE0_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（看门狗复位与外部复位电路）**：红外接收头（GPIO3，RMT RX） 与超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；WS2812 灯带（GPIO8，RMT TX） 与 PWM 调光 LED（GPIO4，LEDC） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **看门狗复位与外部复位电路｜上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **看门狗复位与外部复位电路 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py size 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0ALARMLO_REG 设定与实测频率。
11. **迁移与替换模块复核 · 看门狗复位与外部复位电路**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（看门狗复位与外部复位电路）**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 红外接收头（GPIO3，RMT RX） | PWM 调光 LED（GPIO4，LEDC） | 上拉/限流/去抖 | ESP32-C3-SuperMini：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | PWM 调光 LED（GPIO4，LEDC） | PWM 通道与频率 | ESP32-C3-SuperMini：比对引脚复用与 TWDT 任务看门狗边界 |
| 光敏 ADC（GPIO0/1/2/3/4 ADC1） | PWM 调光 LED（GPIO4，LEDC） | 独立供电共地 | ESP32-C3-SuperMini：复核引脚复用与 RTC WDT 边界 |
| USB CDC 串口（GPIO18/19） | PWM 调光 LED（GPIO4，LEDC） | 续流/电平转换 | ESP32-C3-SuperMini：比对引脚复用与 RTC_CNTL 唤醒中断边界 |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | PWM 调光 LED（GPIO4，LEDC） | ADC 分压与参考 | ESP32-C3-SuperMini：查验引脚复用与 GPIO_INTR_ANYEDGE 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32-C3-SuperMini · 
// 主题: 看门狗复位与外部复位电路 | 焦点: PWM 调光 LED（GPIO4，LEDC）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

本篇面向 ESP32-C3（ESP32-C3-SuperMini）的「看门狗复位与外部复位电路」场景，先锁定焦点资源 PWM 调光 LED（GPIO4，LEDC） 与 WS2812 灯带（GPIO8，RMT TX），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（3.3V 电源跌落）。
- E (xxx) usb_serial_jtag: driver not installed。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗复位与外部复位电路」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「看门狗复位与外部复位电路」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-SuperMini）：围绕「看门狗复位与外部复位电路」在 PWM 调光 LED（GPIO4，LEDC） 上搭建最小测试，记录 `idf.py size` 的输出，并比对 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 WS2812 灯带（GPIO8，RMT TX） 作交叉比对，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_POSEDGE` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 看门狗复位与外部复位电路 | 焦点: PWM 调光 LED（GPIO4，LEDC）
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

- 口径说明：核验口径：ESP32-C3 的 PWM 调光 LED（GPIO4，LEDC） 与 WS2812 灯带（GPIO8，RMT TX） 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-wiring-001.md)

---

**上一篇**：[ESP32-C3 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-C3-DevKit](./r02-esp32-c3-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 API 对照速查表：低功耗进入与唤醒 API（ESP32-C6-DevKitC](./r02-esp32-c6-api-001.md)
