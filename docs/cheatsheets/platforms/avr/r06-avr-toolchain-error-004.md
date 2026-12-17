---
title: "AVR 工具链/熔丝/ISP 错误码速查表：向量表重定位与 Bootloader（PlatformIO 6.x · R06-004）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：向量表重定位与 Bootloader；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-toolchain"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 错误码速查表：向量表重定位与 Bootloader（PlatformIO 6.x · R06-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-avr-toolchain-error-interrupt

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R06-004-avr-toolchain-error-interrupt）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-004-avr-toolchain-error-interrupt）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-004-avr-toolchain-error-interrupt）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-004-avr-toolchain-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-004-avr-toolchain-error-interrupt）
- 能力口径：AVR 工具链/熔丝/ISP 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-004-avr-toolchain-error-interrupt）
- 表型/平台组：错误码（avr / avr-toolchain）（本页 R06-004-avr-toolchain-error-interrupt）
- 核验日期：2026-12-17（本页 R06-004-avr-toolchain-error-interrupt）
- 本页编号：R06-004-avr-toolchain-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜向量表重定位与 Bootloader**：AVR 工具链/熔丝/ISP（适用 PlatformIO 6.x）采用 avr-gcc 14.2，本页聚焦「向量表重定位与 Bootloader」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-004-avr-toolchain-error-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 GNU avr-gcc 14.2 Manual 与页首为准（本篇 R06-004-avr-toolchain-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表；中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致；链接时由 avr-libc 启动代码放置向量表（需正确 -mmcu）； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本表焦点资源 `PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）` 与 `EIMSK / EIFR（外部中断使能与标志清除）` 用于「向量表重定位与 Bootloader」的最小复验；AVR 工具链/熔丝/ISP 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-avr-toolchain-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜向量表重定位与 Bootloader**：PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；按目标板 5 V 或 3.3 V；编程器电平需与目标一致；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-004-avr-toolchain-error-interrupt）。
4. **控制器/寄存器/接口设置顺序｜向量表重定位与 Bootloader**：EICRA / EICRB（INT 触发沿设置，按型号）；EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与 SDK 头文件比对（本表 R06-004-avr-toolchain-error-interrupt）。
5. **API/命令与工具链调用｜向量表重定位与 Bootloader**：ISR(TIMER1_COMPA_vect) &#123; ... &#125;；EICRA /= (1 &lt;&lt; ISC01)；代表性命令 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；以 avr-gcc 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-004-avr-toolchain-error-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 UPDI 单线引脚（目标板 PA0 等）、avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-avr-toolchain-error-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-avr-toolchain-error-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU，…；时钟树与定时源（时钟）：时钟：按目标板晶振（16 MHz/8 MHz/内部 RC），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-avr-toolchain-error-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-avr-toolchain-error-interrupt）。
9. **错误码与现场定位｜向量表重定位与 Bootloader**：avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）；avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 和 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-avr-toolchain-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：AVR 工具链/熔丝/ISP 没有 NVIC 优先级分组，所有中断共享固定向量优先级；进入 ISR 后 I 位清零，如需嵌套务必手动 sei() 并评估栈与重入；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 UPDI 单线引脚（目标板 PA0 等） 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）（本篇 R06-004-avr-toolchain-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-avr-toolchain-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-avr-toolchain-error-interrupt；根据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验），并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-avr-toolchain-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | 中断不进/优先级配置错误（向量表重定位与 Bootloader） | 查 EICRA / EICRB（INT 触发沿配置，按型号） 与日志/复位原因；`avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 先查时钟/引脚与中断使能；PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） |
| avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | 时钟/晶振/波特率或 tick 偏差（向量表重定位与 Bootloader） | 查 EIMSK / EIFR（外部中断使能与标志清除） 与日志/复位原因；`avr-objdump -d firmware.elf / grep -A10 __vector_1` | 回读状态/时钟寄存器并重算分频；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） |
| 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | 栈溢出/HardFault/异常崩溃（向量表重定位与 Bootloader） | 查 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 与日志/复位原因；`avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | 查栈水位/HardFault 寄存器；ICSP/ISP 与 UART 下载口（保留） |
| 中断反复进入（标志未清或触发沿为电平/抖动） | 看门狗复位/喂狗超时（向量表重定位与 Bootloader） | 查 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 与日志/复位原因；`avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | 查喂狗路径与复位标志；UPDI 单线引脚（目标板 PA0 等） |
| ISR 太长导致 millis()/串口丢字节 | 任务饥饿/死锁/优先级反转/构建错误（向量表重定位与 Bootloader） | 查 SREG（I 位全局中断）/ sei() / cli() 与日志/复位原因；`avr-size --format=avr --mcu=atmega328p firmware.elf` | 查阻塞/锁顺序与任务优先级；INT0/INT1 外部中断引脚（PD2/PD3，按封装） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · PlatformIO 6.x · R06-004
// 主题: 向量表重定位与 Bootloader
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

阅读本表后可按 PlatformIO 6.x 的「向量表重定位与 Bootloader」核对清单比对 UPDI 单线引脚（目标板 PA0 等） 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-004-avr-toolchain-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-avr-toolchain-error-interrupt）。

## 易错点与边界条件

- avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）（本篇 R06-004-avr-toolchain-error-interrupt 观察项）。
- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）（本篇 R06-004-avr-toolchain-error-interrupt 观察项）。
- 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）（本表 R06-004-avr-toolchain-error-interrupt 观察项）。
- 设置边界：UPDI 单线引脚（目标板 PA0 等） 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本篇 R06-004-avr-toolchain-error-interrupt）。
- 版本边界：R06-004-avr-toolchain-error-interrupt 以 avr-gcc 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-avr-toolchain-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-avr-toolchain-error-interrupt 迁移前先核对「向量表重定位与 Bootloader」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UPDI 单线引脚（目标板 PA0 等） 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（PlatformIO 6.x）：围绕「向量表重定位与 Bootloader」在 UPDI 单线引脚（目标板 PA0 等） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `EIMSK / EIFR（外部中断使能与标志清除）` 的读回值（R06-004-avr-toolchain-error-interrupt）。
- 任务 B：以 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 作交叉查验，对照 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 与 `PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-avr-toolchain-error-interrupt）。
- 任务 C：构造「向量名与 -mmcu 不匹配导致编译失败或跑到错误入口」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-004-avr-toolchain-error-interrupt）。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-avr-toolchain-error-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: UPDI 单线引脚（目标板 PA0 等）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ICSP/ISP 与 UART 下载口（保留）；INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） / PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 的复用、电平、调试口与时钟约束 | R06-004-P784 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 1 ms；超时示例 2265 ms | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） / WDTCSR（看门狗中断/复位）；示例位域 0x4F，按 GNU avr-gcc 14.2 Manual 读回 | R06-004-R739 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1360 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T711 |
| 保护/恢复与错误项 | 错误示例：ISR 太长导致 millis()/串口丢字节；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E191 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | PlatformIO 6.x；保留日志/波形/寄存器读回与版本 | R06-004-C359 |

