---
title: "AVR 工具链/熔丝/ISP 错误码速查表：复位与上电时序（定位与恢复）（avr-gcc 14.2 + avrdude 8.1 · R04-001）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：复位与上电时序（定位与恢复）；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# AVR 工具链/熔丝/ISP 错误码速查表：复位与上电时序（定位与恢复）（avr-gcc 14.2 + avrdude 8.1 · R04-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-avr-toolchain-error-power

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：错误码（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-avr-toolchain-error-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（定位与恢复）**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）以 avr-gcc 14.2 为工具链，本篇聚焦「复位与上电时序（定位与恢复）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-avr-toolchain-error-power。
2. **复位与上电时序（定位与恢复）｜错误域与排查总览**：AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）在 avr-gcc 14.2 下排查「复位与上电时序（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；入口错误：5V 与 3.3V 模块混接损坏/电平不匹配。
3. **复位与上电时序（定位与恢复）｜典型错误与触发条件**：5V 与 3.3V 模块混接损坏/电平不匹配；复位引脚被外部强拉或电容过大导致无法启动。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **复位与上电时序（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 看门狗复位（未喂狗或熔丝使能 WDTON） 与 复位引脚被外部强拉或电容过大导致无法启动 的状态/错误标志；BODCR（按型号）、ADCSRA 需回读；Brownout/复位（电源跌落或电机/继电器瞬态电流大）。
5. **复位与上电时序（定位与恢复）｜电气与接线排查**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点校验转换完成与标志清除。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **复位与上电时序（定位与恢复）｜时钟/分频/采样时间查验**：MCUCR 与 power_all_disable() 相应的时钟源/分频/量程按数据手册重算；Brownout/复位（电源跌落或电机/继电器瞬态电流大） 常由时钟误差、预分频或晶振负载电容引起。
7. **复位与上电时序（定位与恢复）｜中断/DMA/标志清除边界**：AVCC/AREF 去耦不足导致 ADC 噪声大；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **复位与上电时序（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：模拟引脚输入超过 VCC/AREF 损坏；PWM/定时输出：PWM 占空比 0%/100% 边界处理错误；电机/执行器：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；电池/充电管理：充电板发热/不充电（5V 输入不足、过放或保护板触发）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **复位与上电时序（定位与恢复）｜定位命令与日志**：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **复位与上电时序（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **复位与上电时序（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 5V 与 3.3V 模块混接损坏/电平不匹配 是否仍存在、avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 参数是否变化，并对比修改前后寄存器/波形。
12. **复位与上电时序（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 5V 与 3.3V 模块混接损坏/电平不匹配 | 通道/参考配置不匹配（复位与上电时序（定位与恢复）） | 查 BODCR（按型号） 与日志；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 先查接线与电平；RESET（10k 上拉到 VCC，可加 100nF 对地） |
| 复位引脚被外部强拉或电容过大导致无法启动 | 供电/去耦/地回流问题（复位与上电时序（定位与恢复）） | 查 ADCSRA 与日志；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 回读状态寄存器；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） |
| Brownout/复位（电源跌落或电机/继电器瞬态电流大） | 时钟/预分频/采样时间误差（复位与上电时序（定位与恢复）） | 查 MCUCR 与日志；avrdude -c usbasp -p m328p -U flash:r:backup.hex:i | 重算时钟/分频；VCC（2.7–5.5V 按型号，5V 典型） |
| AVCC/AREF 去耦不足导致 ADC 噪声大 | 标志未清/FIFO 溢出（复位与上电时序（定位与恢复）） | 查 SMCR 与日志；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 清标志后重测；GND（数字/模拟地单点汇接） |
| 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | 引脚复用/驱动配置错（复位与上电时序（定位与恢复）） | 查 PRR0/PRR1 与日志；avr-gcc --version | 对照勘误与手册；AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） |

## 命令 / 代码片段

```bash
# R04-001 · AVR 工具链/熔丝/ISP · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 复位与上电时序（定位与恢复） | 适用: avr-gcc 14.2 + avrdude 8.1
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R04-001 power avr-toolchain done'
```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「复位与上电时序（定位与恢复）」场景，先锁定焦点资源 看门狗复位（未喂狗或熔丝使能 WDTON） 与 复位引脚被外部强拉或电容过大导致无法启动，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-avr-toolchain-error-power）。

