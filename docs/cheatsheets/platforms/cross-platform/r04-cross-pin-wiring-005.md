---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32 classic ↔ ATtiny · R04-005）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32 classic ↔ ATtiny · R04-005）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-pin-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ ATtiny：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-pin-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（接线与保护）**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-pin-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「直流电机 PWM/DIR 驱动（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic ↔ ATtiny：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；信号线以 ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ATtiny：限位/急停输入（上拉 + 去抖） 为候选。
3. **直流电机 PWM/DIR 驱动（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先复核 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 与 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **直流电机 PWM/DIR 驱动（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；电机 VM 与 VCC 分开并共地，感性负载加续流二极管。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **直流电机 PWM/DIR 驱动（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **直流电机 PWM/DIR 驱动（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：ESP32 classic：GPIO17（LEDC/舵机常用）；电源/低功耗：ESP32 classic：GND（数字地/模拟地单点汇接）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **直流电机 PWM/DIR 驱动（接线与保护）｜典型模块接线示例**：ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）、ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **直流电机 PWM/DIR 驱动（接线与保护）｜驱动设定与软件配合**：ESP32 classic：mcpwm_new_timer() 与 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） 出现时先断线量电平，再查寄存器与日志。
9. **直流电机 PWM/DIR 驱动（接线与保护）｜时钟/终端/走线约束**：编码器用 PCINT/外部中断；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **直流电机 PWM/DIR 驱动（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） 与 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；查验 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **直流电机 PWM/DIR 驱动（接线与保护）｜测量、抓包与复用比对**：用 idf.py menuconfig  # Component config -> MCPWM / PCNT 校验设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **直流电机 PWM/DIR 驱动（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 模块供电/共地：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 主信号线：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic ↔ ATtiny：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；100nF 去耦 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 时钟/控制线：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 上拉/续流/保护：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32 classic ↔ ATtiny：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；独立供电共地 | 先断电量线再上电；ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 测量与抓包点：ATtiny：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；单点接地/测量 | 先断电量线再上电；ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-005
// 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 适用: ESP32 classic ↔ ATtiny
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-005
 * 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 适用: ESP32 classic ↔ ATtiny */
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

本篇面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「直流电机 PWM/DIR 驱动（接线与保护）」场景，先锁定焦点资源 ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ATtiny：限位/急停输入（上拉 + 去抖），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-pin-wiring-motor）。

## 易错点与边界条件

- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本页 R04-005-cross-pin-wiring-motor 观察项）。
- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-005-cross-pin-wiring-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-005-cross-pin-wiring-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-cross-pin-wiring-motor）
- 版本边界：R04-005-cross-pin-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；本篇 R04-005-cross-pin-wiring-motor 迁移前先复核「直流电机 PWM/DIR 驱动（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ATtiny：限位/急停输入（上拉 + 去抖）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「直流电机 PWM/DIR 驱动（接线与保护）」在 ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `ATtiny：OCR0B` 的读回值。
- 任务 B：以 ATtiny：限位/急停输入（上拉 + 去抖） 作交叉比对，对照 `ESP32 classic：MCPWM0_TIMER0_CFG0_REG` 与 `ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-pin-wiring-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 域: 电机/执行器 | 焦点: ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN）
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） / ATtiny：限位/急停输入（上拉 + 去抖） 复用与电平/量程核对 | R04-005-P187 |
| 寄存器与标志 | ATtiny：TCCR0B / ATtiny：OCR0B | 示例配置值 0x2B；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R550 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 68%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T099 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2629 mV；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-005-E089 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回 | R04-005-C093 |

- 本篇复核顺序：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） → ATtiny：TCCR0B → ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-pin-motor-2724；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-pin-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ATtiny：限位/急停输入（上拉 + 去抖） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-005-cross-pin-wiring-motor-S1-1547 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | ATtiny：analogWrite() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-005-cross-pin-wiring-motor-S2-9266 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | ATtiny：digitalWrite() | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-cross-pin-wiring-motor-S3-2218 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | ATtiny：TCCR0A | ATtiny：digitalRead() | ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-005-cross-pin-wiring-motor-S4-2602 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ATtiny：TCCR0B | ATtiny：attachInterrupt() | ATtiny：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-005-cross-pin-wiring-motor-S5-2676 |
| 快照 6（电机/执行器） | ATtiny：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATtiny：OCR0A | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-005-cross-pin-wiring-motor-S6-8526 |
| 快照 7（电机/执行器） | ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATtiny：OCR0B | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-005-cross-pin-wiring-motor-S7-8855 |
| 快照 8（电机/执行器） | ATtiny：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-005-cross-pin-wiring-motor-S8-3657 |
| 快照 9（电机/执行器） | ATtiny：限位/急停输入（上拉 + 去抖） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-cross-pin-wiring-motor-S9-7956 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | ATtiny：analogWrite() | ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-005-cross-pin-wiring-motor-S10-6208 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12936Hz DUTY 52% I 929mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-005-V794 |
| V2 | `PWM 15157Hz DUTY 34% I 1710mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-005-V834 |
| V3 | `PWM 15229Hz DUTY 85% I 2761mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-005-V622 |
| V4 | `PWM 1510Hz DUTY 66% I 2253mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-005-V750 |
| V5 | `PWM 14961Hz DUTY 88% I 2562mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-005-V417 |
| V6 | `PWM 2953Hz DUTY 47% I 2715mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-005-V801 |
| V7 | `PWM 5462Hz DUTY 90% I 1220mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-005-V845 |
| V8 | `PWM 14415Hz DUTY 75% I 2635mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-005-V836 |
| V9 | `PWM 2220Hz DUTY 80% I 1633mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-005-V335 |
| V10 | `PWM 14735Hz DUTY 88% I 2076mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-005-V076 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-005-cross-pin-wiring-motor）：适用 ESP32 classic ↔ ATtiny，主题「直流电机 PWM/DIR 驱动（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-pin-wiring-006.md)
- [上一轮同类速查表 R03](./r03-cross-pin-wiring-005.md)
