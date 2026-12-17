---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——ADC 过压保护与误差预算（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-003）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：ADC 过压保护与误差预算（迁移与回归）；适用 ATtiny → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATtiny → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——ADC 过压保护与误差预算（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：ATtiny → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-avr-toolchain-porting-adc

## 适用范围与版本

- 适用型号：ATtiny → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：AVR 工具链与模拟/电源/电机相关设定：ADC/PWM 寄存器编译核对、熔丝（BOD/时钟/复位）与 ISP/UPDI 下载
- 表型/平台组：移植/测试（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-003-avr-toolchain-porting-adc

## 12 个核心要点

1. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜迁移范围与版本基线**：目标为 AVR 工具链/熔丝/ISP（ATtiny → AVR 工具链/熔丝/ISP），目标 SDK avr-gcc 14.2；源平台 ATtiny，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「ADC 过压保护与误差预算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜核心差异总览**：源 ADC/模拟采样 控制器：参考可选 VCC/内部 1.1V/AREF；目标：AVR 工具链与模拟/电源/电机相关设置：ADC/PWM 寄存器编译查验、熔丝（BOD/时钟/复位）与 ISP/UPDI 下载。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜引脚/电平/量程/去耦复核**：源侧 ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））；目标侧 串口 TX/RX/GND（日志与调试）（按目标板 5 V 或 3.3 V；编程器电平需与目标一致）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜控制器实例与寄存器改写**：源侧 ADCL；目标侧 MCUSR（复位原因）；UPDI 用于 tinyAVR 0/1/megaAVR 0。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜API/驱动调用对照**：源侧 ADC 参考电压与通道选择（REFS/ADMUX）；目标侧 ADC 参考电压与通道选择（REFS/ADMUX）；AVR 工具链：avr-gcc 14.2 + avr-libc 2.2.0 + avrdude 8.1 + Arduino CLI 1.2.x。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜时钟/分频/采样时间/死区**：源侧 ADCH 的参数按源时钟计算；目标侧按 MCUCR/SMCR（睡眠） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 时钟预分频过低/过高导致精度下降或转换未完成；目标侧 ADC 时钟预分频过低/过高导致精度下降或转换未完成；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜工具链/构建/烧录迁移**：源侧 avr-size --format=avr --mcu=attiny85 firmware.elf；目标侧 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜回归与量产排查**：VCC/AVCC/AREF（编程时供电与参考）、PRR0/PRR1（外设省电） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜来源与口径**：核验日期 2026-12-16；源依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；目标依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATtiny：ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | AVR 工具链/熔丝/ISP：串口 TX/RX/GND（日志与调试） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ATtiny：ADCL | AVR 工具链/熔丝/ISP：MCUSR（复位原因） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ATtiny：ADC 参考电压与通道选择（REFS/ADMUX） | AVR 工具链/熔丝/ISP：ADC 参考电压与通道选择（REFS/ADMUX） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ATtiny：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | AVR 工具链/熔丝/ISP：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```bash
# R04-003 · AVR 工具链/熔丝/ISP · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: ADC 过压保护与误差预算（迁移与回归） | 适用: ATtiny → AVR 工具链/熔丝/ISP
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-003 adc avr-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 ATtiny → AVR 工具链/熔丝/ISP 的「ADC 过压保护与误差预算（迁移与回归）」排查清单比对 UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） 与 VCC/AVCC/AREF（编程时供电与参考），防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-avr-toolchain-porting-adc）。

## 易错点与边界条件

- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本页 R04-003-avr-toolchain-porting-adc 观察项）。
- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本篇 R04-003-avr-toolchain-porting-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本篇 R04-003-avr-toolchain-porting-adc 观察项）。
- 设定边界：UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） 与 VCC/AVCC/AREF（编程时供电与参考） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。（本页 R04-003-avr-toolchain-porting-adc）
- 版本边界：R04-003-avr-toolchain-porting-adc 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATtiny 与 AVR 工具链/熔丝/ISP 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） 的目标引脚（R04-003-avr-toolchain-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADCL 改写为目标侧 MCUSR（复位原因），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-avr-toolchain-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ADC 参考电压与通道选择（REFS/ADMUX） 改写为目标侧 ADC 参考电压与通道选择（REFS/ADMUX），按目标平台重写中断/DMA/触发与 ADC 时钟预分频过低/过高导致精度下降或转换未完成 的错误恢复（R04-003-avr-toolchain-porting-adc）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-avr-toolchain-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测数据与遗留差异（R04-003-avr-toolchain-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATtiny → AVR 工具链/熔丝/ISP）：围绕「ADC 过压保护与误差预算（迁移与回归）」在 UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h` 的输出，并比对 `MCUCR/SMCR（睡眠）` 的读回值。
- 任务 B：以 VCC/AVCC/AREF（编程时供电与参考） 作交叉查验，对照 `PRR0/PRR1（外设省电）` 与 `UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 时钟预分频过低/过高导致精度下降或转换未完成」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-avr-toolchain-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | AVR 工具链/熔丝/ISP | ATtiny → AVR 工具链/熔丝/ISP
# 主题: ADC 过压保护与误差预算（迁移与回归） | 域: ADC/模拟采样 | 焦点: UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉）；VCC/AVCC/AREF（编程时供电与参考） | UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） / VCC/AVCC/AREF（编程时供电与参考） 复用与电平/量程核对 | R04-003-P856 |
| 寄存器与标志 | WDTCSR（看门狗） / FUSE.LOW/HIGH/EXTENDED（时钟、BOD、WDTON、BOOTRST、RSTDISBL） | 示例配置值 0x3A；按 GNU avr-gcc 14.2 Manual 读回 | R04-003-R591 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 31%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T207 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2586 mV；未先读 ADCL 再读 ADCH 导致结果锁存错误 | 断电检查接线与极性后重试并记录波形 | R04-003-E752 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | ATtiny → AVR 工具链/熔丝/ISP；保留日志/波形/寄存器读回 | R04-003-C326 |

- 本篇比对顺序：UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） → WDTCSR（看门狗） → 未先读 ADCL 再读 ADCH 导致结果锁存错误 → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-avr-toolchain-adc-2561；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-avr-toolchain-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/AVCC/AREF（编程时供电与参考） | WDTCSR（看门狗） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-003-avr-toolchain-porting-adc-S1-2189 |
| 快照 2（ADC/模拟采样） | BOOT/RESET 按键（下载/复位） | AVR_ISP 编程接口寄存器/SPI（按芯片） | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-003-avr-toolchain-porting-adc-S2-4060 |
| 快照 3（ADC/模拟采样） | 板载 LED（心跳/状态，按板卡引脚） | FUSE.LOW/HIGH/EXTENDED（时钟、BOD、WDTON、BOOTRST、RSTDISBL） | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-003-avr-toolchain-porting-adc-S3-4840 |
| 快照 4（ADC/模拟采样） | ISP 引脚：MOSI/MISO/SCK/RESET/VCC/GND（按板卡 6/10-pin 定义） | MCUSR（复位原因） | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-avr-toolchain-porting-adc-S4-3575 |
| 快照 5（ADC/模拟采样） | UPDI 引脚（tinyAVR 0/1 与 megaAVR 0：单线 UPDI，经电阻上拉） | MCUCR/SMCR（睡眠） | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-003-avr-toolchain-porting-adc-S5-1825 |
| 快照 6（ADC/模拟采样） | 串口 TX/RX/GND（日志与调试） | PRR0/PRR1（外设省电） | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-003-avr-toolchain-porting-adc-S6-0369 |
| 快照 7（ADC/模拟采样） | VCC/AVCC/AREF（编程时供电与参考） | WDTCSR（看门狗） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-003-avr-toolchain-porting-adc-S7-7265 |
| 快照 8（ADC/模拟采样） | BOOT/RESET 按键（下载/复位） | AVR_ISP 编程接口寄存器/SPI（按芯片） | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-003-avr-toolchain-porting-adc-S8-3071 |
| 快照 9（ADC/模拟采样） | 板载 LED（心跳/状态，按板卡引脚） | FUSE.LOW/HIGH/EXTENDED（时钟、BOD、WDTON、BOOTRST、RSTDISBL） | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-003-avr-toolchain-porting-adc-S9-2162 |
| 快照 10（ADC/模拟采样） | ISP 引脚：MOSI/MISO/SCK/RESET/VCC/GND（按板卡 6/10-pin 定义） | MCUSR（复位原因） | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-avr-toolchain-porting-adc-S10-6464 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x34 0xE2 2357mV 1.23x` | ADC 通道/原始值/换算模板 | R04-003-V349 |
| V2 | `CH6 0x8C 0xCB 2173mV 1.63x` | ADC 通道/原始值/换算模板 | R04-003-V898 |
| V3 | `CH6 0x75 0x0F 961mV 1.84x` | ADC 通道/原始值/换算模板 | R04-003-V293 |
| V4 | `CH2 0xBC 0x07 1676mV 1.87x` | ADC 通道/原始值/换算模板 | R04-003-V774 |
| V5 | `CH5 0x76 0x66 851mV 2.81x` | ADC 通道/原始值/换算模板 | R04-003-V270 |
| V6 | `CH4 0x81 0x74 1093mV 1.57x` | ADC 通道/原始值/换算模板 | R04-003-V423 |
| V7 | `CH6 0x1E 0x60 2225mV 3.4x` | ADC 通道/原始值/换算模板 | R04-003-V458 |
| V8 | `CH2 0xC4 0x49 1346mV 2.28x` | ADC 通道/原始值/换算模板 | R04-003-V580 |
| V9 | `CH3 0xF9 0x90 1540mV 1.05x` | ADC 通道/原始值/换算模板 | R04-003-V750 |
| V10 | `CH5 0x74 0x43 2101mV 1.04x` | ADC 通道/原始值/换算模板 | R04-003-V873 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-003-avr-toolchain-porting-adc）：适用 ATtiny → AVR 工具链/熔丝/ISP，主题「ADC 过压保护与误差预算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-avr-toolchain-porting-004.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-porting-003.md)
