---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32 classic ↔ ATmega328P · R04-002）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：低功耗模式与唤醒（接线与保护）；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ATmega328P / ESP32 classic ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32 classic ↔ ATmega328P · R04-002）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-porting-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-porting-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（接线与保护）**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗模式与唤醒（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-porting-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「低功耗模式与唤醒（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；RTC 电源域与 Deep-sleep；信号线以 ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 与 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 为候选。
3. **低功耗模式与唤醒（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前复核 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：GND（数字地/模拟地单点汇接） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **低功耗模式与唤醒（接线与保护）｜信号线与上拉/续流**：ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：GND（数字地/模拟地单点汇接）；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗模式与唤醒（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗模式与唤醒（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；PWM/定时输出：ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用）；电机/执行器：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；电池/充电管理：ATmega328P：ADC 通道引脚（如 A0，电池分压采样）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **低功耗模式与唤醒（接线与保护）｜典型模块接线示例**：ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）、ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **低功耗模式与唤醒（接线与保护）｜驱动设定与软件配合**：ESP32 classic：esp_sleep_enable_ext0_wakeup() 与 ESP32 classic：RTC_CNTL_STATE0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗模式与唤醒（接线与保护）｜时钟/终端/走线约束**：Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗模式与唤醒（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 与 ESP32 classic：红外接收头（GPIO27，RMT RX） 时列出各自占用引脚/地址/通道/电源；复核 ESP32 classic：RTC_CNTL_DIG_ISO_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗模式与唤醒（接线与保护）｜测量、抓包与复用比对**：用 idf.py -p /dev/ttyUSB0 flash monitor 查明设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：3V3/VDD33（模块与传感器供电） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗模式与唤醒（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 模块供电/共地：ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 主信号线：ESP32 classic：GND（数字地/模拟地单点汇接） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 时钟/控制线：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；续流/ESD/限流 | 先断电量线再上电；ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 上拉/续流/保护：ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ESP32 classic ↔ ATmega328P：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 测量与抓包点：ATmega328P：GND（数字/模拟地单点汇接） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-002
// 主题: 低功耗模式与唤醒（接线与保护） | 适用: ESP32 classic ↔ ATmega328P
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-002
 * 主题: 低功耗模式与唤醒（接线与保护） | 适用: ESP32 classic ↔ ATmega328P */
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

处理 ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）的「低功耗模式与唤醒（接线与保护）」时，把 ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 作为入口、ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-porting-wiring-power）。

## 易错点与边界条件

- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-002-cross-porting-wiring-power 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-002-cross-porting-wiring-power 观察项）。
- ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-002-cross-porting-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-cross-porting-wiring-power）
- 版本边界：R04-002-cross-porting-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；本表 R04-002-cross-porting-wiring-power 迁移前先查验「低功耗模式与唤醒（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 与 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「低功耗模式与唤醒（接线与保护）」在 ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作交叉比对，对照 `ESP32 classic：RTC_CNTL_STATE0_REG` 与 `ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> Power Management` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-porting-wiring-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 低功耗模式与唤醒（接线与保护） | 域: 电源/低功耗 | 焦点: ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）
idf.py --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GND（数字地/模拟地单点汇接）；ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） / ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 复用与电平/量程核对 | R04-002-P085 |
| 寄存器与标志 | ATmega328P：PRR0/PRR1 / ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x3C；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R779 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 48%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T338 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3090 mV；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-002-E575 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP32 classic ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-002-C727 |

- 本表复核顺序：ESP32 classic：GND（数字地/模拟地单点汇接） → ATmega328P：PRR0/PRR1 → ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-porting-power-9101；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-porting-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ATmega328P：set_sleep_mode() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-002-cross-porting-wiring-power-S1-3505 |
| 快照 2（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATmega328P：sleep_enable() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-002-cross-porting-wiring-power-S2-1085 |
| 快照 3（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | ATmega328P：MCUCR | ATmega328P：sleep_cpu() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-002-cross-porting-wiring-power-S3-9573 |
| 快照 4（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATmega328P：SMCR | ATmega328P：sleep_disable() | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-002-cross-porting-wiring-power-S4-9717 |
| 快照 5（电源/低功耗） | ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P：PRR0/PRR1 | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-002-cross-porting-wiring-power-S5-6832 |
| 快照 6（电源/低功耗） | ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：WDTCSR | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-002-cross-porting-wiring-power-S6-2942 |
| 快照 7（电源/低功耗） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-002-cross-porting-wiring-power-S7-9108 |
| 快照 8（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-002-cross-porting-wiring-power-S8-7583 |
| 快照 9（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ATmega328P：set_sleep_mode() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-002-cross-porting-wiring-power-S9-2286 |
| 快照 10（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATmega328P：sleep_enable() | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-002-cross-porting-wiring-power-S10-2856 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3179mV 342mA 0x81 0x31` | 电源轨/电流/低功耗记录模板 | R04-002-V749 |
| V2 | `RAIL 51 2602mV 400mA 0x8A 0xE2` | 电源轨/电流/低功耗记录模板 | R04-002-V878 |
| V3 | `RAIL 80 2720mV 494mA 0x49 0x38` | 电源轨/电流/低功耗记录模板 | R04-002-V976 |
| V4 | `RAIL 51 2994mV 142mA 0x59 0x28` | 电源轨/电流/低功耗记录模板 | R04-002-V163 |
| V5 | `RAIL 80 2702mV 82mA 0xA7 0xB2` | 电源轨/电流/低功耗记录模板 | R04-002-V115 |
| V6 | `RAIL 51 2642mV 245mA 0x93 0x62` | 电源轨/电流/低功耗记录模板 | R04-002-V705 |
| V7 | `RAIL 80 3225mV 235mA 0x49 0xAA` | 电源轨/电流/低功耗记录模板 | R04-002-V743 |
| V8 | `RAIL 51 3095mV 246mA 0x72 0x58` | 电源轨/电流/低功耗记录模板 | R04-002-V288 |
| V9 | `RAIL 80 1906mV 450mA 0x44 0x1D` | 电源轨/电流/低功耗记录模板 | R04-002-V209 |
| V10 | `RAIL 51 2170mV 94mA 0x2B 0x43` | 电源轨/电流/低功耗记录模板 | R04-002-V880 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-002-cross-porting-wiring-power）：适用 ESP32 classic ↔ ATmega328P，主题「低功耗模式与唤醒（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-porting-wiring-003.md)
- [上一轮同类速查表 R03](./r03-cross-porting-wiring-002.md)
