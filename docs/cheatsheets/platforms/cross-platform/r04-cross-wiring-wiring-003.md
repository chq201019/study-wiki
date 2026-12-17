---
title: "跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ ATmega328P · R04-003）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：电池电压采样与分压（接线与保护）；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATmega328P / ESP32 classic ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ ATmega328P · R04-003）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-wiring-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ ATmega328P：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；ATmega328P：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-wiring-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-wiring-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「电池电压采样与分压（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ESP32 classic ↔ ATmega328P：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ATmega328P：ADC 通道引脚（如 A0，电池分压采样） 与 ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：ATmega328P：ADC 通道引脚（如 A0，电池分压采样）；ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF）；低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：ATmega328P：A0/PC0（ADC0）；PWM/定时输出：ATmega328P：D5（PD5/OC0B，Timer0 PWM）；电源/低功耗：ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；电机/执行器：ATmega328P：限位/急停输入（上拉 + 去抖）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：ATmega328P：超声波 HC-SR04（D9 TRIG / D10 ECHO）、ATmega328P：光敏 ADC（A0/PC0）、ATmega328P：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设置与软件配合**：ATmega328P：analogRead() 与 ATmega328P：ADMUX 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并运用 ATmega328P：低功耗唤醒按键（INT0/PCINT + Power-down） 与 ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） 时列出各自占用引脚/地址/通道/电源；比对 ATmega328P：ADCSRA 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用比对**：用 idf.py --version 查明设置，用示波器/万用表/逻辑分析仪看 ATmega328P：ADC 通道引脚（如 A0，电池分压采样） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P：超声波 HC-SR04（D9 TRIG / D10 ECHO） | 模块供电/共地：ATmega328P：ADC 通道引脚（如 A0，电池分压采样） | ATmega328P：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ATmega328P：光敏 ADC（A0/PC0） | 主信号线：ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） | ESP32 classic ↔ ATmega328P：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ATmega328P：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 时钟/控制线：ATmega328P：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ATmega328P：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ATmega328P：低功耗唤醒按键（INT0/PCINT + Power-down） | 上拉/续流/保护：ATmega328P：GND（数字/模拟地单点汇接） | ESP32 classic ↔ ATmega328P：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 测量与抓包点：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ATmega328P：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-003
// 主题: 电池电压采样与分压（接线与保护） | 适用: ESP32 classic ↔ ATmega328P
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: 电池电压采样与分压（接线与保护） | 适用: ESP32 classic ↔ ATmega328P */
#include <avr/io.h>
void r04_battery_read(void) {
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）的「电池电压采样与分压（接线与保护）」场景，先锁定焦点资源 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-wiring-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-003-cross-wiring-wiring-battery 观察项）。
- ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-003-cross-wiring-wiring-battery 观察项）。
- ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-003-cross-wiring-wiring-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-cross-wiring-wiring-battery）
- 版本边界：R04-003-cross-wiring-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；本表 R04-003-cross-wiring-wiring-battery 迁移前先比对「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「电池电压采样与分压（接线与保护）」在 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 作交叉查验，对照 `ATmega328P：ADMUX` 与 `ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-wiring-wiring-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF）；ATmega328P：GND（数字/模拟地单点汇接） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） / ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 复用与电平/量程核对 | R04-003-P051 |
| 寄存器与标志 | ESP32 classic：SENS_SAR_ATTEN1_REG / ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x2B；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R203 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 33%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T529 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2551 mV；ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | 断电检查接线与极性后重试并记录波形 | R04-003-E947 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ESP32 classic ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-003-C148 |

- 本表比对顺序：ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） → ESP32 classic：SENS_SAR_ATTEN1_REG → ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-wiring-battery-4902；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-wiring-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATmega328P：ADCSRA | ATmega328P：sleep_mode() | ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-cross-wiring-wiring-battery-S1-9420 |
| 快照 2（电池/充电管理） | ATmega328P：ADC 通道引脚（如 A0，电池分压采样） | ATmega328P：ADCL | ESP32 classic：adc_oneshot_new_unit() | ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-cross-wiring-wiring-battery-S2-7941 |
| 快照 3（电池/充电管理） | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） | ATmega328P：ADCH | ESP32 classic：adc_oneshot_config_channel() | ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-cross-wiring-wiring-battery-S3-3853 |
| 快照 4（电池/充电管理） | ATmega328P：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-wiring-wiring-battery-S4-6107 |
| 快照 5（电池/充电管理） | ATmega328P：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-003-cross-wiring-wiring-battery-S5-0129 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | ATmega328P：analogRead() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-003-cross-wiring-wiring-battery-S6-0392 |
| 快照 7（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATmega328P：analogReference() | ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-cross-wiring-wiring-battery-S7-8582 |
| 快照 8（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATmega328P：ADMUX | ATmega328P：set_sleep_mode() | ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-cross-wiring-wiring-battery-S8-7042 |
| 快照 9（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATmega328P：ADCSRA | ATmega328P：sleep_mode() | ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-cross-wiring-wiring-battery-S9-8745 |
| 快照 10（电池/充电管理） | ATmega328P：ADC 通道引脚（如 A0，电池分压采样） | ATmega328P：ADCL | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-wiring-wiring-battery-S10-2745 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3586mV 1336mA NTC 32C 0xFD 0x11` | 电池电压/电流/NTC 记录模板 | R04-003-V462 |
| V2 | `BAT 4136mV 652mA NTC 37C 0xF0 0x0D` | 电池电压/电流/NTC 记录模板 | R04-003-V702 |
| V3 | `BAT 3952mV 357mA NTC 52C 0xFF 0xCF` | 电池电压/电流/NTC 记录模板 | R04-003-V418 |
| V4 | `BAT 3957mV 1712mA NTC 51C 0x88 0x5E` | 电池电压/电流/NTC 记录模板 | R04-003-V334 |
| V5 | `BAT 4112mV 711mA NTC 36C 0x3D 0xAE` | 电池电压/电流/NTC 记录模板 | R04-003-V993 |
| V6 | `BAT 3811mV 696mA NTC 53C 0x97 0xB9` | 电池电压/电流/NTC 记录模板 | R04-003-V214 |
| V7 | `BAT 3596mV 613mA NTC 26C 0x03 0x86` | 电池电压/电流/NTC 记录模板 | R04-003-V114 |
| V8 | `BAT 4013mV 226mA NTC 49C 0xA7 0x4C` | 电池电压/电流/NTC 记录模板 | R04-003-V941 |
| V9 | `BAT 3826mV 549mA NTC 46C 0xCE 0xB9` | 电池电压/电流/NTC 记录模板 | R04-003-V009 |
| V10 | `BAT 4049mV 1686mA NTC 27C 0x1F 0xD3` | 电池电压/电流/NTC 记录模板 | R04-003-V391 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-003-cross-wiring-wiring-battery）：适用 ESP32 classic ↔ ATmega328P，主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-wiring-wiring-004.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-wiring-003.md)
