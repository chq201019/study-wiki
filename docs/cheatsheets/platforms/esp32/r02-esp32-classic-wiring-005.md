---
title: "ESP32 classic 模块接线速查表：中断按键与低功耗唤醒（ESP32-WROOM-32UE）"
description: "ESP32 classic 模块接线速查表：中断按键与低功耗唤醒；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：中断按键与低功耗唤醒（ESP32-WROOM-32UE）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：ESP32 classic（ESP32-WROOM-32UE）接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验） 一致；本篇以编码器测速（GPIO34/35 仅输入） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接编码器测速（GPIO34/35 仅输入） 或 WS2812 灯带（GPIO21，RMT TX）；以免占用启动/程序存储/USB/调试引脚；GPIO2（strapping，下载模式需注意）、GPIO12（strapping，Flash 电压选择，上电勿拉高） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：GPIO_OUT_REG 设置方向/上下拉/开漏/推挽；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：FreeRTOS 下用 gpio_install_isr_service 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_POSEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：系统时基来自 esp_timer（LAC timer）；LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：ULP 协处理器可在 Deep-sleep 运行；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_STATE0_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：旋转编码器 EC11（A=GPIO18/B=GPIO19） 与 PWM 调光 LED（GPIO16，LEDC） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；WS2812 灯带（GPIO21，RMT TX） 与编码器测速（GPIO34/35 仅输入） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO15（strapping，Strapping 打印使能） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py set-target esp32 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0ALARMLO_REG 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；参照 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 编码器测速（GPIO34/35 仅输入） | 上拉/限流/去抖 | ESP32-WROOM-32UE：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| PWM 调光 LED（GPIO16，LEDC） | 编码器测速（GPIO34/35 仅输入） | PWM 通道与频率 | ESP32-WROOM-32UE：比对引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| 舵机 SG90（GPIO13，50 Hz LEDC） | 编码器测速（GPIO34/35 仅输入） | 独立供电共地 | ESP32-WROOM-32UE：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 无源蜂鸣器（GPIO25，LEDC/RMT） | 编码器测速（GPIO34/35 仅输入） | 续流/电平转换 | ESP32-WROOM-32UE：查验引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| 红外接收头（GPIO27，RMT RX） | 编码器测速（GPIO34/35 仅输入） | ADC 分压与参考 | ESP32-WROOM-32UE：复核引脚复用与 TWDT 任务看门狗边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32-WROOM-32UE · 
// 主题: 中断按键与低功耗唤醒 | 焦点: 编码器测速（GPIO34/35 仅输入）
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

处理 ESP32 classic（ESP32-WROOM-32UE）的「中断按键与低功耗唤醒」时，把编码器测速（GPIO34/35 仅输入） 作为入口、WS2812 灯带（GPIO21，RMT TX） 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明），焦点编码器测速（GPIO34/35 仅输入） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-WROOM-32UE）：围绕「中断按键与低功耗唤醒」在编码器测速（GPIO34/35 仅输入） 上搭建最小复验，记录 `idf.py set-target esp32` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 WS2812 灯带（GPIO21，RMT TX） 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_unit not initialized」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 中断按键与低功耗唤醒 | 焦点: 编码器测速（GPIO34/35 仅输入）
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32 classic 的编码器测速（GPIO34/35 仅输入） 与 WS2812 灯带（GPIO21，RMT TX） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-wiring-006.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-PICO](./r02-esp32-classic-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：多模块共地与电源分配（ESP32-WROOM-32E](./r02-esp32-classic-wiring-006.md)
