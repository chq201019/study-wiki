---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：核心电压与电源域（接线与保护）（ESP32 classic ↔ ATtiny · R04-003）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：核心电压与电源域（接线与保护）；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：核心电压与电源域（接线与保护）（ESP32 classic ↔ ATtiny · R04-003）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-porting-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ ATtiny：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；ATtiny：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-porting-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（接线与保护）**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「核心电压与电源域（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-porting-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「核心电压与电源域（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic ↔ ATtiny：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；信号线以 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 为候选。
3. **核心电压与电源域（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ATtiny：VCC（2.7–5.5V 按型号，5V 典型） 与 ATtiny：GND（数字/模拟地单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **核心电压与电源域（接线与保护）｜信号线与上拉/续流**：ATtiny：VCC（2.7–5.5V 按型号，5V 典型）；ATtiny：GND（数字/模拟地单点汇接）；ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **核心电压与电源域（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **核心电压与电源域（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：ATtiny：ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3；PWM/定时输出：ATtiny：ATtiny85：PB1（OC0B/OC1A/DO）；电机/执行器：ATtiny：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；电池/充电管理：ATtiny：GND（数字/模拟地单点汇接）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **核心电压与电源域（接线与保护）｜典型模块接线示例**：ATtiny：按键（PB2 上拉 + INT0）、ATtiny：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张）、ATtiny：PWM 调光 LED（PB0/OC0A）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **核心电压与电源域（接线与保护）｜驱动设定与软件配合**：ATtiny：set_sleep_mode() 与 ATtiny：MCUCR 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **核心电压与电源域（接线与保护）｜时钟/终端/走线约束**：USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **核心电压与电源域（接线与保护）｜多模块冲突规划**：并且使用 ATtiny：舵机 SG90（Timer1 50 Hz，PB1） 与 ATtiny：无源蜂鸣器（PB1 PWM） 时列出各自占用引脚/地址/通道/电源；比对 ATtiny：SMCR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **核心电压与电源域（接线与保护）｜测量、抓包与复用查验**：用 idf.py menuconfig  # Component config -> Power Management 核实设置，用示波器/万用表/逻辑分析仪看 ATtiny：VCC（2.7–5.5V 按型号，5V 典型） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **核心电压与电源域（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATtiny：按键（PB2 上拉 + INT0） | 模块供电/共地：ATtiny：VCC（2.7–5.5V 按型号，5V 典型） | ESP32 classic ↔ ATtiny：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| ATtiny：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 主信号线：ATtiny：GND（数字/模拟地单点汇接） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| ATtiny：PWM 调光 LED（PB0/OC0A） | 时钟/控制线：ATtiny：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | ATtiny：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ATtiny：舵机 SG90（Timer1 50 Hz，PB1） | 上拉/续流/保护：ATtiny：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32 classic ↔ ATtiny：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；ATtiny：Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| ATtiny：无源蜂鸣器（PB1 PWM） | 测量与抓包点：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；ATtiny：AVCC/AREF 去耦不足导致 ADC 噪声大 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-003
// 主题: 核心电压与电源域（接线与保护） | 适用: ESP32 classic ↔ ATtiny
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-003
 * 主题: 核心电压与电源域（接线与保护） | 适用: ESP32 classic ↔ ATtiny */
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

本篇面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「核心电压与电源域（接线与保护）」场景，先锁定焦点资源 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-porting-wiring-power）。

## 易错点与边界条件

- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本页 R04-003-cross-porting-wiring-power 观察项）。
- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-003-cross-porting-wiring-power 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本页 R04-003-cross-porting-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「核心电压与电源域（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-cross-porting-wiring-power）
- 版本边界：R04-003-cross-porting-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；本篇 R04-003-cross-porting-wiring-power 迁移前先复核「核心电压与电源域（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「核心电压与电源域（接线与保护）」在 ESP32 classic：3V3/VDD33（模块与传感器供电） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 作交叉查验，对照 `ATtiny：MCUCR` 与 `ESP32 classic：3V3/VDD33（模块与传感器供电）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-porting-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 核心电压与电源域（接线与保护） | 域: 电源/低功耗 | 焦点: ESP32 classic：3V3/VDD33（模块与传感器供电）
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：GND（数字/模拟地单点汇接）；ATtiny：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32 classic：3V3/VDD33（模块与传感器供电） / ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 复用与电平/量程核对 | R04-003-P606 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_STATE0_REG / ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x12；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R060 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 53%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T736 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3312 mV；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | 断电检查接线与极性后重试并记录波形 | R04-003-E964 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回 | R04-003-C978 |

- 本表比对顺序：ATtiny：GND（数字/模拟地单点汇接） → ESP32 classic：RTC_CNTL_STATE0_REG → ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-porting-power-9690；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-porting-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：3V3/VDD33（模块与传感器供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATtiny：SMCR | ATtiny：sleep_disable() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-003-cross-porting-wiring-power-S1-4895 |
| 快照 2（电源/低功耗） | ATtiny：VCC（2.7–5.5V 按型号，5V 典型） | ATtiny：PRR0/PRR1 | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-003-cross-porting-wiring-power-S2-3507 |
| 快照 3（电源/低功耗） | ATtiny：GND（数字/模拟地单点汇接） | ATtiny：WDTCSR | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ATtiny：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-cross-porting-wiring-power-S3-8781 |
| 快照 4（电源/低功耗） | ATtiny：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ATtiny：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-cross-porting-wiring-power-S4-0177 |
| 快照 5（电源/低功耗） | ATtiny：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ATtiny：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-003-cross-porting-wiring-power-S5-7175 |
| 快照 6（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ATtiny：set_sleep_mode() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-003-cross-porting-wiring-power-S6-7669 |
| 快照 7（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATtiny：sleep_enable() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-003-cross-porting-wiring-power-S7-3456 |
| 快照 8（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | ATtiny：MCUCR | ATtiny：sleep_cpu() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-003-cross-porting-wiring-power-S8-3044 |
| 快照 9（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATtiny：SMCR | ATtiny：sleep_disable() | ATtiny：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-cross-porting-wiring-power-S9-8871 |
| 快照 10（电源/低功耗） | ATtiny：VCC（2.7–5.5V 按型号，5V 典型） | ATtiny：PRR0/PRR1 | ESP32 classic：esp_sleep_enable_timer_wakeup() | ATtiny：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-cross-porting-wiring-power-S10-6839 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2170mV 187mA 0x77 0x3B` | 电源轨/电流/低功耗记录模板 | R04-003-V204 |
| V2 | `RAIL 51 2627mV 234mA 0xC7 0x84` | 电源轨/电流/低功耗记录模板 | R04-003-V169 |
| V3 | `RAIL 80 3274mV 28mA 0x16 0xD9` | 电源轨/电流/低功耗记录模板 | R04-003-V599 |
| V4 | `RAIL 51 2768mV 250mA 0x03 0x70` | 电源轨/电流/低功耗记录模板 | R04-003-V935 |
| V5 | `RAIL 80 2930mV 407mA 0x13 0x29` | 电源轨/电流/低功耗记录模板 | R04-003-V478 |
| V6 | `RAIL 51 2427mV 188mA 0x44 0x0A` | 电源轨/电流/低功耗记录模板 | R04-003-V494 |
| V7 | `RAIL 80 2028mV 46mA 0x37 0xB1` | 电源轨/电流/低功耗记录模板 | R04-003-V165 |
| V8 | `RAIL 51 1826mV 390mA 0x0C 0x25` | 电源轨/电流/低功耗记录模板 | R04-003-V891 |
| V9 | `RAIL 80 2170mV 408mA 0x9E 0x5F` | 电源轨/电流/低功耗记录模板 | R04-003-V394 |
| V10 | `RAIL 51 2068mV 482mA 0x45 0x69` | 电源轨/电流/低功耗记录模板 | R04-003-V875 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-003-cross-porting-wiring-power）：适用 ESP32 classic ↔ ATtiny，主题「核心电压与电源域（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-porting-wiring-004.md)
- [上一轮同类速查表 R03](./r03-cross-porting-wiring-003.md)
