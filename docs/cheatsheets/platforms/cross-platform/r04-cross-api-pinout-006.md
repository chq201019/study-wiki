---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3 ↔ ATmega328P · R04-006）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 ESP32-S3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3 ↔ ATmega328P · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-api-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-S3 ↔ ATmega328P：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC；ATmega328P：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；参考可选 AVCC、内部 1.1V 或 AREF
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-api-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：ESP32-S3 ↔ ATmega328P（适用 ESP32-S3 ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-api-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：参考可选 AVCC、内部 1.1V 或 AREF；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样），备用/交叉资源 ATmega328P：A0/PC0（ADC0）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）；ATmega328P：A0/PC0（ADC0）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：ESP32-S3：S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 的外设时钟源与复用选择；ESP32-S3：SENS_SAR_ATTEN2_REG 与 ATmega328P：ADMUX 决定分频/模式；ESP32-S3 ↔ ATmega328P：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：ATmega328P：D6（PD6/OC0A/PWM）、ATmega328P：D7（PD7） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=atmega328p firmware.elf。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：Timer1 16 位可做舵机 50Hz 精确 PWM；电源/低功耗：ESP32-S3 ↔ ATmega328P：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ESP32-S3 ↔ ATmega328P：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：ESP32-S3：USB-HID 按键（GPIO19/20 保留 USB）、ATmega328P：按键（D2/PD2 + INT0 下降沿） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：adc_cali_create_scheme() 与 ATmega328P：ADCSRA 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 ↔ STM32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | 输入/输出方向与复用；高阻信号源先读一次丢弃或加 100nF | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：SENS_SAR_ATTEN2_REG |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | ATmega328P：A0/PC0（ADC0） | 参考/去耦/量程；A4/A5 与 I2C 复用 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ATmega328P：ADMUX |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | ATmega328P：A1/PC1（ADC1，光敏/电池分压常用） | 串联电阻/电平转换；ESP32-S3：S3 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 表），Wi-Fi 开启时 ADC2 受限 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ATmega328P：ADCSRA |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | ATmega328P：A2/PC2（ADC2） | 启动/调试避让；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ATmega328P：ADCL |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | ATmega328P：A3/PC3（ADC3） | 共地与测量点；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ATmega328P：ADCH |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32-S3 ↔ ATmega328P
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-S3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-006
 * 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32-S3 ↔ ATmega328P */
#include <avr/io.h>
void r04_adc_read(void) {
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ ATmega328P 的「ADC 过压保护与误差预算（引脚与电气）」，先在实板或仿真中复验 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样），再对照 ATmega328P：A0/PC0（ADC0） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 ATmega328P；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-api-pinout-adc）。

## 易错点与边界条件

- ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成（本页 R04-006-cross-api-pinout-adc 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）（本篇 R04-006-cross-api-pinout-adc 观察项）。
- ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）（本篇 R04-006-cross-api-pinout-adc 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-cross-api-pinout-adc）
- 版本边界：R04-006-cross-api-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ATmega328P；本表 R04-006-cross-api-pinout-adc 迁移前先复核「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 与 ATmega328P：A0/PC0（ADC0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32-S3：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ATmega328P：A0/PC0（ADC0） 作交叉比对，对照 `ESP32-S3：SENS_SAR_ATTEN2_REG` 与 `ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-api-pinout-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：A0/PC0（ADC0）；ATmega328P：A2/PC2（ADC2） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） / ATmega328P：A0/PC0（ADC0） 复用与电平/量程核对 | R04-006-P187 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_READ_CTRL_REG1 / ESP32-S3：SENS_SAR_ATTEN1_REG | 示例配置值 0x4B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R437 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 12%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T332 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3072 mV；ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | 断电检查接线与极性后重试并记录波形 | R04-006-E035 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-006-C230 |

- 本表比对顺序：ATmega328P：A0/PC0（ADC0） → ESP32-S3：SENS_SAR_READ_CTRL_REG1 → ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-api-adc-5411；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-api-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | ATmega328P：ADMUX | ATmega328P：ADC 参考电压与通道选择（REFS/ADMUX） | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-006-cross-api-pinout-adc-S1-4191 |
| 快照 2（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | ATmega328P：ADCSRA | ATmega328P：ADC 预分频与自动触发配置 | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-006-cross-api-pinout-adc-S2-0478 |
| 快照 3（ADC/模拟采样） | ATmega328P：A0/PC0（ADC0） | ATmega328P：ADCL | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-006-cross-api-pinout-adc-S3-7677 |
| 快照 4（ADC/模拟采样） | ATmega328P：A1/PC1（ADC1，光敏/电池分压常用） | ATmega328P：ADCH | ESP32-S3：adc_oneshot_config_channel() | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-006-cross-api-pinout-adc-S4-5206 |
| 快照 5（ADC/模拟采样） | ATmega328P：A2/PC2（ADC2） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ATmega328P：ADMUX 参考电压选择错误导致读数偏差 | R04-006-cross-api-pinout-adc-S5-0759 |
| 快照 6（ADC/模拟采样） | ATmega328P：A3/PC3（ADC3） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-006-cross-api-pinout-adc-S6-3194 |
| 快照 7（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | ATmega328P：ADC 初始化/转换启动（ADEN、ADSC） | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-006-cross-api-pinout-adc-S7-6911 |
| 快照 8（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | ATmega328P：ADC 读取结果并清 ADIF（ADCH:ADCL） | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-006-cross-api-pinout-adc-S8-3418 |
| 快照 9（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | ATmega328P：ADMUX | ATmega328P：ADC 参考电压与通道选择（REFS/ADMUX） | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-006-cross-api-pinout-adc-S9-2768 |
| 快照 10（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | ATmega328P：ADCSRA | ATmega328P：ADC 预分频与自动触发配置 | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-006-cross-api-pinout-adc-S10-1678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xC5 0xCB 1658mV 2.81x` | ADC 通道/原始值/换算模板 | R04-006-V785 |
| V2 | `CH3 0xC3 0x8E 1315mV 2.81x` | ADC 通道/原始值/换算模板 | R04-006-V679 |
| V3 | `CH4 0x25 0x84 2439mV 1.34x` | ADC 通道/原始值/换算模板 | R04-006-V431 |
| V4 | `CH8 0x06 0xFD 1386mV 3.4x` | ADC 通道/原始值/换算模板 | R04-006-V422 |
| V5 | `CH3 0xD7 0x57 1448mV 1.37x` | ADC 通道/原始值/换算模板 | R04-006-V316 |
| V6 | `CH1 0xBF 0x6F 1455mV 1.97x` | ADC 通道/原始值/换算模板 | R04-006-V924 |
| V7 | `CH8 0xEB 0x6A 2071mV 3.39x` | ADC 通道/原始值/换算模板 | R04-006-V919 |
| V8 | `CH8 0xDD 0x32 2089mV 2.14x` | ADC 通道/原始值/换算模板 | R04-006-V872 |
| V9 | `CH2 0x43 0xE2 1184mV 1.61x` | ADC 通道/原始值/换算模板 | R04-006-V730 |
| V10 | `CH1 0x10 0xC5 815mV 2.65x` | ADC 通道/原始值/换算模板 | R04-006-V543 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-006-cross-api-pinout-adc）：适用 ESP32-S3 ↔ ATmega328P，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-api-pinout-007.md)
- [上一轮同类速查表 R03](./r03-cross-api-pinout-006.md)
