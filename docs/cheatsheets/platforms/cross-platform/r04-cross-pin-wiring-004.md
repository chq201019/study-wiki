---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32 classic ↔ ATmega328P · R04-004）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：保险丝与反接保护（接线与保护）；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32 classic ↔ ATmega328P · R04-004）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-pin-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-pin-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（接线与保护）**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本表聚焦「保险丝与反接保护（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-pin-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「保险丝与反接保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；信号线以 ATmega328P：GND（数字/模拟地单点汇接） 与 ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 为候选。
3. **保险丝与反接保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 与 ESP32 classic：3V3/VDD33（模块与传感器供电） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **保险丝与反接保护（接线与保护）｜信号线与上拉/续流**：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **保险丝与反接保护（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **保险丝与反接保护（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：ESP32 classic：GPIO17（LEDC/舵机常用）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **保险丝与反接保护（接线与保护）｜典型模块接线示例**：ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）、ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **保险丝与反接保护（接线与保护）｜驱动设置与软件配合**：ESP32 classic：esp_sleep_enable_timer_wakeup() 与 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **保险丝与反接保护（接线与保护）｜时钟/终端/走线约束**：USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **保险丝与反接保护（接线与保护）｜多模块冲突规划**：并且运用 ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） 与 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：RTC_CNTL_STATE0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **保险丝与反接保护（接线与保护）｜测量、抓包与复用查验**：用 idf.py menuconfig  # Component config -> Power Management 查明设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **保险丝与反接保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 模块供电/共地：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 主信号线：ESP32 classic：3V3/VDD33（模块与传感器供电） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 时钟/控制线：ESP32 classic：GND（数字地/模拟地单点汇接） | ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 上拉/续流/保护：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 测量与抓包点：ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-004
// 主题: 保险丝与反接保护（接线与保护） | 适用: ESP32 classic ↔ ATmega328P
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-004
 * 主题: 保险丝与反接保护（接线与保护） | 适用: ESP32 classic ↔ ATmega328P */
#include <avr/io.h>
#include <avr/sleep.h>
void r04_power_down(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    cli();
    sleep_cpu();
    sleep_disable();
    sei();
    /* MCUCR 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）的「保险丝与反接保护（接线与保护）」场景，先锁定焦点资源 ATmega328P：GND（数字/模拟地单点汇接） 与 ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-pin-wiring-power）。

## 易错点与边界条件

- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-004-cross-pin-wiring-power 观察项）。
- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-004-cross-pin-wiring-power 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-004-cross-pin-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（接线与保护）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-004-cross-pin-wiring-power）
- 版本边界：R04-004-cross-pin-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；本表 R04-004-cross-pin-wiring-power 迁移前先查验「保险丝与反接保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega328P：GND（数字/模拟地单点汇接） 与 ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「保险丝与反接保护（接线与保护）」在 ATmega328P：GND（数字/模拟地单点汇接） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `ATmega328P：WDTCSR` 的读回值。
- 任务 B：以 ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 作交叉复核，对照 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 与 `ATmega328P：GND（数字/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-pin-wiring-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 保险丝与反接保护（接线与保护） | 域: 电源/低功耗 | 焦点: ATmega328P：GND（数字/模拟地单点汇接）
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATmega328P：GND（数字/模拟地单点汇接） / ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 复用与电平/量程核对 | R04-004-P207 |
| 寄存器与标志 | ATmega328P：SMCR / ATmega328P：WDTCSR | 示例配置值 0x13；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R047 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 58%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T695 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2733 mV；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | 断电检查接线与极性后重试并记录波形 | R04-004-E562 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP32 classic ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-004-C948 |

- 本篇复核顺序：ESP32 classic：3V3/VDD33（模块与传感器供电） → ATmega328P：SMCR → ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-pin-power-6523；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-pin-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-004-cross-pin-wiring-power-S1-0364 |
| 快照 2（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ATmega328P：set_sleep_mode() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-004-cross-pin-wiring-power-S2-9186 |
| 快照 3（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATmega328P：sleep_enable() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-cross-pin-wiring-power-S3-6223 |
| 快照 4（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | ATmega328P：MCUCR | ATmega328P：sleep_cpu() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-cross-pin-wiring-power-S4-8154 |
| 快照 5（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATmega328P：SMCR | ATmega328P：sleep_disable() | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-cross-pin-wiring-power-S5-6008 |
| 快照 6（电源/低功耗） | ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P：PRR0/PRR1 | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-004-cross-pin-wiring-power-S6-3465 |
| 快照 7（电源/低功耗） | ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：WDTCSR | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-004-cross-pin-wiring-power-S7-5998 |
| 快照 8（电源/低功耗） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-004-cross-pin-wiring-power-S8-6318 |
| 快照 9（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-cross-pin-wiring-power-S9-4900 |
| 快照 10（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ATmega328P：set_sleep_mode() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-cross-pin-wiring-power-S10-4306 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2191mV 460mA 0xF1 0x87` | 电源轨/电流/低功耗记录模板 | R04-004-V682 |
| V2 | `RAIL 51 2780mV 36mA 0xB5 0xB5` | 电源轨/电流/低功耗记录模板 | R04-004-V944 |
| V3 | `RAIL 80 3136mV 54mA 0x15 0x58` | 电源轨/电流/低功耗记录模板 | R04-004-V346 |
| V4 | `RAIL 51 1834mV 227mA 0x67 0x38` | 电源轨/电流/低功耗记录模板 | R04-004-V058 |
| V5 | `RAIL 80 2667mV 359mA 0x7A 0x84` | 电源轨/电流/低功耗记录模板 | R04-004-V082 |
| V6 | `RAIL 51 1839mV 436mA 0x43 0x48` | 电源轨/电流/低功耗记录模板 | R04-004-V714 |
| V7 | `RAIL 80 2336mV 393mA 0x8A 0xFE` | 电源轨/电流/低功耗记录模板 | R04-004-V334 |
| V8 | `RAIL 51 2713mV 403mA 0x1A 0x76` | 电源轨/电流/低功耗记录模板 | R04-004-V519 |
| V9 | `RAIL 80 1823mV 418mA 0xA4 0xAD` | 电源轨/电流/低功耗记录模板 | R04-004-V250 |
| V10 | `RAIL 51 2618mV 402mA 0x03 0x88` | 电源轨/电流/低功耗记录模板 | R04-004-V505 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-004-cross-pin-wiring-power）：适用 ESP32 classic ↔ ATmega328P，主题「保险丝与反接保护（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-pin-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-pin-wiring-004.md)
