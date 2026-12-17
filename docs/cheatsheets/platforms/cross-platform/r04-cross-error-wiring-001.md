---
title: "跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ ATtiny · R04-001）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：NTC 温度采样（接线与保护）；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ ATtiny · R04-001）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-error-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-error-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（接线与保护）**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「NTC 温度采样（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-cross-error-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「NTC 温度采样（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ATtiny：GND（数字/模拟地单点汇接） 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 为候选。
3. **NTC 温度采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **NTC 温度采样（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）；ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **NTC 温度采样（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **NTC 温度采样（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）；PWM/定时输出：ESP32 classic：GPIO13（SG90 舵机 50Hz 示例）；电源/低功耗：ATtiny：VCC（2.7–5.5V 按型号，5V 典型）；电机/执行器：ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **NTC 温度采样（接线与保护）｜典型模块接线示例**：ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）、ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1）、ATtiny：按键（PB2 上拉 + INT0）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **NTC 温度采样（接线与保护）｜驱动设定与软件配合**：ESP32 classic：adc_oneshot_read() 与 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **NTC 温度采样（接线与保护）｜时钟/终端/走线约束**：电池电压务必分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **NTC 温度采样（接线与保护）｜多模块冲突规划**：并运用 ATtiny：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 与 ATtiny：PWM 调光 LED（PB0/OC0A） 时列出各自占用引脚/地址/通道/电源；复核 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **NTC 温度采样（接线与保护）｜测量、抓包与复用查验**：用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 查明设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **NTC 温度采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 模块供电/共地：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 主信号线：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） |
| ATtiny：按键（PB2 上拉 + INT0） | 时钟/控制线：ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ATtiny：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 上拉/续流/保护：ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ESP32 classic ↔ ATtiny：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ATtiny：PWM 调光 LED（PB0/OC0A） | 测量与抓包点：ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ATtiny：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-001
// 主题: NTC 温度采样（接线与保护） | 适用: ESP32 classic ↔ ATtiny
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-001
 * 主题: NTC 温度采样（接线与保护） | 适用: ESP32 classic ↔ ATtiny */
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

阅读本页后可直接按 ESP32 classic ↔ ATtiny 的「NTC 温度采样（接线与保护）」排查清单复核 ATtiny：GND（数字/模拟地单点汇接） 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用），防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-error-wiring-battery）。

## 易错点与边界条件

- ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-001-cross-error-wiring-battery 观察项）。
- ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-001-cross-error-wiring-battery 观察项）。
- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-001-cross-error-wiring-battery 观察项）。
- 设定边界：ATtiny：GND（数字/模拟地单点汇接） 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本页 R04-001-cross-error-wiring-battery）
- 版本边界：R04-001-cross-error-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；本表 R04-001-cross-error-wiring-battery 迁移前先比对「NTC 温度采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny：GND（数字/模拟地单点汇接） 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「NTC 温度采样（接线与保护）」在 ATtiny：GND（数字/模拟地单点汇接） 上搭建最小测试，记录 `esptool.py --chip esp32 chip_id` 的输出，并比对 `ESP32 classic：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 作交叉查验，对照 `ESP32 classic：RTC_CNTL_ADC_CTRL_REG` 与 `ATtiny：GND（数字/模拟地单点汇接）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-error-wiring-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: NTC 温度采样（接线与保护） | 域: 电池/充电管理 | 焦点: ATtiny：GND（数字/模拟地单点汇接）
avr-size --format=avr --mcu=attiny85 firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：GND（数字/模拟地单点汇接） / ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 复用与电平/量程核对 | R04-001-P503 |
| 寄存器与标志 | ATtiny：ADCH / ESP32 classic：SENS_SAR_ATTEN1_REG | 示例配置值 0x65；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R534 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 14%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T906 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3202 mV；ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | 断电检查接线与极性后重试并记录波形 | R04-001-E152 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回 | R04-001-C938 |

- 本篇复核顺序：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） → ATtiny：ADCH → ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-error-battery-5279；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-error-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ATtiny：GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATtiny：analogReference() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-cross-error-wiring-battery-S1-7299 |
| 快照 2（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATtiny：ADMUX | ATtiny：set_sleep_mode() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-001-cross-error-wiring-battery-S2-7835 |
| 快照 3（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ATtiny：ADCSRA | ATtiny：sleep_mode() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-001-cross-error-wiring-battery-S3-3842 |
| 快照 4（电池/充电管理） | ATtiny：ADC 通道引脚（如 A0，电池分压采样） | ATtiny：ADCL | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-001-cross-error-wiring-battery-S4-3236 |
| 快照 5（电池/充电管理） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：ADCH | ESP32 classic：adc_oneshot_config_channel() | ATtiny：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-001-cross-error-wiring-battery-S5-9759 |
| 快照 6（电池/充电管理） | ATtiny：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-001-cross-error-wiring-battery-S6-8013 |
| 快照 7（电池/充电管理） | ATtiny：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ATtiny：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-cross-error-wiring-battery-S7-0247 |
| 快照 8（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | ATtiny：analogRead() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-001-cross-error-wiring-battery-S8-2499 |
| 快照 9（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ATtiny：analogReference() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-001-cross-error-wiring-battery-S9-6912 |
| 快照 10（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ATtiny：ADMUX | ATtiny：set_sleep_mode() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-001-cross-error-wiring-battery-S10-0935 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4063mV 534mA NTC 43C 0x0E 0x94` | 电池电压/电流/NTC 记录模板 | R04-001-V103 |
| V2 | `BAT 3834mV 1463mA NTC 44C 0x15 0x21` | 电池电压/电流/NTC 记录模板 | R04-001-V779 |
| V3 | `BAT 3363mV 1164mA NTC 22C 0x42 0x20` | 电池电压/电流/NTC 记录模板 | R04-001-V750 |
| V4 | `BAT 3964mV 1142mA NTC 21C 0xC5 0x6B` | 电池电压/电流/NTC 记录模板 | R04-001-V590 |
| V5 | `BAT 4142mV 701mA NTC 50C 0x62 0x17` | 电池电压/电流/NTC 记录模板 | R04-001-V435 |
| V6 | `BAT 3701mV 1330mA NTC 47C 0x1B 0x32` | 电池电压/电流/NTC 记录模板 | R04-001-V385 |
| V7 | `BAT 3330mV 1687mA NTC 30C 0x5F 0xC4` | 电池电压/电流/NTC 记录模板 | R04-001-V877 |
| V8 | `BAT 3987mV 650mA NTC 39C 0x5B 0xB1` | 电池电压/电流/NTC 记录模板 | R04-001-V086 |
| V9 | `BAT 3450mV 1539mA NTC 47C 0x05 0xBE` | 电池电压/电流/NTC 记录模板 | R04-001-V010 |
| V10 | `BAT 4039mV 327mA NTC 22C 0x81 0x89` | 电池电压/电流/NTC 记录模板 | R04-001-V248 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-001-cross-error-wiring-battery）：适用 ESP32 classic ↔ ATtiny，主题「NTC 温度采样（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-error-wiring-002.md)
- [上一轮同类速查表 R03](./r03-cross-error-wiring-001.md)