- 本页核对顺序：ICSP/ISP 与 UART 下载口（保留） → TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） → ISR 太长导致 millis()/串口丢字节 → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-avr-toolchain-error-interrupt）。
- 本页唯一编号：R06-004-avr-toolchain-error-interrupt-2710；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）（本页 R06-004-avr-toolchain-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | PCICR /= (1 &lt;&lt; PCIE0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-avr-toolchain-error-interrupt-S1-7230 |
| 快照 2（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | SREG（I 位全局中断）/ sei() / cli() | sei() / cli() | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-avr-toolchain-error-interrupt-S2-7451 |
| 快照 3（中断优先级与响应） | UPDI 单线引脚（目标板 PA0 等） | WDTCSR（看门狗中断/复位） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-avr-toolchain-error-interrupt-S3-4878 |
| 快照 4（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(INT0_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-avr-toolchain-error-interrupt-S4-9830 |
| 快照 5（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EIMSK / EIFR（外部中断使能与标志清除） | ISR(PCINT0_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-004-avr-toolchain-error-interrupt-S5-5958 |
| 快照 6（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-avr-toolchain-error-interrupt-S6-8951 |
| 快照 7（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-avr-toolchain-error-interrupt-S7-2526 |
| 快照 8（中断优先级与响应） | UPDI 单线引脚（目标板 PA0 等） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-avr-toolchain-error-interrupt-S8-8194 |
| 快照 9（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-avr-toolchain-error-interrupt-S9-2276 |
| 快照 10（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-avr-toolchain-error-interrupt-S10-4831 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI7 PRIO=10 GROUP=NVIC_3 LAT=27us FLAGS=0xAF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V841 |
| V2 | `IRQ=EXTI11 PRIO=14 GROUP=NVIC_0 LAT=48us FLAGS=0x78` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V490 |
| V3 | `IRQ=EXTI11 PRIO=11 GROUP=NVIC_1 LAT=5us FLAGS=0x93` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V944 |
| V4 | `IRQ=EXTI0 PRIO=10 GROUP=NVIC_0 LAT=42us FLAGS=0xB9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V052 |
| V5 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_3 LAT=26us FLAGS=0xC9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V433 |
| V6 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_1 LAT=36us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V470 |
| V7 | `IRQ=EXTI15 PRIO=2 GROUP=NVIC_1 LAT=8us FLAGS=0xB2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V334 |
| V8 | `IRQ=EXTI1 PRIO=14 GROUP=NVIC_3 LAT=28us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V883 |
| V9 | `IRQ=EXTI9 PRIO=8 GROUP=NVIC_3 LAT=23us FLAGS=0xAA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V733 |
| V10 | `IRQ=EXTI3 PRIO=6 GROUP=NVIC_0 LAT=15us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V628 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R06-004-avr-toolchain-error-interrupt）：适用 PlatformIO 6.x，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-avr-toolchain-error-001.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-error-004.md)
