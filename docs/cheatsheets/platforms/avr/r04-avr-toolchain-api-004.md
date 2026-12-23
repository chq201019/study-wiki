---
title: "AVR 工具链/熔丝/ISP API 对照速查表：限位开关与急停输入（API 与寄存器）（USBasp / Arduino as ISP）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：限位开关与急停输入（API 与寄存器）；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-toolchain"
  - "topic/motor"
  - "motor"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：限位开关与急停输入（API 与寄存器）（USBasp / Arduino as ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（API 与寄存器）**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本表聚焦「限位开关与急停输入（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号。
2. **限位开关与急停输入（API 与寄存器）｜API 体系与版本**：AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）运用 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；GNU avr-gcc 14.2 Manual。本篇聚焦「限位开关与急停输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **限位开关与急停输入（API 与寄存器）｜初始化与引脚设定 API**：analogWrite、digitalWrite；配合 TCCR1A 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **限位开关与急停输入（API 与寄存器）｜采样/输出/读写 API**：digitalRead、attachInterrupt；写代码前先锁定 analogWrite 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **限位开关与急停输入（API 与寄存器）｜寄存器与 API 对照**：TCCR1A、TCCR1B、OCR1A 分别相应控制/状态/数据路径；量产可用 pogo pin 测试点。
6. **限位开关与急停输入（API 与寄存器）｜回调/中断/错误处理 API**：analogRead、millis；MCU 复位（电机启动电流拉低 5V 或共地不良）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **限位开关与急停输入（API 与寄存器）｜超时、重试与故障恢复 API**：编码器丢步（无上拉/抖动/中断未清）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **限位开关与急停输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 参考电压与通道选择（REFS/ADMUX）；PWM/定时输出：读出 TCNT 做周期/测速；电源/低功耗：wdt_enable；电池/充电管理：wdt_reset；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **限位开关与急停输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **限位开关与急停输入（API 与寄存器）｜调试与测试 API 用法**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **限位开关与急停输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **限位开关与急停输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 限位开关与急停输入（API 与寄存器） 功能 1 | `analogWrite()` | `TCCR1B`（错误：MCU 复位（电机启动电流拉低 5V 或共地不良）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） |
| 限位开关与急停输入（API 与寄存器） 功能 2 | `digitalWrite()` | `OCR1A`（错误：编码器丢步（无上拉/抖动/中断未清）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点限位/急停输入（上拉 + 去抖） |
| 限位开关与急停输入（API 与寄存器） 功能 3 | `digitalRead()` | `OCR1B`（错误：Timer0 PWM 影响 delay/millis 定时） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 ADC 电流采样引脚（如 A0） |
| 限位开关与急停输入（API 与寄存器） 功能 4 | `attachInterrupt()` | `DDRB`（错误：GPIO 直接驱动电机/继电器导致过流损坏） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 VCC/5V/GND（逻辑与电机电源共地） |
| 限位开关与急停输入（API 与寄存器） 功能 5 | `analogRead()` | `PORTB`（错误：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |

## 命令 / 代码片段

```bash
#  · AVR 工具链/熔丝/ISP · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 限位开关与急停输入（API 与寄存器） | 适用: USBasp / Arduino as ISP
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
echo 'verify  motor avr-toolchain done'
```

## 使用与核验建议

本页面向 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「限位开关与急停输入（API 与寄存器）」场景，先锁定焦点资源 analogWrite 与 digitalRead，再用对照表规划引脚、电平、寄存器与命令。迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本页观察项）。
- Timer0 PWM 影响 delay/millis 定时（本篇观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇）
- 版本边界：以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表迁移前先比对「限位开关与急停输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 analogWrite 与 digitalRead），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## 模拟/功率实作任务单

- 任务 A（USBasp / Arduino as ISP）：围绕「限位开关与急停输入（API 与寄存器）」在 analogWrite 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `TCCR0B` 的读回值。
- 任务 B：以 digitalRead 作交叉复核，对照 `OCR0A` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 复核波形、电平与状态标志，记录实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 5V 或共地不良）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 限位开关与急停输入（API 与寄存器） | 域: 电机/执行器 | 焦点: analogWrite()
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；限位/急停输入（上拉 + 去抖） | analogWrite / digitalRead 复用与电平/量程核对 | |
| 寄存器与标志 | TCCR1B / OCR1B | 示例配置值 0x23；按 GNU avr-gcc 14.2 Manual 读回 | |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 88%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | |
| 保护阈值与恢复 | 欠压/过流阈值示例 2852 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h` | USBasp / Arduino as ISP；保留日志/波形/寄存器读回 | |

- 本表复核顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → TCCR1B → 编码器丢步（无上拉/抖动/中断未清） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 analogWrite。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | analogWrite | 编码器丢步（无上拉/抖动/中断未清） | |
| 快照 2（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | digitalWrite | Timer0 PWM 影响 delay/millis 定时 | |
| 快照 3（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | digitalRead | GPIO 直接驱动电机/继电器导致过流损坏 | |
| 快照 4（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | attachInterrupt | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | analogRead | H 桥/三极管发烫（无续流二极管/死区或电流超限） | |
| 快照 6（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR0A | millis | MCU 复位（电机启动电流拉低 5V 或共地不良） | |
| 快照 7（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR0B | delayMicroseconds | 编码器丢步（无上拉/抖动/中断未清） | |
| 快照 8（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR1A | analogWrite | Timer0 PWM 影响 delay/millis 定时 | |
| 快照 9（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR1B | digitalWrite | GPIO 直接驱动电机/继电器导致过流损坏 | |
| 快照 10（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR1A | digitalRead | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19523Hz DUTY 13% I 711mA 0xE4` | 电机 PWM/占空比/电流记录模板 | |
| V2 | `PWM 6208Hz DUTY 6% I 2987mA 0xE8` | 电机 PWM/占空比/电流记录模板 | |
| V3 | `PWM 12711Hz DUTY 22% I 122mA 0x40` | 电机 PWM/占空比/电流记录模板 | |
| V4 | `PWM 13387Hz DUTY 7% I 385mA 0xC1` | 电机 PWM/占空比/电流记录模板 | |
| V5 | `PWM 4222Hz DUTY 50% I 596mA 0x31` | 电机 PWM/占空比/电流记录模板 | |
| V6 | `PWM 3185Hz DUTY 41% I 2327mA 0xD5` | 电机 PWM/占空比/电流记录模板 | |
| V7 | `PWM 6596Hz DUTY 42% I 2812mA 0x35` | 电机 PWM/占空比/电流记录模板 | |
| V8 | `PWM 15027Hz DUTY 87% I 2845mA 0xA3` | 电机 PWM/占空比/电流记录模板 | |
| V9 | `PWM 13212Hz DUTY 70% I 1336mA 0xBF` | 电机 PWM/占空比/电流记录模板 | |
| V10 | `PWM 19345Hz DUTY 31% I 820mA 0xE9` | 电机 PWM/占空比/电流记录模板 | |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 USBasp / Arduino as ISP，主题「限位开关与急停输入（API 与寄存器）」，域电机/执行器与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r04-avr-toolchain-api-001.md)
- [上一轮同类速查表](./r03-avr-toolchain-api-004.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP API 对照速查表：电机电流采样（API 与寄存器）（Platfo](./r04-avr-toolchain-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：复位与上电时序（定位与恢复）（avr-gcc 14.](./r04-avr-toolchain-error-001.md)
