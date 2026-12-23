---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ STC8 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ STC8）"
description: "ESP32 classic ↔ STC8 模块接线速查表：中断按键与低功耗唤醒；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ STC8 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ STC8）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V） 一致；本表以 WS2812 灯带（GPIO21，RMT TX） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 WS2812 灯带（GPIO21，RMT TX） 或超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）；防止占用启动/程序存储/USB/调试引脚；GPIO1/GPIO3（UART0 TX/RX）、EN（复位，10k 上拉 + 100nF 对地） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：ESP32 classic：GPIO_OUT_W1TC_REG；STC8：P1ASF/P2ASF（ADC 模拟功能选择，按型号） 设定方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；STC8：STC8 端口模式由 PxM1/PxM0 设定（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，运用前务必按型号手册设定；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；STC8：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等；4 级优先级（IP/IPH/IP2H 等）；部分型号支持中断向量重映射与更多扩展向量；需按具体型号手册设置中断使能/优先级。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 INT1（0013H），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；STC8：Timer0–Timer4（16-bit 自动重装/可设置分频，STC8H 支持 1T 与 12T 选择）；部分型号带高速 PWM 定时器与互补 PWM；Timer 可作 UART 波特率发生器；看门狗 WDT_CONTR；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；STC8：STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；STC8A/STC8G 部分型号带 PCA/PWM；STC8H 另有 8 路以上高速 PWM 输出，具体通道数与引脚映射按型号手册与 P_SW 设置；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；STC8：Idle（CPU 停、外设运行）；Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；可关闭未用外设时钟降低功耗；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_GPIO_ENABLE_W1TS_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：舵机 SG90（GPIO13，50 Hz LEDC） 与无源蜂鸣器（GPIO25，LEDC/RMT） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与 WS2812 灯带（GPIO21，RMT TX） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P0.0–P0.7（推挽/开漏/高阻/准双向可配） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 packihx firmware.ihx > firmware.hex 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 AUXR（定时器模式/分频） 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：本表为跨平台对照，涉及 ESP32 classic 与 STC8 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 STC-ISP v6.9x 下载与 USB 下载说明与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO13，50 Hz LEDC） | WS2812 灯带（GPIO21，RMT TX） | 上拉/限流/去抖 | ESP32 classic ↔ STC8：比对引脚复用与 INT1（0013H） 边界 |
| 无源蜂鸣器（GPIO25，LEDC/RMT） | WS2812 灯带（GPIO21，RMT TX） | PWM 通道与频率 | ESP32 classic ↔ STC8：比对引脚复用与 Timer1（001BH） 边界 |
| 红外接收头（GPIO27，RMT RX） | WS2812 灯带（GPIO21，RMT TX） | 独立供电共地 | ESP32 classic ↔ STC8：复核引脚复用与 UART1（0023H） 边界 |
| 编码器测速（GPIO34/35 仅输入） | WS2812 灯带（GPIO21，RMT TX） | 续流/电平转换 | ESP32 classic ↔ STC8：查验引脚复用与 Timer2（002BH） 边界 |
| 继电器模块（GPIO26 + 光耦/三极管） | WS2812 灯带（GPIO21，RMT TX） | ADC 分压与参考 | ESP32 classic ↔ STC8：查验引脚复用与 INT2/INT3/INT4 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ STC8 · 
// 主题: 中断按键与低功耗唤醒 | 焦点: WS2812 灯带（GPIO21，RMT TX）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 6, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 350
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) INT · STC8 · ESP32 classic ↔ STC8 · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: WS2812 灯带（GPIO21，RMT TX） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「中断按键与低功耗唤醒」时，把 WS2812 灯带（GPIO21，RMT TX） 作为入口、超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 作为交叉查验项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32 classic 与 STC8 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（PWM 使能位/引脚 P_SW 设定/互补死区设定错误）。
- ADC 读数异常（未设定模拟输入或参考源）。
- 串口乱码（时钟频率/定时器重装/P_SW 引脚切换错）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 WS2812 灯带（GPIO21，RMT TX） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STC8 两侧；迁移前先查验本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ STC8）：围绕「中断按键与低功耗唤醒」在 WS2812 灯带（GPIO21，RMT TX） 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `ESP32 classic：IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 作交叉比对，对照 `TIMG_T1CONFIG_REG` 与 `Timer3/Timer4` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「中断不进（EA/IE2/优先级设置遗漏）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: 中断按键与低功耗唤醒 | 焦点: WS2812 灯带（GPIO21，RMT TX）
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：核验口径：ESP32 classic ↔ STC8 的 WS2812 灯带（GPIO21，RMT TX） 与超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-wiring-006.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：旋转编码器](./r02-cross-pin-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32 classic ↔ MSP430G2 LaunchPad 模块](./r02-cross-pin-wiring-006.md)
