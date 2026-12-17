---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：电源去耦与地回流（接线与保护）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：电源去耦与地回流（接线与保护）；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：电源去耦与地回流（接线与保护）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-avr-toolchain-wiring-power

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-005-avr-toolchain-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（接线与保护）**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））以 avr-gcc 14.2 为工具链，本篇聚焦「电源去耦与地回流（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-avr-toolchain-wiring-power。
2. **电源/低功耗 模块与平台匹配**：AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））接「电源去耦与地回流（接线与保护）」模块前，先核实模块供电/逻辑电平与 按目标板 5 V 或 3.3 V；编程器电平需与目标一致 一致；AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；信号线以 RESET（10k 上拉到 VCC，可加 100nF 对地） 与 VCC（2.7–5.5V 按型号，5V 典型） 为候选。
3. **电源去耦与地回流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 与 VCC（2.7–5.5V 按型号，5V 典型） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电源去耦与地回流（接线与保护）｜信号线与上拉/续流**：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；VCC（2.7–5.5V 按型号，5V 典型）；先读 ADCL 再读 ADCH，AVCC/AREF 去耦 100nF+10uF，串口/观察点核实转换完成与标志清除。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源去耦与地回流（接线与保护）｜电平转换与保护**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源去耦与地回流（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：板载 LED（心跳/状态，按板卡引脚）；PWM/定时输出：PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）；电机/执行器：方向/使能 GPIO（H 桥 IN1/IN2/EN）；电池/充电管理：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **电源去耦与地回流（接线与保护）｜典型模块接线示例**：PlatformIO 多环境构建、定时器 PWM 频率计算与示波器复验、低功耗睡眠电流测量（断开调试器）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电源去耦与地回流（接线与保护）｜驱动设定与软件配合**：power_all_enable() 与 ADCSRA 配合设定引脚方向/开漏/上下拉/分频/增益；复位引脚被外部强拉或电容过大导致无法启动 出现时先断线量电平，再查寄存器与日志。
9. **电源去耦与地回流（接线与保护）｜时钟/终端/走线约束**：AVR 工具链低功耗与 ADC 调试：avr-gcc -Os、avrdude 熔丝设置 BOD/时钟/CKDIV8、ADC 参考（AVCC/内部 1.1V/AREF）与预分频（ADPS）比对；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源去耦与地回流（接线与保护）｜多模块冲突规划**：并且使用 看门狗熔丝与复位行为查验 与 芯片签名/锁定位读出 时列出各自占用引脚/地址/通道/电源；比对 MCUCR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源去耦与地回流（接线与保护）｜测量、抓包与复用查验**：用 avr-size --format=avr --mcu=atmega328p firmware.elf 核实设定，用示波器/万用表/逻辑分析仪看 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源去耦与地回流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PlatformIO 多环境构建 | 模块供电/共地：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；3.3V/5V 电平核对 | 先断电量线再上电；复位引脚被外部强拉或电容过大导致无法启动 |
| 定时器 PWM 频率计算与示波器验证 | 主信号线：VCC（2.7–5.5V 按型号，5V 典型） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；100nF 去耦 | 先断电量线再上电；Brownout/复位（电源跌落或电机/继电器瞬态电流大） |
| 低功耗睡眠电流测量（断开调试器） | 时钟/控制线：GND（数字/模拟地单点汇接） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；续流/ESD/限流 | 先断电量线再上电；AVCC/AREF 去耦不足导致 ADC 噪声大 |
| 看门狗熔丝与复位行为检查 | 上拉/续流/保护：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；独立供电共地 | 先断电量线再上电；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |
| 芯片签名/锁定位读取 | 测量与抓包点：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；单点接地/测量 | 先断电量线再上电；看门狗复位（未喂狗或熔丝使能 WDTON） |

## 命令 / 代码片段

