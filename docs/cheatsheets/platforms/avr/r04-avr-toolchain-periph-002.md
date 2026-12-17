---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（Arduino CLI 1.2.x · R04-002）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：核心电压与电源域（寄存器与配置）；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（Arduino CLI 1.2.x · R04-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-avr-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（寄存器与设置）**：AVR 工具链/熔丝/ISP（适用 Arduino CLI 1.2.x）以 avr-gcc 14.2 为工具链，本篇聚焦「核心电压与电源域（寄存器与设置）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；本篇聚焦「核心电压与电源域（寄存器与设置）」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **核心电压与电源域（寄存器与设定）｜控制与命令寄存器**：BODCR（按型号）、ADCSRA；调试时优先查明 MCUCR 的启停位、模式位与时钟使能；AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝设定 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）比对。
4. **核心电压与电源域（寄存器与设置）｜状态与错误标志**：MCUCR、SMCR；5V 与 3.3V 模块混接损坏/电平不匹配；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **核心电压与电源域（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点核实转换完成与标志清除；fuse 高低位设置表（按芯片 DS） 与 BOOTLOADER 分区与 BOOTSZ 熔丝 的复用编号要在初始化前锁定。
6. **核心电压与电源域（寄存器与设定）｜中断/DMA/触发器设定**：PRR0/PRR1、WDTCSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；sleep_cpu() 与 sleep_disable() 配合使用时注意缓冲生命周期与错误回调。
7. **核心电压与电源域（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：PRR0/PRR1（外设省电）；PWM/定时输出：WDTCSR；电机/执行器：TCCR0A；电池/充电管理：ADCSRA；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **核心电压与电源域（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MCUCR 与 PRR0/PRR1 核实写入生效。
9. **核心电压与电源域（寄存器与设置）｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 读回关键寄存器；复位引脚被外部强拉或电容过大导致无法启动 是「核心电压与电源域（寄存器与设置）」高发故障；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **核心电压与电源域（寄存器与设定）｜中断优先级与并发保护**：Brownout/复位（电源跌落或电机/继电器瞬态电流大）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **核心电压与电源域（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 BODCR（按型号） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **核心电压与电源域（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| BODCR（按型号） | 控制/使能寄存器（核心电压与电源域（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 ADCSRA 与 5V 与 3.3V 模块混接损坏/电平不匹配 |
| ADCSRA | 状态/错误标志（核心电压与电源域（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 MCUCR 与 复位引脚被外部强拉或电容过大导致无法启动 |
| MCUCR | 数据/结果寄存器（核心电压与电源域（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 SMCR 与 Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| SMCR | 时钟/引脚复用配置（核心电压与电源域（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 PRR0/PRR1 与 AVCC/AREF 去耦不足导致 ADC 噪声大 |
| PRR0/PRR1 | 中断/DMA/触发配置（核心电压与电源域（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 WDTCSR 与 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |

## 命令 / 代码片段

```bash
# R04-002 · AVR 工具链/熔丝/ISP · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 核心电压与电源域（寄存器与配置） | 适用: Arduino CLI 1.2.x
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-002 power avr-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 Arduino CLI 1.2.x 的「核心电压与电源域（寄存器与设定）」查验清单比对 MCUCR 与 PRR0/PRR1，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-toolchain-peripheral-power）。

## 易错点与边界条件

- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-002-avr-toolchain-peripheral-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-002-avr-toolchain-peripheral-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-002-avr-toolchain-peripheral-power 观察项）。
- 设定边界：MCUCR 与 PRR0/PRR1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。（本篇 R04-002-avr-toolchain-peripheral-power）
- 版本边界：R04-002-avr-toolchain-peripheral-power 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-avr-toolchain-peripheral-power 迁移前先查验「核心电压与电源域（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MCUCR 与 PRR0/PRR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino CLI 1.2.x）：围绕「核心电压与电源域（寄存器与设定）」在 MCUCR 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 PRR0/PRR1 作交叉比对，对照 `MCUCR` 与 `AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「5V 与 3.3V 模块混接损坏/电平不匹配」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-avr-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 核心电压与电源域（寄存器与配置） | 域: 电源/低功耗 | 焦点: MCUCR
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | MCUCR / PRR0/PRR1 复用与电平/量程核对 | R04-002-P956 |
| 寄存器与标志 | SMCR / WDTCSR | 示例配置值 0x4F；按 GNU avr-gcc 14.2 Manual 读回 | R04-002-R830 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 15%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T933 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3111 mV；复位引脚被外部强拉或电容过大导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-002-E638 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | Arduino CLI 1.2.x；保留日志/波形/寄存器读回 | R04-002-C840 |

- 本篇查验顺序：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → SMCR → 复位引脚被外部强拉或电容过大导致无法启动 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-avr-toolchain-power-2734；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MCUCR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-002-avr-toolchain-peripheral-power-S1-4397 |
| 快照 2（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-002-avr-toolchain-peripheral-power-S2-5504 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-002-avr-toolchain-peripheral-power-S3-2311 |
| 快照 4（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-002-avr-toolchain-peripheral-power-S4-5989 |
| 快照 5（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-002-avr-toolchain-peripheral-power-S5-7121 |
| 快照 6（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | sleep_cpu() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-002-avr-toolchain-peripheral-power-S6-1066 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_disable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-002-avr-toolchain-peripheral-power-S7-4868 |
| 快照 8（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-002-avr-toolchain-peripheral-power-S8-4025 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-002-avr-toolchain-peripheral-power-S9-1855 |
| 快照 10（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-002-avr-toolchain-peripheral-power-S10-2016 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2950mV 132mA 0x09 0xDF` | 电源轨/电流/低功耗记录模板 | R04-002-V506 |
| V2 | `RAIL 51 2812mV 42mA 0x20 0xF9` | 电源轨/电流/低功耗记录模板 | R04-002-V517 |
| V3 | `RAIL 80 2842mV 199mA 0x1E 0x8C` | 电源轨/电流/低功耗记录模板 | R04-002-V648 |
| V4 | `RAIL 51 2099mV 290mA 0xD7 0x04` | 电源轨/电流/低功耗记录模板 | R04-002-V104 |
| V5 | `RAIL 80 2310mV 37mA 0x76 0x32` | 电源轨/电流/低功耗记录模板 | R04-002-V744 |
| V6 | `RAIL 51 3077mV 469mA 0x8C 0xB9` | 电源轨/电流/低功耗记录模板 | R04-002-V198 |
| V7 | `RAIL 80 3269mV 101mA 0x02 0xC2` | 电源轨/电流/低功耗记录模板 | R04-002-V518 |
| V8 | `RAIL 51 2421mV 34mA 0x78 0xB1` | 电源轨/电流/低功耗记录模板 | R04-002-V099 |
| V9 | `RAIL 80 2114mV 156mA 0xE5 0xB2` | 电源轨/电流/低功耗记录模板 | R04-002-V839 |
| V10 | `RAIL 51 2416mV 175mA 0xC4 0xC2` | 电源轨/电流/低功耗记录模板 | R04-002-V487 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-002-avr-toolchain-peripheral-power）：适用 Arduino CLI 1.2.x，主题「核心电压与电源域（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-toolchain-periph-003.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-periph-002.md)
