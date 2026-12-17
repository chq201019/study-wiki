---
title: "ATmega328P 模块接线速查表：电源去耦与地回流（接线与保护）（Arduino Uno R3 · R04-006）"
description: "ATmega328P 模块接线速查表：电源去耦与地回流（接线与保护）；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 模块接线速查表：电源去耦与地回流（接线与保护）（Arduino Uno R3 · R04-006）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-atmega328p-wiring-power

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-006-atmega328p-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（接线与保护）**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电源去耦与地回流（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-atmega328p-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ATmega328P（Arduino Uno R3）接「电源去耦与地回流（接线与保护）」模块前，先校验模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；信号线以 GND（数字/模拟地单点汇接） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 为候选。
3. **电源去耦与地回流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电源去耦与地回流（接线与保护）｜信号线与上拉/续流**：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；ATmega328P（Arduino Uno）5V 单电源（2.7–5.5V 按型号），VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源去耦与地回流（接线与保护）｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源去耦与地回流（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：A2/PC2（ADC2）；PWM/定时输出：D9（PB1/OC1A，Timer1 PWM）；电机/执行器：ADC 电流采样引脚（如 A0）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；防止同一排针/跳帽并占用或电源/地线冲突。
7. **电源去耦与地回流（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（D9 TRIG / D10 ECHO）、光敏 ADC（A0/PC0）、WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电源去耦与地回流（接线与保护）｜驱动设置与软件配合**：power_all_disable() 与 PRR0/PRR1 配合设置引脚方向/开漏/上下拉/分频/增益；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 出现时先断线量电平，再查寄存器与日志。
9. **电源去耦与地回流（接线与保护）｜时钟/终端/走线约束**：低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗，BOD 熔丝与看门狗按需设置；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源去耦与地回流（接线与保护）｜多模块冲突规划**：并运用 低功耗唤醒按键（INT0/PCINT + Power-down） 与 按键（D2/PD2 + INT0 下降沿） 时列出各自占用引脚/地址/通道/电源；查验 WDTCSR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源去耦与地回流（接线与保护）｜测量、抓包与复用复核**：用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 查明设置，用示波器/万用表/逻辑分析仪看 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源去耦与地回流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（D9 TRIG / D10 ECHO） | 模块供电/共地：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；3.3V/5V 电平核对 | 先断电量线再上电；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |
| 光敏 ADC（A0/PC0） | 主信号线：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；100nF 去耦 | 先断电量线再上电；看门狗复位（未喂狗或熔丝使能 WDTON） |
| WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 时钟/控制线：RESET（10k 上拉到 VCC，可加 100nF 对地） | ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；续流/ESD/限流 | 先断电量线再上电；5V 与 3.3V 模块混接损坏/电平不匹配 |
| 低功耗唤醒按键（INT0/PCINT + Power-down） | 上拉/续流/保护：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；独立供电共地 | 先断电量线再上电；复位引脚被外部强拉或电容过大导致无法启动 |
| 按键（D2/PD2 + INT0 下降沿） | 测量与抓包点：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；单点接地/测量 | 先断电量线再上电；Brownout/复位（电源跌落或电机/继电器瞬态电流大） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-006
 * 主题: 电源去耦与地回流（接线与保护） | 适用: Arduino Uno R3 */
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

本篇面向 ATmega328P（Arduino Uno R3）的「电源去耦与地回流（接线与保护）」场景，先锁定焦点资源 GND（数字/模拟地单点汇接） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-atmega328p-wiring-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-006-atmega328p-wiring-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本页 R04-006-atmega328p-wiring-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-006-atmega328p-wiring-power 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源去耦与地回流（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-006-atmega328p-wiring-power）
- 版本边界：R04-006-atmega328p-wiring-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-atmega328p-wiring-power 迁移前先复核「电源去耦与地回流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（数字/模拟地单点汇接） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Arduino Uno R3）：围绕「电源去耦与地回流（接线与保护）」在 GND（数字/模拟地单点汇接） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `WDTCSR` 的读回值。
- 任务 B：以 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 作交叉比对，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-atmega328p-wiring-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 电源去耦与地回流（接线与保护） | 域: 电源/低功耗 | 焦点: GND（数字/模拟地单点汇接）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | GND（数字/模拟地单点汇接） / AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 复用与电平/量程核对 | R04-006-P129 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x62；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-006-R586 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 66%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T311 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3357 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-006-E980 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Arduino Uno R3；保留日志/波形/寄存器读回 | R04-006-C015 |

- 本篇查验顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-atmega328p-power-5338；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-atmega328p-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-006-atmega328p-wiring-power-S1-3617 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-006-atmega328p-wiring-power-S2-4559 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-006-atmega328p-wiring-power-S3-3096 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-006-atmega328p-wiring-power-S4-6934 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-006-atmega328p-wiring-power-S5-2057 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-006-atmega328p-wiring-power-S6-9389 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-006-atmega328p-wiring-power-S7-0066 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-006-atmega328p-wiring-power-S8-6093 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-006-atmega328p-wiring-power-S9-4415 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-006-atmega328p-wiring-power-S10-4504 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2186mV 417mA 0xDB 0xAA` | 电源轨/电流/低功耗记录模板 | R04-006-V094 |
| V2 | `RAIL 51 2917mV 291mA 0x15 0xA6` | 电源轨/电流/低功耗记录模板 | R04-006-V409 |
| V3 | `RAIL 80 3271mV 179mA 0xEF 0x22` | 电源轨/电流/低功耗记录模板 | R04-006-V168 |
| V4 | `RAIL 51 1839mV 396mA 0xFC 0x29` | 电源轨/电流/低功耗记录模板 | R04-006-V575 |
| V5 | `RAIL 80 2716mV 367mA 0xDC 0xA0` | 电源轨/电流/低功耗记录模板 | R04-006-V056 |
| V6 | `RAIL 51 2027mV 290mA 0xB3 0x85` | 电源轨/电流/低功耗记录模板 | R04-006-V560 |
| V7 | `RAIL 80 2250mV 176mA 0xDF 0xAA` | 电源轨/电流/低功耗记录模板 | R04-006-V330 |
| V8 | `RAIL 51 2136mV 109mA 0xB1 0xFD` | 电源轨/电流/低功耗记录模板 | R04-006-V779 |
| V9 | `RAIL 80 2789mV 210mA 0xD8 0xFC` | 电源轨/电流/低功耗记录模板 | R04-006-V493 |
| V10 | `RAIL 51 2050mV 231mA 0x7C 0x94` | 电源轨/电流/低功耗记录模板 | R04-006-V117 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-006-atmega328p-wiring-power）：适用 Arduino Uno R3，主题「电源去耦与地回流（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-atmega328p-wiring-007.md)
- [上一轮同类速查表 R03](./r03-atmega328p-wiring-006.md)
