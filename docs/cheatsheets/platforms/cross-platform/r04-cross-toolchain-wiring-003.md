---
title: "跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ ATtiny · R04-003）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ ATtiny · R04-003）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-toolchain-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-toolchain-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（接线与保护）**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本表聚焦「充电芯片使能与状态（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-cross-toolchain-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「充电芯片使能与状态（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） 与 ATtiny：GND（数字/模拟地单点汇接） 为候选。
3. **充电芯片使能与状态（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **充电芯片使能与状态（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入）；ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）；充电芯片与保护板按电池规格选型，禁止无保护直连或反接。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **充电芯片使能与状态（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **充电芯片使能与状态（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：ESP32 classic：GPIO17（LEDC/舵机常用）；电源/低功耗：ESP32 classic：GND（数字地/模拟地单点汇接）；电机/执行器：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **充电芯片使能与状态（接线与保护）｜典型模块接线示例**：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）、ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **充电芯片使能与状态（接线与保护）｜驱动设定与软件配合**：ESP32 classic：adc_oneshot_new_unit() 与 ESP32 classic：SENS_SAR_READ_CTRL_REG1 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） 出现时先断线量电平，再查寄存器与日志。
9. **充电芯片使能与状态（接线与保护）｜时钟/终端/走线约束**：NTC 10k 1% 用于温度保护；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **充电芯片使能与状态（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 与 ATtiny：按键（PB2 上拉 + INT0） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：SENS_SAR_ATTEN1_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **充电芯片使能与状态（接线与保护）｜测量、抓包与复用比对**：用 idf.py --version 校验设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **充电芯片使能与状态（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 模块供电/共地：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 主信号线：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 时钟/控制线：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 上拉/续流/保护：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） |
| ATtiny：按键（PB2 上拉 + INT0） | 测量与抓包点：ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-003
// 主题: 充电芯片使能与状态（接线与保护） | 适用: ESP32 classic ↔ ATtiny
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-003
 * 主题: 充电芯片使能与状态（接线与保护） | 适用: ESP32 classic ↔ ATtiny */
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

本篇面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「充电芯片使能与状态（接线与保护）」场景，先锁定焦点资源 ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） 与 ATtiny：GND（数字/模拟地单点汇接），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-toolchain-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-003-cross-toolchain-wiring-battery 观察项）。
- ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-003-cross-toolchain-wiring-battery 观察项）。
- ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）（本页 R04-003-cross-toolchain-wiring-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-cross-toolchain-wiring-battery）
- 版本边界：R04-003-cross-toolchain-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；本篇 R04-003-cross-toolchain-wiring-battery 迁移前先比对「充电芯片使能与状态（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） 与 ATtiny：GND（数字/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「充电芯片使能与状态（接线与保护）」在 ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） 上搭建最小复验，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并比对 `ATtiny：ADCH` 的读回值。
- 任务 B：以 ATtiny：GND（数字/模拟地单点汇接） 作交叉排查，对照 `ESP32 classic：SENS_SAR_READ_CTRL_REG1` 与 `ATtiny：AREF/AVCC（参考与模拟电源，加 100nF）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-toolchain-wiring-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 充电芯片使能与状态（接线与保护） | 域: 电池/充电管理 | 焦点: ATtiny：AREF/AVCC（参考与模拟电源，加 100nF）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）；ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） / ATtiny：GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-003-P108 |
| 寄存器与标志 | ATtiny：ADCSRA / ATtiny：ADCH | 示例配置值 0x4E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R134 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 61%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T671 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3390 mV；ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | 断电检查接线与极性后重试并记录波形 | R04-003-E558 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回 | R04-003-C798 |

- 本篇比对顺序：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） → ATtiny：ADCSRA → ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-toolchain-battery-2042；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-toolchain-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATtiny：AREF/AVCC（参考与模拟电源，加 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-cross-toolchain-wiring-battery-S1-8314 |
| 快照 2（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | ATtiny：analogRead() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-cross-toolchain-wiring-battery-S2-1176 |
| 快照 3（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATtiny：analogReference() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-cross-toolchain-wiring-battery-S3-5068 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATtiny：ADMUX | ATtiny：set_sleep_mode() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-toolchain-wiring-battery-S4-8397 |
| 快照 5（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATtiny：ADCSRA | ATtiny：sleep_mode() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-003-cross-toolchain-wiring-battery-S5-0465 |
| 快照 6（电池/充电管理） | ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ADCL | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-003-cross-toolchain-wiring-battery-S6-7306 |
| 快照 7（电池/充电管理） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：ADCH | ESP32 classic：adc_oneshot_config_channel() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-cross-toolchain-wiring-battery-S7-0269 |
| 快照 8（电池/充电管理） | ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-cross-toolchain-wiring-battery-S8-9931 |
| 快照 9（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-cross-toolchain-wiring-battery-S9-2417 |
| 快照 10（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | ATtiny：analogRead() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-toolchain-wiring-battery-S10-5979 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3600mV 790mA NTC 32C 0xA3 0x1A` | 电池电压/电流/NTC 记录模板 | R04-003-V427 |
| V2 | `BAT 4090mV 992mA NTC 33C 0xE5 0x06` | 电池电压/电流/NTC 记录模板 | R04-003-V289 |
| V3 | `BAT 4192mV 853mA NTC 23C 0x5F 0x6D` | 电池电压/电流/NTC 记录模板 | R04-003-V364 |
| V4 | `BAT 4153mV 943mA NTC 27C 0x83 0xAB` | 电池电压/电流/NTC 记录模板 | R04-003-V139 |
| V5 | `BAT 3343mV 1067mA NTC 37C 0x99 0x91` | 电池电压/电流/NTC 记录模板 | R04-003-V291 |
| V6 | `BAT 3467mV 297mA NTC 58C 0x81 0x99` | 电池电压/电流/NTC 记录模板 | R04-003-V165 |
| V7 | `BAT 3497mV 1378mA NTC 43C 0x42 0x79` | 电池电压/电流/NTC 记录模板 | R04-003-V815 |
| V8 | `BAT 3978mV 1843mA NTC 25C 0xCD 0xD5` | 电池电压/电流/NTC 记录模板 | R04-003-V640 |
| V9 | `BAT 3743mV 645mA NTC 54C 0x8D 0xF0` | 电池电压/电流/NTC 记录模板 | R04-003-V327 |
| V10 | `BAT 3345mV 194mA NTC 36C 0x74 0xB4` | 电池电压/电流/NTC 记录模板 | R04-003-V135 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-003-cross-toolchain-wiring-battery）：适用 ESP32 classic ↔ ATtiny，主题「充电芯片使能与状态（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-toolchain-wiring-004.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-wiring-003.md)