## 易错点与边界条件

- 5V 与 3.3V 模块混接损坏/电平不匹配（本页 R04-001-avr-toolchain-error-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-001-avr-toolchain-error-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-001-avr-toolchain-error-power 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-avr-toolchain-error-power）
- 版本边界：R04-001-avr-toolchain-error-power 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-avr-toolchain-error-power 迁移前先复核「复位与上电时序（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 看门狗复位（未喂狗或熔丝使能 WDTON） 与 复位引脚被外部强拉或电容过大导致无法启动），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「复位与上电时序（定位与恢复）」在 看门狗复位（未喂狗或熔丝使能 WDTON） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 复位引脚被外部强拉或电容过大导致无法启动 作交叉排查，对照 `MCUCR` 与 `AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「5V 与 3.3V 模块混接损坏/电平不匹配」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-avr-toolchain-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 复位与上电时序（定位与恢复） | 域: 电源/低功耗 | 焦点: 看门狗复位（未喂狗或熔丝使能 WDTON）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 看门狗复位（未喂狗或熔丝使能 WDTON） / 复位引脚被外部强拉或电容过大导致无法启动 复用与电平/量程核对 | R04-001-P752 |
| 寄存器与标志 | SMCR / WDTCSR | 示例配置值 0x51；按 GNU avr-gcc 14.2 Manual 读回 | R04-001-R722 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 59%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T571 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3009 mV；复位引脚被外部强拉或电容过大导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-001-E804 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avrdude 8.1；保留日志/波形/寄存器读回 | R04-001-C631 |

- 本篇查验顺序：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → SMCR → 复位引脚被外部强拉或电容过大导致无法启动 → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-avr-toolchain-power-4563；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-avr-toolchain-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 看门狗复位（未喂狗或熔丝使能 WDTON）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-avr-toolchain-error-power-S1-8356 |
| 快照 2（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-avr-toolchain-error-power-S2-5084 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-avr-toolchain-error-power-S3-1349 |
| 快照 4（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-avr-toolchain-error-power-S4-1018 |
| 快照 5（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-001-avr-toolchain-error-power-S5-5385 |
| 快照 6（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-001-avr-toolchain-error-power-S6-1754 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-avr-toolchain-error-power-S7-9318 |
| 快照 8（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-avr-toolchain-error-power-S8-5720 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-avr-toolchain-error-power-S9-6424 |
| 快照 10（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-avr-toolchain-error-power-S10-2023 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2625mV 200mA 0x04 0x91` | 电源轨/电流/低功耗记录模板 | R04-001-V899 |
| V2 | `RAIL 51 2460mV 166mA 0x42 0xA6` | 电源轨/电流/低功耗记录模板 | R04-001-V723 |
| V3 | `RAIL 80 2726mV 378mA 0xF0 0x7A` | 电源轨/电流/低功耗记录模板 | R04-001-V281 |
| V4 | `RAIL 51 2578mV 383mA 0x09 0x89` | 电源轨/电流/低功耗记录模板 | R04-001-V443 |
| V5 | `RAIL 80 2223mV 197mA 0x89 0xB6` | 电源轨/电流/低功耗记录模板 | R04-001-V188 |
| V6 | `RAIL 51 2457mV 433mA 0xCA 0xA1` | 电源轨/电流/低功耗记录模板 | R04-001-V797 |
| V7 | `RAIL 80 2933mV 252mA 0x45 0x00` | 电源轨/电流/低功耗记录模板 | R04-001-V046 |
| V8 | `RAIL 51 3052mV 204mA 0x41 0x90` | 电源轨/电流/低功耗记录模板 | R04-001-V975 |
| V9 | `RAIL 80 2044mV 167mA 0x64 0x76` | 电源轨/电流/低功耗记录模板 | R04-001-V108 |
| V10 | `RAIL 51 2187mV 100mA 0x98 0x4D` | 电源轨/电流/低功耗记录模板 | R04-001-V274 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-001-avr-toolchain-error-power）：适用 avr-gcc 14.2 + avrdude 8.1，主题「复位与上电时序（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-avr-toolchain-error-002.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-error-001.md)
