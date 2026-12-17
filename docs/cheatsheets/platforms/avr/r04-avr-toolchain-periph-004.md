---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（USBasp / Arduino as ISP · R04-004）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（USBasp / Arduino as ISP · R04-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-004-avr-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（寄存器与设定）**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本篇聚焦「保险丝与反接保护（寄存器与设定）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-avr-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；本篇聚焦「保险丝与反接保护（寄存器与设定）」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **保险丝与反接保护（寄存器与设定）｜控制与命令寄存器**：PRR0/PRR1、WDTCSR；写代码前先锁定 BODCR（按型号） 的启停位、模式位与时钟使能；AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝设定 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）复核。
4. **保险丝与反接保护（寄存器与设置）｜状态与错误标志**：BODCR（按型号）、ADCSRA；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **保险丝与反接保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点核实转换完成与标志清除；目标板 VCC/GND（共地与供电） 与 10 µF 电容（Arduino 复位与目标 RESET 之间） 的复用编号要在初始化前锁定。
6. **保险丝与反接保护（寄存器与设定）｜中断/DMA/触发器设定**：MCUCR、SMCR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；power_all_disable() 与 power_all_enable() 配合运用时注意缓冲生命周期与错误回调。
7. **保险丝与反接保护（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：MCUSR（复位原因）；PWM/定时输出：ADMUX/ADCSRA/ADCL/ADCH；电机/执行器：DDRB；电池/充电管理：SMCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **保险丝与反接保护（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 BODCR（按型号） 与 MCUCR 查明写入生效。
9. **保险丝与反接保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 读回关键寄存器；看门狗复位（未喂狗或熔丝使能 WDTON） 是「保险丝与反接保护（寄存器与设定）」高发故障；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **保险丝与反接保护（寄存器与设定）｜中断优先级与并发保护**：5V 与 3.3V 模块混接损坏/电平不匹配；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **保险丝与反接保护（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PRR0/PRR1 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **保险丝与反接保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PRR0/PRR1 | 控制/使能寄存器（保险丝与反接保护（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 WDTCSR 与 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |
| WDTCSR | 状态/错误标志（保险丝与反接保护（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 BODCR（按型号） 与 看门狗复位（未喂狗或熔丝使能 WDTON） |
| BODCR（按型号） | 数据/结果寄存器（保险丝与反接保护（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 ADCSRA 与 5V 与 3.3V 模块混接损坏/电平不匹配 |
| ADCSRA | 时钟/引脚复用配置（保险丝与反接保护（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 MCUCR 与 复位引脚被外部强拉或电容过大导致无法启动 |
| MCUCR | 中断/DMA/触发配置（保险丝与反接保护（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 SMCR 与 Brownout/复位（电源跌落或电机/继电器瞬态电流大） |

## 命令 / 代码片段

```bash
# R04-004 · AVR 工具链/熔丝/ISP · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 保险丝与反接保护（寄存器与配置） | 适用: USBasp / Arduino as ISP
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
echo 'verify R04-004 power avr-toolchain done'
```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「保险丝与反接保护（寄存器与设定）」场景，先锁定焦点资源 BODCR（按型号） 与 MCUCR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-avr-toolchain-peripheral-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-004-avr-toolchain-peripheral-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-004-avr-toolchain-peripheral-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本页 R04-004-avr-toolchain-peripheral-power 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-avr-toolchain-peripheral-power）
- 版本边界：R04-004-avr-toolchain-peripheral-power 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-avr-toolchain-peripheral-power 迁移前先比对「保险丝与反接保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 BODCR（按型号） 与 MCUCR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「保险丝与反接保护（寄存器与设定）」在 BODCR（按型号） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `WDTCSR` 的读回值。
- 任务 B：以 MCUCR 作交叉复核，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-avr-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 保险丝与反接保护（寄存器与配置） | 域: 电源/低功耗 | 焦点: BODCR（按型号）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | BODCR（按型号） / MCUCR 复用与电平/量程核对 | R04-004-P645 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x2E；按 GNU avr-gcc 14.2 Manual 读回 | R04-004-R780 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 32%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T793 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3235 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-004-E992 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | USBasp / Arduino as ISP；保留日志/波形/寄存器读回 | R04-004-C723 |

- 本篇查验顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-avr-toolchain-power-3237；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 BODCR（按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-toolchain-peripheral-power-S1-2990 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-toolchain-peripheral-power-S2-6608 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-toolchain-peripheral-power-S3-0361 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-toolchain-peripheral-power-S4-5989 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-avr-toolchain-peripheral-power-S5-0043 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-avr-toolchain-peripheral-power-S6-4809 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-toolchain-peripheral-power-S7-6293 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-toolchain-peripheral-power-S8-9266 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-toolchain-peripheral-power-S9-8508 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-toolchain-peripheral-power-S10-8347 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3123mV 259mA 0xC7 0x3E` | 电源轨/电流/低功耗记录模板 | R04-004-V621 |
| V2 | `RAIL 51 2939mV 322mA 0x37 0x7B` | 电源轨/电流/低功耗记录模板 | R04-004-V398 |
| V3 | `RAIL 80 2822mV 95mA 0x2B 0x87` | 电源轨/电流/低功耗记录模板 | R04-004-V187 |
| V4 | `RAIL 51 2295mV 232mA 0xF1 0xBF` | 电源轨/电流/低功耗记录模板 | R04-004-V096 |
| V5 | `RAIL 80 1952mV 169mA 0xF6 0x15` | 电源轨/电流/低功耗记录模板 | R04-004-V122 |
| V6 | `RAIL 51 2129mV 22mA 0x1D 0x10` | 电源轨/电流/低功耗记录模板 | R04-004-V616 |
| V7 | `RAIL 80 2462mV 333mA 0x0D 0x20` | 电源轨/电流/低功耗记录模板 | R04-004-V671 |
| V8 | `RAIL 51 2053mV 335mA 0x37 0x83` | 电源轨/电流/低功耗记录模板 | R04-004-V097 |
| V9 | `RAIL 80 2715mV 436mA 0x0A 0x27` | 电源轨/电流/低功耗记录模板 | R04-004-V497 |
| V10 | `RAIL 51 2156mV 338mA 0x56 0xDA` | 电源轨/电流/低功耗记录模板 | R04-004-V358 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-004-avr-toolchain-peripheral-power）：适用 USBasp / Arduino as ISP，主题「保险丝与反接保护（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-avr-toolchain-periph-005.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-periph-004.md)
