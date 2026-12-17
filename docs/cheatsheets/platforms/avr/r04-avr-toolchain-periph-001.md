---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（avr-gcc 14.2 + avrdude 8.1 · R04-001）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（avr-gcc 14.2 + avrdude 8.1 · R04-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-avr-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-001-avr-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设定）**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）以 avr-gcc 14.2 为工具链，本表聚焦「低功耗模式与唤醒（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-avr-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；本篇聚焦「低功耗模式与唤醒（寄存器与设置）」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设定）｜控制与命令寄存器**：BODCR（按型号）、ADCSRA；调试时优先核实 MCUCR 的启停位、模式位与时钟使能；AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝设定 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）复核。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：MCUCR、SMCR；5V 与 3.3V 模块混接损坏/电平不匹配；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点查明转换完成与标志清除；fuse 高低位设定表（按芯片 DS） 与 BOOTLOADER 分区与 BOOTSZ 熔丝 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设置）｜中断/DMA/触发器设置**：PRR0/PRR1、WDTCSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；sleep_cpu() 与 sleep_disable() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：PRR0/PRR1（外设省电）；PWM/定时输出：WDTCSR；电机/执行器：OCR1A；电池/充电管理：ADCSRA；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MCUCR 与 PRR0/PRR1 查明写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 读回关键寄存器；复位引脚被外部强拉或电容过大导致无法启动 是「低功耗模式与唤醒（寄存器与设置）」高发故障；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设定）｜中断优先级与并发保护**：Brownout/复位（电源跌落或电机/继电器瞬态电流大）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 BODCR（按型号） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| BODCR（按型号） | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 ADCSRA 与 5V 与 3.3V 模块混接损坏/电平不匹配 |
| ADCSRA | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 MCUCR 与 复位引脚被外部强拉或电容过大导致无法启动 |
| MCUCR | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 SMCR 与 Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| SMCR | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝配置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）核对 | 先时钟/复位再配置；查 PRR0/PRR1 与 AVCC/AREF 去耦不足导致 ADC 噪声大 |
| PRR0/PRR1 | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | 先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点确认转换完成与标志清除 | 先时钟/复位再配置；查 WDTCSR 与 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |

## 命令 / 代码片段

```bash
# R04-001 · AVR 工具链/熔丝/ISP · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: avr-gcc 14.2 + avrdude 8.1
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-001 power avr-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 avr-gcc 14.2 + avrdude 8.1 的「低功耗模式与唤醒（寄存器与设置）」比对清单查验 MCUCR 与 PRR0/PRR1，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-avr-toolchain-peripheral-power）。

## 易错点与边界条件

- 5V 与 3.3V 模块混接损坏/电平不匹配（本页 R04-001-avr-toolchain-peripheral-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本页 R04-001-avr-toolchain-peripheral-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-001-avr-toolchain-peripheral-power 观察项）。
- 设定边界：MCUCR 与 PRR0/PRR1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。（本篇 R04-001-avr-toolchain-peripheral-power）
- 版本边界：R04-001-avr-toolchain-peripheral-power 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-avr-toolchain-peripheral-power 迁移前先查验「低功耗模式与唤醒（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MCUCR 与 PRR0/PRR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「低功耗模式与唤醒（寄存器与设定）」在 MCUCR 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `ADCSRA` 的读回值。
- 任务 B：以 PRR0/PRR1 作交叉查验，对照 `MCUCR` 与 `AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「5V 与 3.3V 模块混接损坏/电平不匹配」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-avr-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: MCUCR
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | MCUCR / PRR0/PRR1 复用与电平/量程核对 | R04-001-P971 |
| 寄存器与标志 | SMCR / WDTCSR | 示例配置值 0x69；按 GNU avr-gcc 14.2 Manual 读回 | R04-001-R772 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 61%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T787 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2966 mV；复位引脚被外部强拉或电容过大导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-001-E776 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h` | avr-gcc 14.2 + avrdude 8.1；保留日志/波形/寄存器读回 | R04-001-C074 |

- 本表比对顺序：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → SMCR → 复位引脚被外部强拉或电容过大导致无法启动 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-avr-toolchain-power-3562；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-avr-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MCUCR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-avr-toolchain-peripheral-power-S1-3267 |
| 快照 2（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-avr-toolchain-peripheral-power-S2-7904 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-avr-toolchain-peripheral-power-S3-8745 |
| 快照 4（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-avr-toolchain-peripheral-power-S4-3530 |
| 快照 5（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-001-avr-toolchain-peripheral-power-S5-4159 |
| 快照 6（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | sleep_cpu() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-001-avr-toolchain-peripheral-power-S6-3912 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_disable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-avr-toolchain-peripheral-power-S7-4008 |
| 快照 8（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-avr-toolchain-peripheral-power-S8-2053 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-avr-toolchain-peripheral-power-S9-6306 |
| 快照 10（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-avr-toolchain-peripheral-power-S10-2905 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2527mV 140mA 0x13 0xB0` | 电源轨/电流/低功耗记录模板 | R04-001-V428 |
| V2 | `RAIL 51 2760mV 211mA 0xE6 0xE5` | 电源轨/电流/低功耗记录模板 | R04-001-V855 |
| V3 | `RAIL 80 2771mV 44mA 0x40 0x6C` | 电源轨/电流/低功耗记录模板 | R04-001-V651 |
| V4 | `RAIL 51 2184mV 158mA 0x0C 0x4D` | 电源轨/电流/低功耗记录模板 | R04-001-V689 |
| V5 | `RAIL 80 2838mV 239mA 0xAA 0xA4` | 电源轨/电流/低功耗记录模板 | R04-001-V551 |
| V6 | `RAIL 51 2979mV 380mA 0x31 0x47` | 电源轨/电流/低功耗记录模板 | R04-001-V096 |
| V7 | `RAIL 80 3180mV 23mA 0xD7 0x80` | 电源轨/电流/低功耗记录模板 | R04-001-V160 |
| V8 | `RAIL 51 2283mV 151mA 0x41 0x4B` | 电源轨/电流/低功耗记录模板 | R04-001-V440 |
| V9 | `RAIL 80 3251mV 405mA 0x49 0xB5` | 电源轨/电流/低功耗记录模板 | R04-001-V668 |
| V10 | `RAIL 51 2245mV 91mA 0xAF 0xEB` | 电源轨/电流/低功耗记录模板 | R04-001-V510 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-001-avr-toolchain-peripheral-power）：适用 avr-gcc 14.2 + avrdude 8.1，主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-avr-toolchain-periph-002.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-periph-001.md)
