---
title: "跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：板载 LED 与按键引脚（ESP32-S3 ↔ STC8）"
description: "ESP32-S3 ↔ STC8 引脚映射速查表：板载 LED 与按键引脚；适用 ESP32-S3 ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STC8 / ESP32-S3 ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：板载 LED 与按键引脚（ESP32-S3 ↔ STC8）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：ESP32-S3 ↔ STC8 适用 ESP32-S3 ↔ STC8；Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；STC8：P0、P1、P2、P3、P4、P5（按封装最多 6 组端口，约 38–62 GPIO）；每组可独立设置准双向/推挽/高阻/开漏；部分引脚支持模拟/触摸/ADC；P3.0/P3.1 为 UART1 下载口，P3.0/P3.1 也可作 USB D-/D+（STC8H8K64U 支持 USB 下载）。本表聚焦「板载 LED 与按键引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：ESP32-S3：GPIO_OUT_REG；STC8：P1ASF/P2ASF（ADC 模拟功能选择，按型号）、ESP32-S3：GPIO_OUT_W1TS_REG；STC8：AUXR/AUXR2（定时器/串口/时钟模式） 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；STC8：STC8 端口模式由 PxM1/PxM0 设定（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，运用前务必按型号手册设定；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）。本篇焦点资源为 P3.2/INT0，需与 P3.4/T0 一并查验是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设定中断亲和性；STC8：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等；4 级优先级（IP/IPH/IP2H 等）；部分型号支持中断向量重映射与更多扩展向量；需按具体型号手册设定中断使能/优先级；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；STC8：Timer0–Timer4（16-bit 自动重装/可设定分频，STC8H 支持 1T 与 12T 选择）；部分型号带高速 PWM 定时器与互补 PWM；Timer 可作 UART 波特率发生器；看门狗 WDT_CONTR；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；STC8：STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；STC8A/STC8G 部分型号带 PCA/PWM；STC8H 另有 8 路以上高速 PWM 输出，具体通道数与引脚映射按型号手册与 P_SW 设定。常用向量/通道参考 TWDT 任务看门狗、RTC WDT，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；重点引脚（含复位/启动相关）P3.5/T1、P3.6/INT2/PWM（按型号）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设定前排查 P3.2/INT0 的输入阈值/输出电流/上下拉设定；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；STC8：STC8 端口模式由 PxM1/PxM0 设定（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，使用前务必按型号手册设定；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 esptool.py --chip esp32s3 read_mac；P3.7/INT3/PWM（按型号） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：P3.2/INT0 —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P3.4/T0 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、超声波 HC-SR04（TRIG=5，ECHO=6 分压）、USB-HID 按键（GPIO19/20 保留 USB） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V） 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；STC8：Idle（CPU 停、外设运行）；Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；可关闭未用外设时钟降低功耗；低功耗唤醒引脚需来自 STC8H 低功耗/唤醒设定（按手册） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ESP32 ↔ STM32、STM32 ↔ RP2040）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用排查**：本表为跨平台对照，涉及 ESP32-S3 与 STC8 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；基于 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | P3.3/INT1 | 焦点 P3.2/INT0 | 按本表 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32-S3 ↔ STC8） |
| PWM/定时器输出（板载 LED 与按键引脚） | P3.4/T0 | 焦点 P3.2/INT0 | 按本表 Pin Definitions 比对复用/电平；P3.6/INT2/PWM（按型号）（ESP32-S3 ↔ STC8） |
| 复用通信（板载 LED 与按键引脚） | P3.5/T1 | 焦点 P3.2/INT0 | 按本表 Pin Definitions 比对复用/电平；LP_GPIO 唤醒中断（ESP32-S3 ↔ STC8） |
| 电源/复位（板载 LED 与按键引脚） | P3.6/INT2/PWM（按型号） | 焦点 P3.2/INT0 | 按本表 Pin Definitions 查验复用/电平；P4.0–P4.7（按封装）（ESP32-S3 ↔ STC8） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | P3.7/INT3/PWM（按型号） | 焦点 P3.2/INT0 | 按本表 Pin Definitions 复核复用/电平；Timer0（000BH）（ESP32-S3 ↔ STC8） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3 ↔ STC8 · 
// 主题: 板载 LED 与按键引脚 | 焦点: P3.2/INT0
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

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) UART · STC8 · ESP32-S3 ↔ STC8 · 
 * 主题: 板载 LED 与按键引脚 | 焦点: P3.2/INT0 */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ STC8（ESP32-S3 ↔ STC8）的「板载 LED 与按键引脚」时，把 P3.2/INT0 作为入口、P3.4/T0 作为交叉排查项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32-S3 与 STC8 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gptimer: gptimer_new_timer: no free timer。
- E (xxx) task_wdt: Task watchdog got triggered。
- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 P3.2/INT0 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STC8 两侧；迁移前先查验本篇「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ STC8）：围绕「板载 LED 与按键引脚」在 P3.2/INT0 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以 P3.4/T0 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `INT1（0013H）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC 读数异常（未设置模拟输入或参考源）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: 板载 LED 与按键引脚 | 焦点: P3.2/INT0
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点 P3.2/INT0；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-pinout-001.md)

---

**上一篇**：[跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：I2C/SPI/UA](./r02-cross-api-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到](./r02-cross-api-porting-001.md)
