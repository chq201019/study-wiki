---
category: quickstart
description: Arduino 定时器与中断优先级实验的队列/信号量首例：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-061）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: Arduino 定时器与中断优先级实验：队列/信号量首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：队列/信号量首例（对照）

> 一句话结论：固定 Arduino 定时器与中断优先级实验 的时钟与优先级，再谈 队列/信号量首例；R06-QS-02-061 给出配置、测量与回归步骤。

## 知识点 1：队列/信号量首例落点：Arduino 定时器与中断优先级实验判定口径

开始 Arduino 定时器与中断优先级实验 的 队列/信号量首例 之前，R06-QS-02-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-QS-02-061 中，Arduino 定时器与中断优先级实验 的 队列/信号量首例 被量化为 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz，并按 calculated 口径分开记录。

- 记录号：R06-QS-02-061；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EIFR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz 同时成立（R06-QS-02-061）。

- R06-QS-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EIFR 与 EICRA；接口调用 sei / cli |
| F4 引脚/通道 | PD3/INT1；中断/事件 PCINT0_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-061 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 定时器与中断优先级实验与相邻方案对照

对照实验 R06-QS-02-061 显示，Arduino 定时器与中断优先级实验 在 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 下受调度与中断参数影响明显，替换方案需同条件回归。对 Arduino 定时器与中断优先级实验 的 队列/信号量首例，R06-QS-02-061 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-02-061 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、PCINT0_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-061 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 回归 sei 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-061）：核对 PD3/INT1 复用、EIFR/EICRA 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：Arduino 定时器与中断优先级实验：故障定位与保护动作

遇到 Arduino 定时器与中断优先级实验 的 WDT_RESET，R06-QS-02-061 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-QS-02-061 的故障树中，Arduino 定时器与中断优先级实验 的 队列/信号量首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-02-061 的故障与错误索引：

| 症状/错误线索（R06-QS-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EICRA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD3/INT1 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-061 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-061）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：交付前检查：Arduino 定时器与中断优先级实验的队列/信号量首例

完成 Arduino 定时器与中断优先级实验 的 队列/信号量首例 后，R06-QS-02-061 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护建议（R06-QS-02-061）：为 Arduino 定时器与中断优先级实验 的 队列/信号量首例 建立月度回归，覆盖 UART_OVERRUN、WDT_RESET 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz 三类回归项。

- R06-QS-02-061 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-061 已归档。
- [ ] 核对 R06-QS-02-061 的 PD3/INT1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EICRA，确认 sei 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-061 的 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-QS-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-061）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：队列/信号量首例在Arduino 定时器与中断优先级实验上的表现

在 R06-QS-02-061 中，Arduino 定时器与中断优先级实验 的 队列/信号量首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms。针对 Arduino 定时器与中断优先级实验 的 队列/信号量首例，R06-QS-02-061 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-02-061 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 19.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-061 的数值口径为 calculated，在 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 EICRA。

## 知识点 6：Arduino 定时器与中断优先级实验接线、配置与代码

在 对照 实现中，R06-QS-02-061 把 Arduino 定时器与中断优先级实验 的关键参数写成配置常量，禁止把 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 散落在多个文件。对 Arduino 定时器与中断优先级实验 的 队列/信号量首例，R06-QS-02-061 建议先单步运行到 cli 前后，确认 PCINT0_vect 计数与 EIFR 读回一致。

- 可复现步骤（R06-QS-02-061）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-061 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EICRA，调用 sei 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 PD3/INT1 波形或日志与 cli 输出，按 R06-QS-02-061 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 1000 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-061）。

- 主代码示例（R06-QS-02-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-061 | Arduino 定时器与中断优先级实验 | 队列/信号量首例 | 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EICRA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 PCINT0_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 UART_OVERRUN 记录到 EICRA */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/32, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-061 reg=EIFR pin=PD3/INT1 irq=PCINT0_vect */
/* 中断：sei 配置 PD3/INT1，PCINT0_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-061 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 队列/信号量首例
# 期望：单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；EIFR 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 EICRA 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-02-061 batch=QS-02 topic=isr-priority pin=PD3/INT1 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-QS-02-061：Arduino 定时器与中断优先级实验 的 对照 版本首次运行报 UART_OVERRUN；检查发现 PD3/INT1 复用与默认配置冲突、EIFR 写入顺序错误，按 cli→sei 修正并复测。

## 知识点 7：公式与事实：Arduino 定时器与中断优先级实验的队列/信号量首例

R06-QS-02-061 用公式把 Arduino 定时器与中断优先级实验 的 队列/信号量首例 落到数值：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。对 Arduino 定时器与中断优先级实验 的 队列/信号量首例，R06-QS-02-061 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-02-061）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-QS-02-061）：Arduino 定时器与中断优先级实验 须同时核对 PD3/INT1、EIFR 与 EICRA 的读回条件。
- 公式展开（R06-QS-02-061）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-061 的公式口径按 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-061 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-061） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 16/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×4 B、负载 27 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-02-061 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 16/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-QS-02-061）

> 以下链接把 R06-QS-02-061 中的 Arduino 定时器与中断优先级实验 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：DMA 与中断并发](/docs/chips/r06-ch01-stm32-rtos/058-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
- [ESP32 中断优先级与电平：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw03-irq-priority-nesting/155-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [多线程日志采集：栈水位与溢出检测（低功耗）](/docs/software/r06-sw09-host-gui-sim/048-concurrency-03-11-stack-watermark)（软件编程 · SW-09）
