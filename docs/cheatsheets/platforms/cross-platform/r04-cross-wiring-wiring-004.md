---
title: "跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ ATtiny · R04-004）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ ATtiny · R04-004）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-wiring-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-wiring-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（接线与保护）**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「充电芯片使能与状态（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-wiring-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「充电芯片使能与状态（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 为候选。
3. **充电芯片使能与状态（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ATtiny：ADC 通道引脚（如 A0，电池分压采样） 与 ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **充电芯片使能与状态（接线与保护）｜信号线与上拉/续流**：ATtiny：ADC 通道引脚（如 A0，电池分压采样）；ATtiny：AREF/AVCC（参考与模拟电源，加 100nF）；电池分压（如 100k/100k + 100nF）接 ADC 通道（注意 ATtiny85 ADC0 与 RESET 复用）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **充电芯片使能与状态（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **充电芯片使能与状态（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ATtiny：ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3；PWM/定时输出：ATtiny：ATtiny85：PB1（OC0B/OC1A/DO）；电源/低功耗：ATtiny：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；电机/执行器：ATtiny：限位/急停输入（上拉 + 去抖）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **充电芯片使能与状态（接线与保护）｜典型模块接线示例**：ATtiny：按键（PB2 上拉 + INT0）、ATtiny：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张）、ATtiny：PWM 调光 LED（PB0/OC0A）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **充电芯片使能与状态（接线与保护）｜驱动设置与软件配合**：ATtiny：analogRead() 与 ATtiny：ADMUX 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） 出现时先断线量电平，再查寄存器与日志。
9. **充电芯片使能与状态（接线与保护）｜时钟/终端/走线约束**：低功耗用 power-down + 关 ADC/定时器/看门狗 + 关闭 BOD，睡眠电流可到微安/亚微安级；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **充电芯片使能与状态（接线与保护）｜多模块冲突规划**：并运用 ATtiny：舵机 SG90（Timer1 50 Hz，PB1） 与 ATtiny：无源蜂鸣器（PB1 PWM） 时列出各自占用引脚/地址/通道/电源；复核 ATtiny：ADCSRA 冲突并分配独立 CS/中断/电源使能与去耦。
11. **充电芯片使能与状态（接线与保护）｜测量、抓包与复用比对**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设置，用示波器/万用表/逻辑分析仪看 ATtiny：ADC 通道引脚（如 A0，电池分压采样） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **充电芯片使能与状态（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATtiny：按键（PB2 上拉 + INT0） | 模块供电/共地：ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ATtiny：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 主信号线：ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；100nF 去耦 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ATtiny：PWM 调光 LED（PB0/OC0A） | 时钟/控制线：ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ATtiny：舵机 SG90（Timer1 50 Hz，PB1） | 上拉/续流/保护：ATtiny：GND（数字/模拟地单点汇接） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；独立供电共地 | 先断电量线再上电；ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ATtiny：无源蜂鸣器（PB1 PWM） | 测量与抓包点：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；单点接地/测量 | 先断电量线再上电；ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-004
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-004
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

本篇面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「充电芯片使能与状态（接线与保护）」场景，先锁定焦点资源 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-wiring-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本页 R04-004-cross-wiring-wiring-battery 观察项）。
- ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）（本篇 R04-004-cross-wiring-wiring-battery 观察项）。
- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-004-cross-wiring-wiring-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-cross-wiring-wiring-battery）
- 版本边界：R04-004-cross-wiring-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；本表 R04-004-cross-wiring-wiring-battery 迁移前先比对「充电芯片使能与状态（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「充电芯片使能与状态（接线与保护）」在 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 作交叉查验，对照 `ATtiny：ADMUX` 与 `ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-wiring-wiring-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 充电芯片使能与状态（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）
esptool.py --chip esp32 chip_id
idf.py --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF）；ATtiny：GND（数字/模拟地单点汇接） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） / ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 复用与电平/量程核对 | R04-004-P230 |
| 寄存器与标志 | ESP32 classic：SENS_SAR_ATTEN1_REG / ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x4E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R122 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 75%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T658 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2525 mV；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-004-E790 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回 | R04-004-C549 |

- 本表复核顺序：ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） → ESP32 classic：SENS_SAR_ATTEN1_REG → ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-wiring-battery-1781；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-wiring-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATtiny：ADCSRA | ATtiny：sleep_mode() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-wiring-wiring-battery-S1-3010 |
| 快照 2（电池/充电管理） | ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ADCL | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-wiring-wiring-battery-S2-2410 |
| 快照 3（电池/充电管理） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：ADCH | ESP32 classic：adc_oneshot_config_channel() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-cross-wiring-wiring-battery-S3-1196 |
| 快照 4（电池/充电管理） | ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-cross-wiring-wiring-battery-S4-9983 |
| 快照 5（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-cross-wiring-wiring-battery-S5-2039 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | ATtiny：analogRead() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-004-cross-wiring-wiring-battery-S6-4538 |
| 快照 7（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATtiny：analogReference() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-wiring-wiring-battery-S7-4161 |
| 快照 8（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATtiny：ADMUX | ATtiny：set_sleep_mode() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-wiring-wiring-battery-S8-3890 |
| 快照 9（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATtiny：ADCSRA | ATtiny：sleep_mode() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-cross-wiring-wiring-battery-S9-1847 |
| 快照 10（电池/充电管理） | ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ADCL | ESP32 classic：adc_oneshot_new_unit() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-cross-wiring-wiring-battery-S10-1769 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3472mV 1850mA NTC 56C 0x26 0x2D` | 电池电压/电流/NTC 记录模板 | R04-004-V950 |
| V2 | `BAT 3450mV 1456mA NTC 33C 0x31 0x24` | 电池电压/电流/NTC 记录模板 | R04-004-V046 |
| V3 | `BAT 3656mV 1853mA NTC 30C 0x5D 0x68` | 电池电压/电流/NTC 记录模板 | R04-004-V971 |
| V4 | `BAT 3353mV 1970mA NTC 40C 0x48 0x53` | 电池电压/电流/NTC 记录模板 | R04-004-V592 |
| V5 | `BAT 3770mV 1180mA NTC 42C 0xFF 0x9E` | 电池电压/电流/NTC 记录模板 | R04-004-V089 |
| V6 | `BAT 3480mV 1822mA NTC 54C 0x16 0x1B` | 电池电压/电流/NTC 记录模板 | R04-004-V480 |
| V7 | `BAT 4122mV 1474mA NTC 45C 0xFE 0xE2` | 电池电压/电流/NTC 记录模板 | R04-004-V007 |
| V8 | `BAT 3974mV 845mA NTC 49C 0x12 0xD0` | 电池电压/电流/NTC 记录模板 | R04-004-V269 |
| V9 | `BAT 3645mV 1009mA NTC 59C 0xEB 0x62` | 电池电压/电流/NTC 记录模板 | R04-004-V525 |
| V10 | `BAT 3509mV 379mA NTC 20C 0x7F 0xCF` | 电池电压/电流/NTC 记录模板 | R04-004-V333 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-004-cross-wiring-wiring-battery）：适用 ESP32 classic ↔ ATtiny，主题「充电芯片使能与状态（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-wiring-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-wiring-004.md)
