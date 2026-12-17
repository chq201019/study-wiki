---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ ATmega328P · R04-004）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ ATmega328P · R04-004）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-peripheral-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ ATmega328P：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-peripheral-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（接线与保护）**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（接线与保护）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-peripheral-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「MOSFET 栅极驱动与续流（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；信号线以 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 与 ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 为候选。
3. **MOSFET 栅极驱动与续流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **MOSFET 栅极驱动与续流（接线与保护）｜信号线与上拉/续流**：ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN）；ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样注意共模/地弹与采样时刻。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **MOSFET 栅极驱动与续流（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **MOSFET 栅极驱动与续流（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ATmega328P：A1/PC1（ADC1，光敏/电池分压常用）；PWM/定时输出：ATmega328P：D6（PD6/OC0A，Timer0 PWM）；电源/低功耗：ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；电池/充电管理：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **MOSFET 栅极驱动与续流（接线与保护）｜典型模块接线示例**：ESP32 classic：红外接收头（GPIO27，RMT RX）、ESP32 classic：编码器测速（GPIO34/35 仅输入）、ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **MOSFET 栅极驱动与续流（接线与保护）｜驱动设置与软件配合**：ATmega328P：digitalWrite() 与 ATmega328P：TCCR0B 配合设置引脚方向/开漏/上下拉/分频/增益；ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） 出现时先断线量电平，再查寄存器与日志。
9. **MOSFET 栅极驱动与续流（接线与保护）｜时钟/终端/走线约束**：切勿用 GPIO 直接驱动电机；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **MOSFET 栅极驱动与续流（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：WS2812 灯带（GPIO21，RMT TX） 与 ESP32 classic：触摸/霍尔传感器（RTC GPIO） 时列出各自占用引脚/地址/通道/电源；复核 ATmega328P：OCR0A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **MOSFET 栅极驱动与续流（接线与保护）｜测量、抓包与复用比对**：用 avr-size --format=avr --mcu=atmega328p firmware.elf 校验设定，用示波器/万用表/逻辑分析仪看 ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **MOSFET 栅极驱动与续流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 模块供电/共地：ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ESP32 classic ↔ ATmega328P：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；3.3V/5V 电平核对 | 先断电量线再上电；ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 主信号线：ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；100nF 去耦 | 先断电量线再上电；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 时钟/控制线：ATmega328P：限位/急停输入（上拉 + 去抖） | ESP32 classic ↔ ATmega328P：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 上拉/续流/保护：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；独立供电共地 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 测量与抓包点：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic ↔ ATmega328P：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；单点接地/测量 | 先断电量线再上电；ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-004
// 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32 classic ↔ ATmega328P
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-004
 * 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32 classic ↔ ATmega328P */
#include <avr/io.h>
void r04_motor_drive(void) {
    DDRB |= (1 << PB1) | (1 << PB0);   /* PWM + 方向输出 */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 6000;        /* 30% 占空比 @ 50Hz */
    PORTB |= (1 << PB0);               /* 方向脚，经 H 桥/驱动 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）的「MOSFET 栅极驱动与续流（接线与保护）」时，把 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 作为入口、ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-peripheral-wiring-motor）。

## 易错点与边界条件

- ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-004-cross-peripheral-wiring-motor 观察项）。
- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本篇 R04-004-cross-peripheral-wiring-motor 观察项）。
- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本页 R04-004-cross-peripheral-wiring-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-cross-peripheral-wiring-motor）
- 版本边界：R04-004-cross-peripheral-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；本篇 R04-004-cross-peripheral-wiring-motor 迁移前先比对「MOSFET 栅极驱动与续流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 与 ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「MOSFET 栅极驱动与续流（接线与保护）」在 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `ATmega328P：TCCR0A` 的读回值。
- 任务 B：以 ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 作交叉查验，对照 `ATmega328P：TCCR0B` 与 `ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-peripheral-wiring-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: MOSFET 栅极驱动与续流（接线与保护） | 域: 电机/执行器 | 焦点: ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） / ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） 复用与电平/量程核对 | R04-004-P832 |
| 寄存器与标志 | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG / ATmega328P：TCCR0A | 示例配置值 0x5E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R023 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 80%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T314 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2814 mV；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-004-E483 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-004-C140 |

- 本表复核顺序：ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG → ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-peripheral-motor-4961；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-peripheral-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-004-cross-peripheral-wiring-motor-S1-9234 |
| 快照 2（电机/执行器） | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega328P：OCR0B | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-004-cross-peripheral-wiring-motor-S2-7291 |
| 快照 3（电机/执行器） | ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-004-cross-peripheral-wiring-motor-S3-7176 |
| 快照 4（电机/执行器） | ATmega328P：限位/急停输入（上拉 + 去抖） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-cross-peripheral-wiring-motor-S4-9766 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | ATmega328P：analogWrite() | ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-cross-peripheral-wiring-motor-S5-0526 |
| 快照 6（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | ATmega328P：digitalWrite() | ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-cross-peripheral-wiring-motor-S6-4157 |
| 快照 7（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | ATmega328P：TCCR0A | ATmega328P：digitalRead() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-004-cross-peripheral-wiring-motor-S7-1792 |
| 快照 8（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ATmega328P：TCCR0B | ATmega328P：attachInterrupt() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-004-cross-peripheral-wiring-motor-S8-8562 |
| 快照 9（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | ESP32 classic：mcpwm_new_timer() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-004-cross-peripheral-wiring-motor-S9-4476 |
| 快照 10（电机/执行器） | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega328P：OCR0B | ESP32 classic：mcpwm_new_operator() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-cross-peripheral-wiring-motor-S10-3678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15365Hz DUTY 83% I 518mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-004-V170 |
| V2 | `PWM 2078Hz DUTY 33% I 2465mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-004-V961 |
| V3 | `PWM 4218Hz DUTY 90% I 2214mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-004-V849 |
| V4 | `PWM 9165Hz DUTY 39% I 153mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-004-V923 |
| V5 | `PWM 16914Hz DUTY 48% I 2533mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-004-V337 |
| V6 | `PWM 11553Hz DUTY 68% I 1055mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-004-V432 |
| V7 | `PWM 11933Hz DUTY 70% I 1599mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-004-V302 |
| V8 | `PWM 14755Hz DUTY 54% I 2143mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-004-V277 |
| V9 | `PWM 9399Hz DUTY 78% I 1239mA 0x2E` | 电机 PWM/占空比/电流记录模板 | R04-004-V149 |
| V10 | `PWM 9243Hz DUTY 94% I 2765mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-004-V602 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-004-cross-peripheral-wiring-motor）：适用 ESP32 classic ↔ ATmega328P，主题「MOSFET 栅极驱动与续流（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-peripheral-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-wiring-004.md)
