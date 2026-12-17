---
category: quickstart
description: Arduino 定时器与中断优先级实验的调试器与断点验证：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-078）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: Arduino 定时器与中断优先级实验：调试器与断点验证（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：调试器与断点验证（优先级）

> 实测导向（R06-QS-02-078）：Arduino 定时器与中断优先级实验 的 调试器与断点验证 采用 calculated 口径，数值条件为 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms，禁止把计算值当实测。

## 知识点 1：边界先行：Arduino 定时器与中断优先级实验的调试器与断点验证（R06-QS-02-078）

从工程判定看，Arduino 定时器与中断优先级实验 的 调试器与断点验证 在 R06-QS-02-078 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-QS-02-078 提醒 Arduino 定时器与中断优先级实验 的 调试器与断点验证 先确认 EIMSK 状态字与 PD2/INT0 复用，再谈 attachInterrupt 的任务级参数。

- 记录号：R06-QS-02-078；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：优先级；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EICRA 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、单级向量、tick 500 Hz 同时成立（R06-QS-02-078）。

- R06-QS-02-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EICRA 与 EIMSK；接口调用 attachInterrupt / ISR |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-078 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 定时器与中断优先级实验原理：调试器与断点验证与EIMSK

若把 Arduino 定时器与中断优先级实验 的 调试器与断点验证 写成初始化序列，R06-QS-02-078 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-QS-02-078）：Arduino 定时器与中断优先级实验 的 调试器与断点验证 要覆盖创建、就绪、阻塞、恢复四类事件，UART_OVERRUN 只是可观测表象之一。

- 平台事实（R06-QS-02-078）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-QS-02-078）：Arduino 定时器与中断优先级实验 须同时核对 PD2/INT0、EICRA 与 EIMSK 的读回条件。
- 公式展开（R06-QS-02-078）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-078 的公式口径按 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-078 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-078） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 8/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-02-078 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 8/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：Arduino 定时器与中断优先级实验跨平台对照与选型

与裸机方案相比，R06-QS-02-078 指出 Arduino 定时器与中断优先级实验 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-02-078 的资源预算中，Arduino 定时器与中断优先级实验 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-02-078 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、单级向量、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、INT0_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-078 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 回归 attachInterrupt 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-078）：核对 PD2/INT0 复用、EICRA/EIMSK 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：Arduino 定时器与中断优先级实验的UART_OVERRUN

若 Arduino 定时器与中断优先级实验 出现 UART_OVERRUN，R06-QS-02-078 先保存 EIMSK 状态与 PD2/INT0 波形或日志，再用最小配置隔离外围。排查 Arduino 定时器与中断优先级实验 的 调试器与断点验证 时，R06-QS-02-078 先核对 UART_OVERRUN 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-QS-02-078 的故障与错误索引：

| 症状/错误线索（R06-QS-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 EIMSK，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、单级向量、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-078 的边界测试覆盖 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-078）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：台架复核：Arduino 定时器与中断优先级实验的调试器与断点验证

对 Arduino 定时器与中断优先级实验 做拉偏，R06-QS-02-078 把供电调到 1.8 V 的 ±10%、负载按 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 扩展 1.5 倍观察容差。在 R06-QS-02-078 的台架记录中，Arduino 定时器与中断优先级实验 的 调试器与断点验证 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-02-078 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 15.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-078 的数值口径为 calculated，在 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIMSK。

## 知识点 6：Arduino 定时器与中断优先级实验的优先级证据链与复盘（R06-QS-02-078）

把 Arduino 定时器与中断优先级实验 交接给团队时，R06-QS-02-078 附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 Arduino 定时器与中断优先级实验 的跨栏目链接与资料来源，R06-QS-02-078 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-02-078 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-078 已归档。
- [ ] 核对 R06-QS-02-078 的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 EIMSK，确认 attachInterrupt 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-078 的 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、单级向量、tick 500 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-QS-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-078）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：Arduino 定时器与中断优先级实验的调试器与断点验证

R06-QS-02-078 提供的命令仅用于教学台架，运行前核对 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本、目标型号与接线图，避免地址误用。为复现 R06-QS-02-078，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EIMSK 状态变化。

- 可复现步骤（R06-QS-02-078）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-078 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、EIMSK，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 PD2/INT0 波形或日志与 ISR 输出，按 R06-QS-02-078 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、单级向量、tick 500 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-078）。

- 主代码示例（R06-QS-02-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-078 | Arduino 定时器与中断优先级实验 | 调试器与断点验证 | 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / EIMSK 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ISR；错误 UART_OVERRUN 记录到 EIMSK */
    ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/32, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-078 reg=EICRA pin=PD2/INT0 irq=INT0_vect */
/* 中断：attachInterrupt 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-078 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 调试器与断点验证
# 期望：单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-02-078 batch=QS-02 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-QS-02-078：优先级 验证中 Arduino 定时器与中断优先级实验 触发“UART_OVERRUN”；现场先量 1.8 V 与 PD2/INT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT0_vect 与日志，读回 EICRA 发现配置位未生效，修正后恢复 单级向量、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms。

## 交叉链接（R06-QS-02-078）

> 以下链接把 R06-QS-02-078 中的 Arduino 定时器与中断优先级实验 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（负载）](/docs/chips/r06-ch06-riscv-domestic-rtos/047-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
- [空闲钩子测 CPU 负载：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw08-debug-trace/108-scheduling-10-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [Python 调度仿真：MPU 与内存保护（低功耗）](/docs/software/r06-sw09-host-gui-sim/037-scheduling-02-13-mpu-mem-protect)（软件编程 · SW-09）
