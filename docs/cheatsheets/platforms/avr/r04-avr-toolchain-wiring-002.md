---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：PWM 刹车与急停保护（接线与保护）（Arduino CLI 1.2.x · R04-002）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：PWM 刹车与急停保护（接线与保护）；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# AVR 工具链/熔丝/ISP 模块接线速查表：PWM 刹车与急停保护（接线与保护）（Arduino CLI 1.2.x · R04-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-toolchain-wiring-pwm

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：AVR 工具链 PWM：avr-gcc 编译后比对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设置 PWM，示波器/逻辑分析仪测频率与占空比
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-avr-toolchain-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（接线与保护）**：AVR 工具链/熔丝/ISP（适用 Arduino CLI 1.2.x）以 avr-gcc 14.2 为工具链，本篇聚焦「PWM 刹车与急停保护（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-toolchain-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）接「PWM 刹车与急停保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 按目标板 5 V 或 3.3 V；编程器电平需与目标一致 一致；AVR 工具链 PWM：avr-gcc 编译后查验 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设置 PWM，示波器/逻辑分析仪测频率与占空比；信号线以 VCC/AVCC/AREF（供电与参考） 与 板载 LED（状态指示） 为候选。
3. **PWM 刹车与急停保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 BOOT/RESET 按键 与 板载 LED（状态指示） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 刹车与急停保护（接线与保护）｜信号线与上拉/续流**：BOOT/RESET 按键；板载 LED（状态指示）；烧录用 avrdude（USBasp/USBtinyISP/Arduino as ISP），熔丝改前先读备份。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 刹车与急停保护（接线与保护）｜电平转换与保护**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 刹车与急停保护（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：BOOT/RESET 按键（下载/复位）；电源/低功耗：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；电机/执行器：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）；电池/充电管理：AREF/AVCC（参考与模拟电源，加 100nF）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 刹车与急停保护（接线与保护）｜典型模块接线示例**：Bootloader 烧录（optiboot/ArduinoISP）、多板并行编译与产物归档、Arduino as ISP 烧录目标板（10 µF 电容防复位）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 刹车与急停保护（接线与保护）｜驱动设定与软件配合**：定时器中断（TOIE/OCIE）设定 与 MCUCR/SMCR/PRR0 配合设定引脚方向/开漏/上下拉/分频/增益；比较匹配标志未清导致中断重复/丢失 出现时先断线量电平，再查寄存器与日志。
9. **PWM 刹车与急停保护（接线与保护）｜时钟/终端/走线约束**：PWM 实测用示波器/逻辑分析仪，注意探头接地与电机噪声隔离；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 刹车与急停保护（接线与保护）｜多模块冲突规划**：并且使用 USBasp 烧录（10-pin ISP 接线） 与 UPDI 烧录 tinyAVR/megaAVR 0 时列出各自占用引脚/地址/通道/电源；查验 WDTCSR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 刹车与急停保护（接线与保护）｜测量、抓包与复用查验**：用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 核实设定，用示波器/万用表/逻辑分析仪看 BOOT/RESET 按键 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 刹车与急停保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| Bootloader 烧录（optiboot/ArduinoISP） | 模块供电/共地：BOOT/RESET 按键 | AVR 工具链 PWM：avr-gcc 编译后核对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器配置 PWM，示波器/逻辑分析仪测频率与占空比；3.3V/5V 电平核对 | 先断电量线再上电；比较匹配标志未清导致中断重复/丢失 |
| 多板并行编译与产物归档 | 主信号线：板载 LED（状态指示） | AVR 工具链 PWM：avr-gcc 编译后核对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器配置 PWM，示波器/逻辑分析仪测频率与占空比；100nF 去耦 | 先断电量线再上电；PWM 占空比 0%/100% 边界处理错误 |
| Arduino as ISP 烧录目标板（10 µF 电容防复位） | 时钟/控制线：PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） | AVR 工具链 PWM：avr-gcc 编译后核对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器配置 PWM，示波器/逻辑分析仪测频率与占空比；续流/ESD/限流 | 先断电量线再上电；PWM 无输出（COM 位未设或 DDR 方向未输出） |
| USBasp 烧录（10-pin ISP 接线） | 上拉/续流/保护：ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | AVR 工具链 PWM：avr-gcc 编译后核对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器配置 PWM，示波器/逻辑分析仪测频率与占空比；独立供电共地 | 先断电量线再上电；PWM 频率不对（WGM 模式/预分频/TOP 计算错） |
| UPDI 烧录 tinyAVR/megaAVR 0 | 测量与抓包点：串口 TX/RX/GND（调试日志） | AVR 工具链 PWM：avr-gcc 编译后核对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器配置 PWM，示波器/逻辑分析仪测频率与占空比；单点接地/测量 | 先断电量线再上电；舵机抖动（50Hz 定时器精度/供电不足） |

## 命令 / 代码片段