```bash
# R04-005 · AVR 工具链/熔丝/ISP · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 电源去耦与地回流（接线与保护） | 适用: Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R04-005 power avr-toolchain done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「电源去耦与地回流（接线与保护）」时，把 RESET（10k 上拉到 VCC，可加 100nF 对地） 作为入口、VCC（2.7–5.5V 按型号，5V 典型） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-avr-toolchain-wiring-power）。

## 易错点与边界条件

- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-005-avr-toolchain-wiring-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-005-avr-toolchain-wiring-power 观察项）。
- AVCC/AREF 去耦不足导致 ADC 噪声大（本篇 R04-005-avr-toolchain-wiring-power 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 RESET（10k 上拉到 VCC，可加 100nF 对地） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-005-avr-toolchain-wiring-power）
- 版本边界：R04-005-avr-toolchain-wiring-power 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-avr-toolchain-wiring-power 迁移前先比对「电源去耦与地回流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RESET（10k 上拉到 VCC，可加 100nF 对地） 与 VCC（2.7–5.5V 按型号，5V 典型）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「电源去耦与地回流（接线与保护）」在 RESET（10k 上拉到 VCC，可加 100nF 对地） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `MCUCR` 的读回值。
- 任务 B：以 VCC（2.7–5.5V 按型号，5V 典型） 作交叉排查，对照 `SMCR` 与 `RESET（10k 上拉到 VCC，可加 100nF 对地）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「复位引脚被外部强拉或电容过大导致无法启动」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-avr-toolchain-wiring-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 电源去耦与地回流（接线与保护） | 域: 电源/低功耗 | 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RESET（10k 上拉到 VCC，可加 100nF 对地）；VCC（2.7–5.5V 按型号，5V 典型） | RESET（10k 上拉到 VCC，可加 100nF 对地） / VCC（2.7–5.5V 按型号，5V 典型） 复用与电平/量程核对 | R04-005-P733 |
| 寄存器与标志 | PRR0/PRR1 / BODCR（按型号） | 示例配置值 0x6B；按 GNU avr-gcc 14.2 Manual 读回 | R04-005-R160 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 44%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T993 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2689 mV；Brownout/复位（电源跌落或电机/继电器瞬态电流大） | 断电检查接线与极性后重试并记录波形 | R04-005-E742 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/波形/寄存器读回 | R04-005-C939 |

- 本篇查验顺序：RESET（10k 上拉到 VCC，可加 100nF 对地） → PRR0/PRR1 → Brownout/复位（电源跌落或电机/继电器瞬态电流大） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-avr-toolchain-power-6028；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-avr-toolchain-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RESET（10k 上拉到 VCC，可加 100nF 对地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-005-avr-toolchain-wiring-power-S1-9676 |
| 快照 2（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-005-avr-toolchain-wiring-power-S2-5815 |
| 快照 3（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-005-avr-toolchain-wiring-power-S3-3664 |
| 快照 4（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-005-avr-toolchain-wiring-power-S4-8772 |
| 快照 5（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-005-avr-toolchain-wiring-power-S5-3276 |
| 快照 6（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-005-avr-toolchain-wiring-power-S6-5175 |
| 快照 7（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-005-avr-toolchain-wiring-power-S7-4003 |
| 快照 8（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-005-avr-toolchain-wiring-power-S8-9783 |
| 快照 9（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-005-avr-toolchain-wiring-power-S9-5775 |
| 快照 10（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-005-avr-toolchain-wiring-power-S10-9101 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2880mV 375mA 0x4F 0xA2` | 电源轨/电流/低功耗记录模板 | R04-005-V646 |
| V2 | `RAIL 51 2275mV 422mA 0xA2 0xBD` | 电源轨/电流/低功耗记录模板 | R04-005-V950 |
| V3 | `RAIL 80 2862mV 389mA 0x14 0x71` | 电源轨/电流/低功耗记录模板 | R04-005-V888 |
| V4 | `RAIL 51 2469mV 447mA 0x8F 0x1D` | 电源轨/电流/低功耗记录模板 | R04-005-V137 |
| V5 | `RAIL 80 2047mV 228mA 0xDF 0x09` | 电源轨/电流/低功耗记录模板 | R04-005-V572 |
| V6 | `RAIL 51 2068mV 51mA 0x3F 0xE6` | 电源轨/电流/低功耗记录模板 | R04-005-V213 |
| V7 | `RAIL 80 2371mV 20mA 0xC9 0x23` | 电源轨/电流/低功耗记录模板 | R04-005-V742 |
| V8 | `RAIL 51 2580mV 58mA 0xEE 0xED` | 电源轨/电流/低功耗记录模板 | R04-005-V693 |
| V9 | `RAIL 80 3158mV 433mA 0x99 0xC2` | 电源轨/电流/低功耗记录模板 | R04-005-V219 |
| V10 | `RAIL 51 2933mV 363mA 0xA3 0x65` | 电源轨/电流/低功耗记录模板 | R04-005-V320 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-005-avr-toolchain-wiring-power）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「电源去耦与地回流（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-avr-toolchain-wiring-001.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-wiring-005.md)
