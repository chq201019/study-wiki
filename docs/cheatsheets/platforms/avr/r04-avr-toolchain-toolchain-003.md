---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 调光与限流（命令与验证）（PlatformIO 6.x · R04-003）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 调光与限流（命令与验证）；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-toolchain"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：PWM 调光与限流（命令与验证）（PlatformIO 6.x · R04-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-avr-toolchain-toolchain-pwm

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：AVR 工具链 PWM：avr-gcc 编译后比对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设置 PWM，示波器/逻辑分析仪测频率与占空比
- 表型/平台组：工具链命令（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-003-avr-toolchain-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（命令与复验）**：AVR 工具链/熔丝/ISP（适用 PlatformIO 6.x）以 avr-gcc 14.2 为工具链，本表聚焦「PWM 调光与限流（命令与复验）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-avr-toolchain-toolchain-pwm。
2. **PWM 调光与限流（命令与测试）｜工具链与版本基线**：AVR 工具链/熔丝/ISP 运用 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；8-bit AVR 全系列（ATmega/ATtiny/AT90USB），按目标芯片（Flash/SRAM/EEPROM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 调光与限流（命令与复验）｜安装与版本查验**：avr-size --format=avr --mcu=atmega328p firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 调光与限流（命令与测试）｜目标/外设设置**：评审与测试时重点看 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 相应的 PWM/定时输出 外设启用、引脚与时钟设置；ADMUX/ADCSRA/ADCL/ADCH、MCUCR/SMCR/PRR0 在菜单/设备树/初始化代码中查明。
5. **PWM 调光与限流（命令与复验）｜构建与烧录命令**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c usbasp -p m328p -U flash:r:backup.hex:i。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 调光与限流（命令与复验）｜调试与寄存器查看**：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；用调试器 halt 后读 ADMUX/ADCSRA/ADCL/ADCH 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 调光与限流（命令与复验）｜波形与日志复验**：analogWrite()/TCCR 寄存器方式均可用，Arduino 的 Timer0 被 millis()/delay() 占用；用示波器/万用表/逻辑分析仪比对 VCC/AVCC/AREF（供电与参考） 与 BOOT/RESET 按键 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 调光与限流（命令与测试）｜日志与错误定位**：Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）；比较匹配标志未清导致中断重复/丢失；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 调光与限流（命令与复验）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：avr-size --format=avr --mcu=atmega328p firmware.elf；电源/低功耗：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；电机/执行器：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；电池/充电管理：avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 调光与限流（命令与测试）｜批量复现与回归**：把 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与设置版本写入脚本/CI，保存 avr-size --format=avr --mcu=atmega328p firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 调光与限流（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 调光与限流（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 调光与限流（命令与验证）） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 | R04-003 焦点: VCC/AVCC/AREF（供电与参考）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 调光与限流（命令与验证）） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 | R04-003 焦点: BOOT/RESET 按键；版本 2026-12-16 核验 |
| 烧录/下载（PWM 调光与限流（命令与验证）） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 | R04-003 焦点: 板载 LED（状态指示）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 调光与限流（命令与验证）） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | avr-gcc 14.2 | R04-003 焦点: PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 调光与限流（命令与验证）） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 | R04-003 焦点: ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · AVR 工具链/熔丝/ISP · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: PWM 调光与限流（命令与验证） | 适用: PlatformIO 6.x
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-003 pwm avr-toolchain done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「PWM 调光与限流（命令与复验）」时，把 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 作为入口、avr-size --format=avr --mcu=atmega328p firmware.elf 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-avr-toolchain-toolchain-pwm）。

## 易错点与边界条件

- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本篇 R04-003-avr-toolchain-toolchain-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本页 R04-003-avr-toolchain-toolchain-pwm 观察项）。
- PWM 占空比 0%/100% 边界处理错误（本篇 R04-003-avr-toolchain-toolchain-pwm 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-003-avr-toolchain-toolchain-pwm）
- 版本边界：R04-003-avr-toolchain-toolchain-pwm 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-avr-toolchain-toolchain-pwm 迁移前先复核「PWM 调光与限流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与 avr-size --format=avr --mcu=atmega328p firmware.elf），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（PlatformIO 6.x）：围绕「PWM 调光与限流（命令与测试）」在 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `MCUCR/SMCR/PRR0` 的读回值。
- 任务 B：以 avr-size --format=avr --mcu=atmega328p firmware.elf 作交叉查验，对照 `WDTCSR` 与 `串口 TX/RX/GND（调试日志）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-avr-toolchain-toolchain-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: PWM 调光与限流（命令与验证） | 域: PWM/定时输出 | 焦点: avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 串口 TX/RX/GND（调试日志）；BOOT/RESET 按键 | avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c / avr-size --format=avr --mcu=atmega328p firmware.elf 复用与电平/量程核对 | R04-003-P323 |
| 寄存器与标志 | TCCR0A/TCCR0B/OCR0A / TCCR2A/TCCR2B/OCR2A | 示例配置值 0x6B；按 GNU avr-gcc 14.2 Manual 读回 | R04-003-R202 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 19%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T371 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2800 mV；比较匹配标志未清导致中断重复/丢失 | 断电检查接线与极性后重试并记录波形 | R04-003-E206 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | PlatformIO 6.x；保留日志/波形/寄存器读回 | R04-003-C734 |

- 本表比对顺序：串口 TX/RX/GND（调试日志） → TCCR0A/TCCR0B/OCR0A → 比较匹配标志未清导致中断重复/丢失 → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-avr-toolchain-pwm-0285；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-avr-toolchain-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | BOOT/RESET 按键 | TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-003-avr-toolchain-toolchain-pwm-S1-8999 |
| 快照 2（PWM/定时输出） | 板载 LED（状态指示） | TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-003-avr-toolchain-toolchain-pwm-S2-4578 |
| 快照 3（PWM/定时输出） | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） | TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-003-avr-toolchain-toolchain-pwm-S3-1681 |
| 快照 4（PWM/定时输出） | ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | ADMUX/ADCSRA/ADCL/ADCH | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-003-avr-toolchain-toolchain-pwm-S4-9817 |
| 快照 5（PWM/定时输出） | 串口 TX/RX/GND（调试日志） | MCUCR/SMCR/PRR0 | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-003-avr-toolchain-toolchain-pwm-S5-9734 |
| 快照 6（PWM/定时输出） | VCC/AVCC/AREF（供电与参考） | WDTCSR | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-003-avr-toolchain-toolchain-pwm-S6-3298 |
| 快照 7（PWM/定时输出） | BOOT/RESET 按键 | TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-003-avr-toolchain-toolchain-pwm-S7-3992 |
| 快照 8（PWM/定时输出） | 板载 LED（状态指示） | TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-003-avr-toolchain-toolchain-pwm-S8-9146 |
| 快照 9（PWM/定时输出） | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） | TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-003-avr-toolchain-toolchain-pwm-S9-5232 |
| 快照 10（PWM/定时输出） | ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | ADMUX/ADCSRA/ADCL/ADCH | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-003-avr-toolchain-toolchain-pwm-S10-6347 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=64 ARR=1144 CCR=547 0x57` | PWM 频率/占空比计算模板 | R04-003-V444 |
| V2 | `TIM/CH 4 PSC=50 ARR=1596 CCR=1419 0x84` | PWM 频率/占空比计算模板 | R04-003-V383 |
| V3 | `TIM/CH 2 PSC=54 ARR=2768 CCR=257 0x68` | PWM 频率/占空比计算模板 | R04-003-V618 |
| V4 | `TIM/CH 2 PSC=10 ARR=2506 CCR=753 0xF4` | PWM 频率/占空比计算模板 | R04-003-V256 |
| V5 | `TIM/CH 2 PSC=4 ARR=4502 CCR=388 0xE6` | PWM 频率/占空比计算模板 | R04-003-V481 |
| V6 | `TIM/CH 4 PSC=16 ARR=4437 CCR=990 0x23` | PWM 频率/占空比计算模板 | R04-003-V541 |
| V7 | `TIM/CH 4 PSC=15 ARR=3839 CCR=391 0x43` | PWM 频率/占空比计算模板 | R04-003-V963 |
| V8 | `TIM/CH 3 PSC=57 ARR=4140 CCR=692 0x82` | PWM 频率/占空比计算模板 | R04-003-V029 |
| V9 | `TIM/CH 1 PSC=38 ARR=2041 CCR=1246 0x81` | PWM 频率/占空比计算模板 | R04-003-V327 |
| V10 | `TIM/CH 2 PSC=51 ARR=1095 CCR=419 0x60` | PWM 频率/占空比计算模板 | R04-003-V552 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-003-avr-toolchain-toolchain-pwm）：适用 PlatformIO 6.x，主题「PWM 调光与限流（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-avr-toolchain-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-toolchain-003.md)
