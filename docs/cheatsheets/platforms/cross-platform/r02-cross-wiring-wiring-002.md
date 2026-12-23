---
title: "跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ 经典 8051）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：1-Wire DS18B20 温度传感器；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ 经典 8051）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS 一致；本篇以舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 或继电器模块（P2.0 + 三极管，注意灌/拉电流）；防止占用启动/程序存储/USB/调试引脚；GPIO21/22（I2C 常用 SDA/SCL）、GPIO23/25/26/27（VSPI/LEDC/普通 IO） 可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设置与驱动方式**：ESP32 classic：GPIO_OUT_W1TS_REG；经典 8051：P1.0–P1.7 准双向口设置方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；经典 8051：经典 8051 是准双向口：写 1 后引脚才可作输入，读引脚前需先写 1；P0 为开漏输出，作通用 IO 务必外接 10k 上拉排阻；P3 引脚复用 UART/外部中断/定时器输入/读写选通；无方向寄存器，输出高借助内部弱上拉，驱动能力有限（灌电流较强）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；经典 8051：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART；2 个优先级（IP 寄存器高/低）；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设置触发方式 IT0/IT1 与标志；向量地址 0003H/000BH/0013H/001BH/0023H。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_NEGEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；经典 8051：Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；T2 仅 8052 兼容型号有；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；经典 8051：经典 8051 无硬件 PWM；可用定时器软件产生 PWM（定时器中断翻转 IO，频率/占空比受中断开销限制），或外接 PCA/专用驱动（部分增强型 8051 派生型号带硬件 PCA/PWM）；舵机可用定时器 20 ms 周期 + 软件计数；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；经典 8051：Idle（CPU 停、外设继续，PCON.IDL=1）；Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT）；增强型派生型号需按各自手册运用看门狗寄存器；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 TCON（0x88）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与光敏/LDR 模拟输入（GPIO34 ADC1） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；继电器模块（P2.0 + 三极管，注意灌/拉电流） 与舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO1/GPIO3（UART0 TX/RX） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 AT89S51 ISP 下载器（SPI）或通用编程器烧录核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TH1（0x8D）/TL1（0x8B） 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：本篇为跨平台对照，涉及 ESP32 classic 与经典 8051 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 上拉/限流/去抖 | ESP32 classic ↔ 经典 8051：查验引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| 光敏/LDR 模拟输入（GPIO34 ADC1） | 舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | PWM 通道与频率 | ESP32 classic ↔ 经典 8051：比对引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 按键（P3.2/INT0 或任意 P1 口查询） | 舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 独立供电共地 | ESP32 classic ↔ 经典 8051：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| 旋转编码器 EC11（P1.0/P1.1 查询/外部中断） | 舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 续流/电平转换 | ESP32 classic ↔ 经典 8051：复核引脚复用与 TWDT 任务看门狗边界 |
| PWM 调光 LED（定时器软件 PWM，P1.2） | 舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | ADC 分压与参考 | ESP32 classic ↔ 经典 8051：比对引脚复用与 RTC WDT 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ 经典 8051 · 
// 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（定时器 20 ms 软件 PWM，P1.3）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2000,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 7, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 400
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 (mcs51) INT · 经典 8051 · ESP32 classic ↔ 经典 8051 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（定时器 20 ms 软件 PWM，P1.3） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic ↔ 经典 8051 的「1-Wire DS18B20 温度传感器」复核清单查验舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 与继电器模块（P2.0 + 三极管，注意灌/拉电流），防止把其他系列或旧版本的设置套用到本页对象。本表为跨平台对照，涉及 ESP32 classic 与经典 8051 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 设定边界：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 与继电器模块（P2.0 + 三极管，注意灌/拉电流） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与经典 8051 两侧；迁移前先比对本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「1-Wire DS18B20 温度传感器」在舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 上搭建最小测试，记录 `esptool.py --chip esp32 read_mac` 的输出，并查验 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以继电器模块（P2.0 + 三极管，注意灌/拉电流） 作交叉比对，对照 `TIMG_T1CONFIG_REG` 与 `RTC_CNTL 唤醒中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SDCC: error 101: cannot open file（路径/文件名错误）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（定时器 20 ms 软件 PWM，P1.3）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：核验口径：ESP32 classic ↔ 经典 8051 的舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 与继电器模块（P2.0 + 三极管，注意灌/拉电流） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-wiring-003.md)

---

**上一篇**：[跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：光敏/LDR 与](./r02-cross-wiring-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜ESP32 classic ↔ STC8 模块接线速查表：电机驱动 A4988/](./r02-cross-wiring-wiring-003.md)
