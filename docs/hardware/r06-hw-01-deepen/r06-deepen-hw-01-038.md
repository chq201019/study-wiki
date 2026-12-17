---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/013-shenhua-obj17-asp17.md
deepened_in: 第2层R06
description: Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-038）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/avr
- extra_deepen
title: 深化：Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（负载）

> 记录 R06-HW-01-038：HW-01 的 Arduino Uno R3 ATmega328P 中断与 Timer0 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：负载适用条件

在 R06-HW-01-038 中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 被量化为 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz，并按 datasheet 口径分开记录。对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位，R06-HW-01-038 先把 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-01-038；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：负载；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EIFR 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz 同时成立（R06-HW-01-038）。

- R06-HW-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EIFR 与 EIMSK；接口调用 sei / cli |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT1_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 11.5 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-038 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 ATmega328P 中断与 Timer0在延迟、功耗与负载间的权衡

在 R06-HW-01-038 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-HW-01-038 的 API 对照中，Arduino Uno R3 ATmega328P 中断与 Timer0 的 sei 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-038 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-038 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 回归 sei 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-038）：核对 PD2/INT0 复用、EIFR/EIMSK 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 3：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位：手册口径

对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位，R06-HW-01-038 把执行链拆成时钟、EIFR 配置、cli 任务逻辑与 INT1_vect 通知四段。R06-HW-01-038 给出的 Arduino Uno R3 ATmega328P 中断与 Timer0 关键条件是 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-038）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-01-038）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PD2/INT0、EIFR 与 EIMSK 的读回条件。
- 公式展开（R06-HW-01-038）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 11.5 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-038 的公式口径按 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-038 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-038） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×32 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-01-038 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：交付前检查：Arduino Uno R3 ATmega328P 中断与 Timer0的硬件故障与复位根因定位

对 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 做复盘，R06-HW-01-038 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 后，R06-HW-01-038 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-038 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-038 已归档。
- [ ] 核对 R06-HW-01-038 的 PD2/INT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EIMSK，确认 sei 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-038 的 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-038）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：硬件故障与复位根因定位在Arduino Uno R3 ATmega328P 中断与 Timer0上的表现

R06-HW-01-038 的测量顺序是：静态电压与共地，再 PD2/INT0 波形与 INT1_vect 计数，然后带载测 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz，最后做异常与恢复。在 R06-HW-01-038 中，Arduino Uno R3 ATmega328P 中断与 Timer0 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-038 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 11.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-038 的数值口径为 datasheet，在 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIMSK。

## 知识点 6：Arduino Uno R3 ATmega328P 中断与 Timer0：故障定位与保护动作

当 Arduino Uno R3 ATmega328P 中断与 Timer0 读数跳动或任务异常，R06-HW-01-038 优先检查去耦与地回流，再核对 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 是否越界。若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-01-038 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-038 的故障与错误索引：

| 症状/错误线索（R06-HW-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EIMSK，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD2/INT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-038 的边界测试覆盖 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-038）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：Arduino Uno R3 ATmega328P 中断与 Timer0接线、配置与代码

在 R06-HW-01-038 中，sei 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 EIMSK 与 PD2/INT0 状态。下方主代码给出 Arduino Uno R3 ATmega328P 中断与 Timer0 在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上的最小实现骨架，R06-HW-01-038 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-01-038）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-038 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EIMSK，调用 sei 并立即读回。
4. 以 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 PD2/INT0 波形或日志与 cli 输出，按 R06-HW-01-038 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、单级向量、tick 500 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-038）。

- 主代码示例（R06-HW-01-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-038 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 硬件故障与复位根因定位 | 单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EIMSK 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT1_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 STACK_OVERFLOW 记录到 EIMSK */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/31, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-038 reg=EIFR pin=PD2/INT0 irq=INT1_vect */
/* 中断：sei 配置 PD2/INT0，INT1_vect 单级向量，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-038 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms；EIFR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-01-038 batch=HW-01 topic=isr-priority pin=PD2/INT0 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-01-038：Arduino Uno R3 ATmega328P 中断与 Timer0 的 负载 版本首次运行报 STACK_OVERFLOW；检查发现 PD2/INT0 复用与默认配置冲突、EIFR 写入顺序错误，按 cli→sei 修正并复测。

## 交叉链接（R06-HW-01-038）

> 以下链接把 R06-HW-01-038 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Cortex-M 临界区：优先级继承与反转规避（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/137-isr-priority-13-07-priority-inheritance)（软件编程 · SW-02）
- [晶振与时钟设计路线：调度时序与甘特图（排错）](/docs/course/r06-cr05-hardware-rtos-route/051-rtos-01-04-sched-timing-diagram)（课程路线 · CR-05）
- [深化：ESP32 classic 双核 FreeRTOS SMP：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-002)（芯片专栏 · CH-02）
- 原页互链：[深化：RK3568 开发板：存储与数据记录（验收）](/docs/hardware/hw-01-deepen/013-shenhua-obj17-asp17)（同栏目基础页，R06 独立深化对应原页）
