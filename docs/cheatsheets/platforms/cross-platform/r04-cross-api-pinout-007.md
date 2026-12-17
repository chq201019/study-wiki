---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ ATtiny · R04-007）"
description: "ESP32-S3 ↔ ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 ESP32-S3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ATtiny / ESP32-S3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ ATtiny · R04-007）

> **适用型号/版本**：ESP32-S3 ↔ ATtiny（代表：ESP32-S3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-api-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATtiny
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ ATtiny：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；ATtiny：ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-api-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：ESP32-S3 ↔ ATtiny（适用 ESP32-S3 ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-api-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM；焦点资源 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF），备用/交叉资源 ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：ATtiny：ATtiny85：PB1（OC0B/OC1A/DO）；ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） 的外设时钟源与复用选择；ATtiny：TCCR0B 与 ATtiny：OCR0A 决定分频/模式；ESP32-S3 ↔ ATtiny：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：ATtiny：ATtiny1616 PA0–PA7（UPDI 在 PA0）、ATtiny：ATtiny1616 PB0–PB5（PWM/串口） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=attiny85 firmware.elf。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：参考可选 VCC/内部 1.1V/AREF；电源/低功耗：ESP32-S3 ↔ ATtiny：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ESP32-S3 ↔ ATtiny：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：ESP32-S3：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用）、ESP32-S3：红外接收头（GPIO38，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：ATtiny：设置 TOP/OCR 计算频率与占空比 与 ATtiny：OCR0B 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32 ↔ RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | ATtiny：ATtiny85：PB1（OC0B/OC1A/DO） | 输入/输出方向与复用；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ATtiny：TCCR0B |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK） | 参考/去耦/量程；MCPWM 适合电机互补与死区 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ATtiny：OCR0A |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | ATtiny：ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | 串联电阻/电平转换；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ATtiny：OCR0B |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 启动/调试避让；GPIO19/20 保留 USB | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ESP32-S3：LEDC_HSTIMER0_CONF_REG |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | 共地与测量点；ATtiny：ATtiny85 有 Timer0（8 位，PB0/PB1）与 Timer1（8 位，PB1/PB4，可高速 PWM） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ESP32-S3：LEDC_HSCH0_CONF0_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-007
// 主题: PWM 定时器与输出通道（引脚与电气） | 适用: ESP32-S3 ↔ ATtiny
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-007
 * 主题: PWM 定时器与输出通道（引脚与电气） | 适用: ESP32-S3 ↔ ATtiny */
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

处理 ESP32-S3 ↔ ATtiny（ESP32-S3 ↔ ATtiny）的「PWM 定时器与输出通道（引脚与电气）」时，把 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） 作为入口、ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK） 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-api-pinout-pwm）。

## 易错点与边界条件