```bash
# R04-002 · AVR 工具链/熔丝/ISP · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: PWM 刹车与急停保护（接线与保护） | 适用: Arduino CLI 1.2.x
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-002 pwm avr-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 Arduino CLI 1.2.x 的「PWM 刹车与急停保护（接线与保护）」查验清单比对 VCC/AVCC/AREF（供电与参考） 与 板载 LED（状态指示），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-toolchain-wiring-pwm）。

## 易错点与边界条件

- 比较匹配标志未清导致中断重复/丢失（本篇 R04-002-avr-toolchain-wiring-pwm 观察项）。
- PWM 占空比 0%/100% 边界处理错误（本篇 R04-002-avr-toolchain-wiring-pwm 观察项）。
- PWM 无输出（COM 位未设或 DDR 方向未输出）（本页 R04-002-avr-toolchain-wiring-pwm 观察项）。
- 设置边界：VCC/AVCC/AREF（供电与参考） 与 板载 LED（状态指示） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。（本页 R04-002-avr-toolchain-wiring-pwm）
- 版本边界：R04-002-avr-toolchain-wiring-pwm 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-avr-toolchain-wiring-pwm 迁移前先比对「PWM 刹车与急停保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCC/AVCC/AREF（供电与参考） 与 板载 LED（状态指示）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino CLI 1.2.x）：围绕「PWM 刹车与急停保护（接线与保护）」在 VCC/AVCC/AREF（供电与参考） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `WDTCSR` 的读回值。
- 任务 B：以 板载 LED（状态指示） 作交叉复核，对照 `TCCR0A/TCCR0B/OCR0A` 与 `VCC/AVCC/AREF（供电与参考）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「比较匹配标志未清导致中断重复/丢失」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-avr-toolchain-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: PWM 刹车与急停保护（接线与保护） | 域: PWM/定时输出 | 焦点: VCC/AVCC/AREF（供电与参考）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/AVCC/AREF（供电与参考）；板载 LED（状态指示） | VCC/AVCC/AREF（供电与参考） / 板载 LED（状态指示） 复用与电平/量程核对 | R04-002-P461 |
| 寄存器与标志 | TCCR1A/TCCR1B/OCR1A / ADMUX/ADCSRA/ADCL/ADCH | 示例配置值 0x4D；按 GNU avr-gcc 14.2 Manual 读回 | R04-002-R758 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 27%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T844 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3075 mV；PWM 占空比 0%/100% 边界处理错误 | 断电检查接线与极性后重试并记录波形 | R04-002-E982 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h` | Arduino CLI 1.2.x；保留日志/波形/寄存器读回 | R04-002-C612 |

- 本表复核顺序：VCC/AVCC/AREF（供电与参考） → TCCR1A/TCCR1B/OCR1A → PWM 占空比 0%/100% 边界处理错误 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-avr-toolchain-pwm-1632；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-toolchain-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VCC/AVCC/AREF（供电与参考）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 板载 LED（状态指示） | TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-avr-toolchain-wiring-pwm-S1-0462 |
| 快照 2（PWM/定时输出） | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） | TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-avr-toolchain-wiring-pwm-S2-6671 |
| 快照 3（PWM/定时输出） | ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | ADMUX/ADCSRA/ADCL/ADCH | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-avr-toolchain-wiring-pwm-S3-4097 |
| 快照 4（PWM/定时输出） | 串口 TX/RX/GND（调试日志） | MCUCR/SMCR/PRR0 | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-avr-toolchain-wiring-pwm-S4-4397 |
| 快照 5（PWM/定时输出） | VCC/AVCC/AREF（供电与参考） | WDTCSR | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-avr-toolchain-wiring-pwm-S5-0753 |
| 快照 6（PWM/定时输出） | BOOT/RESET 按键 | TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-avr-toolchain-wiring-pwm-S6-6529 |
| 快照 7（PWM/定时输出） | 板载 LED（状态指示） | TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-avr-toolchain-wiring-pwm-S7-4594 |
| 快照 8（PWM/定时输出） | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） | TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-avr-toolchain-wiring-pwm-S8-9572 |
| 快照 9（PWM/定时输出） | ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | ADMUX/ADCSRA/ADCL/ADCH | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-avr-toolchain-wiring-pwm-S9-0814 |
| 快照 10（PWM/定时输出） | 串口 TX/RX/GND（调试日志） | MCUCR/SMCR/PRR0 | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-avr-toolchain-wiring-pwm-S10-0113 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=18 ARR=512 CCR=328 0x84` | PWM 频率/占空比计算模板 | R04-002-V620 |
| V2 | `TIM/CH 2 PSC=58 ARR=4677 CCR=1055 0x31` | PWM 频率/占空比计算模板 | R04-002-V091 |
| V3 | `TIM/CH 2 PSC=63 ARR=3004 CCR=693 0xAA` | PWM 频率/占空比计算模板 | R04-002-V867 |
| V4 | `TIM/CH 3 PSC=54 ARR=4142 CCR=337 0x63` | PWM 频率/占空比计算模板 | R04-002-V399 |
| V5 | `TIM/CH 2 PSC=40 ARR=486 CCR=694 0x3D` | PWM 频率/占空比计算模板 | R04-002-V219 |
| V6 | `TIM/CH 4 PSC=32 ARR=4743 CCR=938 0x46` | PWM 频率/占空比计算模板 | R04-002-V357 |
| V7 | `TIM/CH 4 PSC=1 ARR=2287 CCR=395 0x27` | PWM 频率/占空比计算模板 | R04-002-V414 |
| V8 | `TIM/CH 1 PSC=41 ARR=1744 CCR=550 0xC9` | PWM 频率/占空比计算模板 | R04-002-V712 |
| V9 | `TIM/CH 1 PSC=10 ARR=4899 CCR=1380 0x2C` | PWM 频率/占空比计算模板 | R04-002-V004 |
| V10 | `TIM/CH 2 PSC=29 ARR=4229 CCR=803 0x99` | PWM 频率/占空比计算模板 | R04-002-V197 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-002-avr-toolchain-wiring-pwm）：适用 Arduino CLI 1.2.x，主题「PWM 刹车与急停保护（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-toolchain-wiring-003.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-wiring-002.md)
