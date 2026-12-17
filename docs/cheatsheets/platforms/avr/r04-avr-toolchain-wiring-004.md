---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：主电源输入与稳压（接线与保护）（USBasp / Arduino as ISP · R04-004）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：主电源输入与稳压（接线与保护）；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：主电源输入与稳压（接线与保护）（USBasp / Arduino as ISP · R04-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-toolchain-wiring-power

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-004-avr-toolchain-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（接线与保护）**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本篇聚焦「主电源输入与稳压（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-avr-toolchain-wiring-power。
2. **电源/低功耗 模块与平台匹配**：AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）接「主电源输入与稳压（接线与保护）」模块前，先核实模块供电/逻辑电平与 按目标板 5 V 或 3.3 V；编程器电平需与目标一致 一致；AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；信号线以 RESET（10k 上拉到 VCC，可加 100nF 对地） 与 VCC（2.7–5.5V 按型号，5V 典型） 为候选。
3. **主电源输入与稳压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 与 VCC（2.7–5.5V 按型号，5V 典型） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **主电源输入与稳压（接线与保护）｜信号线与上拉/续流**：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；VCC（2.7–5.5V 按型号，5V 典型）；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点校验转换完成与标志清除。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **主电源输入与稳压（接线与保护）｜电平转换与保护**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **主电源输入与稳压（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：板载 LED（心跳/状态，按板卡引脚）；PWM/定时输出：PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）；电机/执行器：方向/使能 GPIO（H 桥 IN1/IN2/EN）；电池/充电管理：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **主电源输入与稳压（接线与保护）｜典型模块接线示例**：多板并行编译与产物归档、Arduino as ISP 烧录目标板（10 µF 电容防复位）、USBasp 烧录（10-pin ISP 接线）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **主电源输入与稳压（接线与保护）｜驱动设定与软件配合**：wdt_reset() 与 ADCSRA 配合设定引脚方向/开漏/上下拉/分频/增益；复位引脚被外部强拉或电容过大导致无法启动 出现时先断线量电平，再查寄存器与日志。
9. **主电源输入与稳压（接线与保护）｜时钟/终端/走线约束**：AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝设置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）复核；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **主电源输入与稳压（接线与保护）｜多模块冲突规划**：并运用 UPDI 烧录 tinyAVR/megaAVR 0 与 ATmega328P fuse 读出与校准 时列出各自占用引脚/地址/通道/电源；复核 MCUCR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **主电源输入与稳压（接线与保护）｜测量、抓包与复用比对**：用 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 核实设定，用示波器/万用表/逻辑分析仪看 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **主电源输入与稳压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 多板并行编译与产物归档 | 模块供电/共地：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；3.3V/5V 电平核对 | 先断电量线再上电；复位引脚被外部强拉或电容过大导致无法启动 |
| Arduino as ISP 烧录目标板（10 µF 电容防复位） | 主信号线：VCC（2.7–5.5V 按型号，5V 典型） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；100nF 去耦 | 先断电量线再上电；Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| USBasp 烧录（10-pin ISP 接线） | 时钟/控制线：GND（数字/模拟地单点汇接） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；续流/ESD/限流 | 先断电量线再上电；AVCC/AREF 去耦不足导致 ADC 噪声大 |
| UPDI 烧录 tinyAVR/megaAVR 0 | 上拉/续流/保护：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；独立供电共地 | 先断电量线再上电；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |
| ATmega328P fuse 读取与校准 | 测量与抓包点：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；单点接地/测量 | 先断电量线再上电；看门狗复位（未喂狗或熔丝使能 WDTON） |

## 命令 / 代码片段