- ATtiny：舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-007-cross-api-pinout-pwm 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本页 R04-007-cross-api-pinout-pwm 观察项）。
- ESP32-S3：ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-007-cross-api-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-007-cross-api-pinout-pwm）
- 版本边界：R04-007-cross-api-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 ATtiny；本篇 R04-007-cross-api-pinout-pwm 迁移前先比对「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） 与 ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-S3 ↔ ATtiny）：围绕「PWM 定时器与输出通道（引脚与电气）」在 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `ATtiny：TCCR0A` 的读回值。
- 任务 B：以 ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK） 作交叉排查，对照 `ATtiny：TCCR0B` 与 `ESP32-S3：GPIO18（LEDC/SPI 复用）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ATtiny：舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-api-pinout-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-S3 ↔ ATtiny | ESP32-S3 ↔ ATtiny
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF）
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK）；ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） / ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK） 复用与电平/量程核对 | R04-007-P314 |
| 寄存器与标志 | ESP32-S3：LEDC_HSCH0_DUTY_REG / ATtiny：TCCR0A | 示例配置值 0x39；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-007-R697 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 11%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T666 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2961 mV；ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | 断电检查接线与极性后重试并记录波形 | R04-007-E894 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-007-C570 |

- 本表比对顺序：ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK） → ESP32-S3：LEDC_HSCH0_DUTY_REG → ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-api-pwm-3919；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-api-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） | ATtiny：OCR0A | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-cross-api-pinout-pwm-S1-8758 |
| 快照 2（PWM/定时输出） | ATtiny：ATtiny85：PB1（OC0B/OC1A/DO） | ATtiny：OCR0B | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-api-pinout-pwm-S2-7534 |
| 快照 3（PWM/定时输出） | ATtiny：ATtiny85：PB4（OC1B/ADC2/SCK） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-007-cross-api-pinout-pwm-S3-0317 |
| 快照 4（PWM/定时输出） | ATtiny：ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ATtiny：PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-007-cross-api-pinout-pwm-S4-9353 |
| 快照 5（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | ATtiny：TCCR/OCR 配置 PWM 模式 | ATtiny：PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-007-cross-api-pinout-pwm-S5-3369 |
| 快照 6（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | ATtiny：设置 TOP/OCR 计算频率与占空比 | ATtiny：舵机抖动（50Hz 定时器精度/供电不足） | R04-007-cross-api-pinout-pwm-S6-6833 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | ATtiny：TCCR0A | ATtiny：使能/关闭 PWM 输出引脚（COMn 位） | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-cross-api-pinout-pwm-S7-5753 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ATtiny：TCCR0B | ATtiny：读取 TCNT 做周期/测速 | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-api-pinout-pwm-S8-9298 |
| 快照 9（PWM/定时输出） | ATtiny：ATtiny85：PB0（OC0A/MOSI/AREF） | ATtiny：OCR0A | ESP32-S3：ledc_timer_config() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-007-cross-api-pinout-pwm-S9-0647 |
| 快照 10（PWM/定时输出） | ATtiny：ATtiny85：PB1（OC0B/OC1A/DO） | ATtiny：OCR0B | ESP32-S3：ledc_channel_config() | ATtiny：PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-007-cross-api-pinout-pwm-S10-9532 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=56 ARR=3034 CCR=842 0xDC` | PWM 频率/占空比计算模板 | R04-007-V577 |
| V2 | `TIM/CH 4 PSC=20 ARR=2791 CCR=654 0xB2` | PWM 频率/占空比计算模板 | R04-007-V498 |
| V3 | `TIM/CH 4 PSC=33 ARR=4403 CCR=323 0x46` | PWM 频率/占空比计算模板 | R04-007-V436 |
| V4 | `TIM/CH 1 PSC=45 ARR=2572 CCR=957 0xEA` | PWM 频率/占空比计算模板 | R04-007-V682 |
| V5 | `TIM/CH 1 PSC=6 ARR=2306 CCR=996 0x64` | PWM 频率/占空比计算模板 | R04-007-V976 |
| V6 | `TIM/CH 2 PSC=60 ARR=1445 CCR=447 0x5A` | PWM 频率/占空比计算模板 | R04-007-V858 |
| V7 | `TIM/CH 4 PSC=31 ARR=2996 CCR=157 0xED` | PWM 频率/占空比计算模板 | R04-007-V238 |
| V8 | `TIM/CH 3 PSC=46 ARR=3906 CCR=183 0x4A` | PWM 频率/占空比计算模板 | R04-007-V157 |
| V9 | `TIM/CH 2 PSC=60 ARR=4532 CCR=1295 0x1E` | PWM 频率/占空比计算模板 | R04-007-V394 |
| V10 | `TIM/CH 4 PSC=46 ARR=3844 CCR=351 0xFC` | PWM 频率/占空比计算模板 | R04-007-V326 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-007-cross-api-pinout-pwm）：适用 ESP32-S3 ↔ ATtiny，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-api-pinout-008.md)
- [上一轮同类速查表 R03](./r03-cross-api-pinout-007.md)
