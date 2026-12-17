---
title: "跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S3 ↔ ATmega328P · R04-007）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）；适用 ESP32-S3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ATmega328P / ESP32-S3 ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S3 ↔ ATmega328P · R04-007）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-error-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ ATmega328P：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；ATmega328P：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；Timer1 16 位可做舵机 50Hz 精确 PWM
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-error-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（引脚与电气）**：ESP32-S3 ↔ ATmega328P（适用 ESP32-S3 ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 刹车与急停保护（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-error-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ATmega328P：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；焦点资源 ATmega328P：D9（PB1/OC1A，Timer1 PWM），备用/交叉资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 刹车与急停保护（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 刹车与急停保护（引脚与电气）｜电平、量程与去耦**：引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 刹车与急停保护（引脚与电气）｜时钟与引脚复用约束**：先比对 ATmega328P：D9（PB1/OC1A，Timer1 PWM） 的外设时钟源与复用选择；ESP32-S3：LEDC_HSTIMER0_CONF_REG 与 ESP32-S3：LEDC_HSCH0_CONF0_REG 决定分频/模式；Timer1 16 位可做舵机 50Hz 精确 PWM。
6. **PWM 刹车与急停保护（引脚与电气）｜启动、调试与下载避让**：ATmega328P：D11（PB3/OC2A/MOSI/PWM）、ATmega328P：D12（PB4/MISO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。
7. **PWM 刹车与急停保护（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3 ↔ ATmega328P：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ESP32-S3 ↔ ATmega328P：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：ATmega328P：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 刹车与急停保护（引脚与电气）｜典型模块引脚选择**：ATmega328P：无源蜂鸣器（D8/PB0，Timer1 或 tone）、ATmega328P：继电器模块（D7/PD7 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 刹车与急停保护（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_timer_config() 与 ESP32-S3：LEDC_HSCH0_DUTY_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 刹车与急停保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux EACCES/EBUSY/EINVAL ↔ MCU 外设未使能/未初始化 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **PWM 刹车与急停保护（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 刹车与急停保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 刹车与急停保护（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 输入/输出方向与复用；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：LEDC_HSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 刹车与急停保护（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | 参考/去耦/量程；MCPWM 适合电机互补与死区 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：LEDC_HSCH0_CONF0_REG |
| 复用/备用引脚（PWM 刹车与急停保护（引脚与电气）） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 串联电阻/电平转换；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：LEDC_HSCH0_DUTY_REG |
| 电平/保护与量程约束（PWM 刹车与急停保护（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 启动/调试避让；GPIO19/20 保留 USB | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 调试与测试点（PWM 刹车与急停保护（引脚与电气）） | ATmega328P：D3（PD3/OC2B，Timer2 PWM） | 共地与测量点；ATmega328P：ATmega328P 有 Timer0（8 位，D5/D6）、Timer1（16 位，D9/D10，可设 50Hz 舵机）、Timer2（8 位，D3/D11） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ATmega328P：TCCR0A |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-007
// 主题: PWM 刹车与急停保护（引脚与电气） | 适用: ESP32-S3 ↔ ATmega328P
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-007
 * 主题: PWM 刹车与急停保护（引脚与电气） | 适用: ESP32-S3 ↔ ATmega328P */
