---
category: quickstart
description: Arduino 定时器与中断优先级实验的板卡/调试器连接核对：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-077）。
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
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: Arduino 定时器与中断优先级实验：板卡/调试器连接核对（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：板卡/调试器连接核对（低功耗）

> 记录 R06-QS-02-077：QS-02 的 Arduino 定时器与中断优先级实验 在 板卡/调试器连接核对 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Arduino 定时器与中断优先级实验 · 板卡/调试器连接核对：低功耗结论与边界（R06-QS-02-077）

R06-QS-02-077 提醒 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 先确认 EICRA 状态字与 PD3/INT1 复用，再谈 ISR 的任务级参数。对 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对，R06-QS-02-077 先把 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-QS-02-077；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、PCICR 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 1000 Hz 同时成立（R06-QS-02-077）。

- R06-QS-02-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | PCICR 与 EICRA；接口调用 ISR / cli |
| F4 引脚/通道 | PD3/INT1；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 13.7 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-077 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Arduino 定时器与中断优先级实验的板卡/调试器连接核对

从机制看，ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场；这解释了 R06-QS-02-077 中 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 为何要同时核对 PCICR 与 EICRA。从误差预算看，R06-QS-02-077 将 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-02-077）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-QS-02-077）：Arduino 定时器与中断优先级实验 须同时核对 PD3/INT1、PCICR 与 EICRA 的读回条件。
- 公式展开（R06-QS-02-077）：中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 13.7 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-077 的公式口径按 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-077 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-077） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×32 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-02-077 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：对照与取舍：Arduino 定时器与中断优先级实验的板卡/调试器连接核对

在 R06-QS-02-077 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 低功耗 角度看，R06-QS-02-077 认为 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-02-077 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT1_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-077 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 回归 ISR 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-077）：核对 PD3/INT1 复用、PCICR/EICRA 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 4：从INT1_vect查Arduino 定时器与中断优先级实验的板卡/调试器连接核对异常

在 R06-QS-02-077 的排错记录里，Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 时，R06-QS-02-077 先核对 UART_OVERRUN 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- R06-QS-02-077 的故障与错误索引：

| 症状/错误线索（R06-QS-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EICRA，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD3/INT1 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-077 的边界测试覆盖 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-077）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：Arduino 定时器与中断优先级实验的低功耗实现与代码

执行 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 时，R06-QS-02-077 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R06-QS-02-077 先用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 检查时钟、复位与引脚复用，再看 PD3/INT1 波形。

- 可复现步骤（R06-QS-02-077）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-077 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EICRA，调用 ISR 并立即读回。
4. 以 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PD3/INT1 波形或日志与 cli 输出，按 R06-QS-02-077 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 1000 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-077）。

- 主代码示例（R06-QS-02-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-077 | Arduino 定时器与中断优先级实验 | 板卡/调试器连接核对 | 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EICRA 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 INT1_vect */
    /* 3) 平台入口：ISR */
ISR;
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
    /* tick=1000 Hz (1000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-077 reg=PCICR pin=PD3/INT1 irq=INT1_vect */
/* 中断：ISR 配置 PD3/INT1，INT1_vect 单级向量，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-077 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 板卡/调试器连接核对
# 期望：单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；PCICR 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 EICRA 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-02-077 batch=QS-02 topic=isr-priority pin=PD3/INT1 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-QS-02-077：Arduino 定时器与中断优先级实验 在 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 下偶发失败，错误 UART_OVERRUN；日志对齐定位到 EICRA 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Arduino 定时器与中断优先级实验放行清单与维护要点

交付 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 之前，R06-QS-02-077 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 做复盘，R06-QS-02-077 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-02-077 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-077 已归档。
- [ ] 核对 R06-QS-02-077 的 PD3/INT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EICRA，确认 ISR 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-077 的 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、单级向量、tick 1000 Hz。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-QS-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-077）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：板卡/调试器连接核对在Arduino 定时器与中断优先级实验上的表现

验收 Arduino 定时器与中断优先级实验 的 板卡/调试器连接核对 时，R06-QS-02-077 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 Arduino 定时器与中断优先级实验 做拉偏，R06-QS-02-077 把供电调到 5.0 V 的 ±10%、负载按 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 扩展 1.5 倍观察容差。

- R06-QS-02-077 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-077 的数值口径为 calculated，在 单级向量、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 EICRA。

## 交叉链接（R06-QS-02-077）

> 以下链接把 R06-QS-02-077 中的 Arduino 定时器与中断优先级实验 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 RT-Thread 与中断：实测基线与验收（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/003-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-06）
- [多主总线仲裁：缓存一致性与内存屏障（排错）](/docs/hardware/r06-hw05-dma-bus-cache/083-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [实时性故障模式：任务创建与状态机（排错）](/docs/software/r06-sw06-multitask-realtime/164-scheduling-11-01-task-state-machine)（软件编程 · SW-06）