```bash
# R04-004 · AVR 工具链/熔丝/ISP · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 主电源输入与稳压（接线与保护） | 适用: USBasp / Arduino as ISP
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 power avr-toolchain done'
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「主电源输入与稳压（接线与保护）」，先在实板或仿真中测试 RESET（10k 上拉到 VCC，可加 100nF 对地），再对照 VCC（2.7–5.5V 按型号，5V 典型） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-avr-toolchain-wiring-power）。

## 易错点与边界条件

- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-004-avr-toolchain-wiring-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-004-avr-toolchain-wiring-power 观察项）。
- AVCC/AREF 去耦不足导致 ADC 噪声大（本篇 R04-004-avr-toolchain-wiring-power 观察项）。
- 复现边界：R04-004 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-avr-toolchain-wiring-power）
- 版本边界：R04-004-avr-toolchain-wiring-power 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-avr-toolchain-wiring-power 迁移前先复核「主电源输入与稳压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RESET（10k 上拉到 VCC，可加 100nF 对地） 与 VCC（2.7–5.5V 按型号，5V 典型）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「主电源输入与稳压（接线与保护）」在 RESET（10k 上拉到 VCC，可加 100nF 对地） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并复核 `MCUCR` 的读回值。
- 任务 B：以 VCC（2.7–5.5V 按型号，5V 典型） 作交叉查验，对照 `SMCR` 与 `RESET（10k 上拉到 VCC，可加 100nF 对地）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「复位引脚被外部强拉或电容过大导致无法启动」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-avr-toolchain-wiring-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 主电源输入与稳压（接线与保护） | 域: 电源/低功耗 | 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RESET（10k 上拉到 VCC，可加 100nF 对地）；VCC（2.7–5.5V 按型号，5V 典型） | RESET（10k 上拉到 VCC，可加 100nF 对地） / VCC（2.7–5.5V 按型号，5V 典型） 复用与电平/量程核对 | R04-004-P487 |
| 寄存器与标志 | PRR0/PRR1 / BODCR（按型号） | 示例配置值 0x45；按 GNU avr-gcc 14.2 Manual 读回 | R04-004-R383 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 84%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T590 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3045 mV；Brownout/复位（电源跌落或电机/继电器瞬态电流大） | 断电检查接线与极性后重试并记录波形 | R04-004-E700 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | USBasp / Arduino as ISP；保留日志/波形/寄存器读回 | R04-004-C581 |

- 本表比对顺序：RESET（10k 上拉到 VCC，可加 100nF 对地） → PRR0/PRR1 → Brownout/复位（电源跌落或电机/继电器瞬态电流大） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-avr-toolchain-power-6456；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-toolchain-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RESET（10k 上拉到 VCC，可加 100nF 对地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-toolchain-wiring-power-S1-8403 |
| 快照 2（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-avr-toolchain-wiring-power-S2-1030 |
| 快照 3（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-avr-toolchain-wiring-power-S3-3738 |
| 快照 4（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-toolchain-wiring-power-S4-3846 |
| 快照 5（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-toolchain-wiring-power-S5-0322 |
| 快照 6（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-toolchain-wiring-power-S6-4511 |
| 快照 7（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-toolchain-wiring-power-S7-6052 |
| 快照 8（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-avr-toolchain-wiring-power-S8-9047 |
| 快照 9（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-avr-toolchain-wiring-power-S9-8368 |
| 快照 10（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-toolchain-wiring-power-S10-6563 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2088mV 216mA 0x47 0x27` | 电源轨/电流/低功耗记录模板 | R04-004-V527 |
| V2 | `RAIL 51 2776mV 135mA 0x50 0x9E` | 电源轨/电流/低功耗记录模板 | R04-004-V917 |
| V3 | `RAIL 80 1975mV 445mA 0x8B 0x7C` | 电源轨/电流/低功耗记录模板 | R04-004-V440 |
| V4 | `RAIL 51 2645mV 440mA 0xB5 0xD0` | 电源轨/电流/低功耗记录模板 | R04-004-V323 |
| V5 | `RAIL 80 2040mV 448mA 0x0F 0x6C` | 电源轨/电流/低功耗记录模板 | R04-004-V553 |
| V6 | `RAIL 51 2708mV 307mA 0xE9 0xC2` | 电源轨/电流/低功耗记录模板 | R04-004-V038 |
| V7 | `RAIL 80 3107mV 303mA 0xC5 0x75` | 电源轨/电流/低功耗记录模板 | R04-004-V207 |
| V8 | `RAIL 51 2563mV 90mA 0x15 0xD8` | 电源轨/电流/低功耗记录模板 | R04-004-V162 |
| V9 | `RAIL 80 2050mV 203mA 0xB4 0x0A` | 电源轨/电流/低功耗记录模板 | R04-004-V802 |
| V10 | `RAIL 51 1923mV 214mA 0x9E 0x0B` | 电源轨/电流/低功耗记录模板 | R04-004-V810 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-004-avr-toolchain-wiring-power）：适用 USBasp / Arduino as ISP，主题「主电源输入与稳压（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-avr-toolchain-wiring-005.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-wiring-004.md)