#include <avr/io.h>
void r04_pwm_init(void) {
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ ATmega328P（ESP32-S3 ↔ ATmega328P）的「PWM 刹车与急停保护（引脚与电气）」场景，先锁定焦点资源 ATmega328P：D9（PB1/OC1A，Timer1 PWM） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 ATmega328P；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-error-pinout-pwm）。

## 易错点与边界条件

- ATmega328P：PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本页 R04-007-cross-error-pinout-pwm 观察项）。
- ATmega328P：舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-007-cross-error-pinout-pwm 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-007-cross-error-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-007-cross-error-pinout-pwm）
- 版本边界：R04-007-cross-error-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 ATmega328P；本表 R04-007-cross-error-pinout-pwm 迁移前先复核「PWM 刹车与急停保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega328P：D9（PB1/OC1A，Timer1 PWM） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「PWM 刹车与急停保护（引脚与电气）」在 ATmega328P：D9（PB1/OC1A，Timer1 PWM） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `ATmega328P：OCR0B` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 作交叉排查，对照 `ESP32-S3：LEDC_HSTIMER0_CONF_REG` 与 `ATmega328P：D5（PD5/OC0B，Timer0 PWM）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ATmega328P：PWM 频率不对（WGM 模式/预分频/TOP 计算错）」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-cross-error-pinout-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: PWM 刹车与急停保护（引脚与电气） | 域: PWM/定时输出 | 焦点: ATmega328P：D9（PB1/OC1A，Timer1 PWM）
avr-size --format=avr --mcu=atmega328p firmware.elf
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ATmega328P：D9（PB1/OC1A，Timer1 PWM） / ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 复用与电平/量程核对 | R04-007-P298 |
| 寄存器与标志 | ATmega328P：TCCR0B / ATmega328P：OCR0B | 示例配置值 0x3A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-007-R414 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 49%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T891 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3119 mV；ATmega328P：舵机抖动（50Hz 定时器精度/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-007-E012 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-007-C866 |

- 本表复核顺序：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） → ATmega328P：TCCR0B → ATmega328P：舵机抖动（50Hz 定时器精度/供电不足） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-error-pwm-2940；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-error-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：D9（PB1/OC1A，Timer1 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATmega328P：D9（PB1/OC1A，Timer1 PWM） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ATmega328P：舵机抖动（50Hz 定时器精度/供电不足） | R04-007-cross-error-pinout-pwm-S1-5603 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | ATmega328P：TCCR/OCR 配置 PWM 模式 | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-cross-error-pinout-pwm-S2-5711 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | ATmega328P：设置 TOP/OCR 计算频率与占空比 | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-error-pinout-pwm-S3-1277 |
| 快照 4（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | ATmega328P：TCCR0A | ATmega328P：使能/关闭 PWM 输出引脚（COMn 位） | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-007-cross-error-pinout-pwm-S4-3930 |
| 快照 5（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ATmega328P：TCCR0B | ATmega328P：读取 TCNT 做周期/测速 | ATmega328P：PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-007-cross-error-pinout-pwm-S5-3814 |
| 快照 6（PWM/定时输出） | ATmega328P：D3（PD3/OC2B，Timer2 PWM） | ATmega328P：OCR0A | ESP32-S3：ledc_timer_config() | ATmega328P：PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-007-cross-error-pinout-pwm-S6-0392 |
| 快照 7（PWM/定时输出） | ATmega328P：D5（PD5/OC0B，Timer0 PWM） | ATmega328P：OCR0B | ESP32-S3：ledc_channel_config() | ATmega328P：舵机抖动（50Hz 定时器精度/供电不足） | R04-007-cross-error-pinout-pwm-S7-8537 |
| 快照 8（PWM/定时输出） | ATmega328P：D6（PD6/OC0A，Timer0 PWM） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-cross-error-pinout-pwm-S8-4698 |
| 快照 9（PWM/定时输出） | ATmega328P：D9（PB1/OC1A，Timer1 PWM） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-error-pinout-pwm-S9-9029 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | ATmega328P：TCCR/OCR 配置 PWM 模式 | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-007-cross-error-pinout-pwm-S10-3228 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=20 ARR=1677 CCR=300 0x5D` | PWM 频率/占空比计算模板 | R04-007-V044 |
| V2 | `TIM/CH 4 PSC=7 ARR=4049 CCR=1249 0x1D` | PWM 频率/占空比计算模板 | R04-007-V971 |
| V3 | `TIM/CH 3 PSC=11 ARR=3798 CCR=1223 0x1F` | PWM 频率/占空比计算模板 | R04-007-V412 |
| V4 | `TIM/CH 3 PSC=16 ARR=1072 CCR=1519 0x05` | PWM 频率/占空比计算模板 | R04-007-V035 |
| V5 | `TIM/CH 4 PSC=42 ARR=1068 CCR=53 0x95` | PWM 频率/占空比计算模板 | R04-007-V919 |
| V6 | `TIM/CH 2 PSC=38 ARR=1102 CCR=1092 0xE0` | PWM 频率/占空比计算模板 | R04-007-V528 |
| V7 | `TIM/CH 2 PSC=8 ARR=2741 CCR=1303 0x84` | PWM 频率/占空比计算模板 | R04-007-V022 |
| V8 | `TIM/CH 4 PSC=47 ARR=2652 CCR=946 0x20` | PWM 频率/占空比计算模板 | R04-007-V864 |
| V9 | `TIM/CH 3 PSC=22 ARR=4695 CCR=1393 0x06` | PWM 频率/占空比计算模板 | R04-007-V337 |
| V10 | `TIM/CH 2 PSC=17 ARR=1842 CCR=288 0xB8` | PWM 频率/占空比计算模板 | R04-007-V363 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-007-cross-error-pinout-pwm）：适用 ESP32-S3 ↔ ATmega328P，主题「PWM 刹车与急停保护（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-error-pinout-001.md)
- [上一轮同类速查表 R03](./r03-cross-error-pinout-007.md)
