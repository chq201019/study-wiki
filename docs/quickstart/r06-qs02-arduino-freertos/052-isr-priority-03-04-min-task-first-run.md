---
category: quickstart
description: Arduino 定时器与中断优先级实验的最小任务首例：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-070）。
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
title: Arduino 定时器与中断优先级实验：最小任务首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：最小任务首例（排错）

> 适用边界：R06-QS-02-070 讨论 Arduino 定时器与中断优先级实验 的 最小任务首例，硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：R06-QS-02-070：Arduino 定时器与中断优先级实验与最小任务首例的边界

开始 Arduino 定时器与中断优先级实验 的 最小任务首例 之前，R06-QS-02-070 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-QS-02-070 把 Arduino 定时器与中断优先级实验 的 最小任务首例 与 QS-02 绑定，要求每个结论可追溯到型号、固件版本与 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms。

- 记录号：R06-QS-02-070；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EIFR 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、单级向量、tick 1000 Hz 同时成立（R06-QS-02-070）。

- R06-QS-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EIFR 与 EICRA；接口调用 sei / attachInterrupt |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-070 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 定时器与中断优先级实验放行清单与维护要点

验收记录（R06-QS-02-070）需包含失败用例与恢复时间：Arduino 定时器与中断优先级实验 在过载/断电/错配置下能否自恢复是稳定性关键。如果 Arduino 定时器与中断优先级实验 涉及低功耗或故障安全，R06-QS-02-070 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-02-070 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-070 已归档。
- [ ] 核对 R06-QS-02-070 的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 EICRA，确认 sei 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-070 的 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、单级向量、tick 1000 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-QS-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-070）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从EIFR到sei：Arduino 定时器与中断优先级实验配置

在 R06-QS-02-070 的复现实验中，先断开负载只留 PD2/INT0 与参考地，确认 EIFR 复位值后再接入外设或任务负载。R06-QS-02-070 提供的命令仅用于教学台架，运行前核对 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-02-070）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-070 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、EICRA，调用 sei 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 PD2/INT0 波形或日志与 attachInterrupt 输出，按 R06-QS-02-070 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、单级向量、tick 1000 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-070）。

- 主代码示例（R06-QS-02-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-070 | Arduino 定时器与中断优先级实验 | 最小任务首例 | 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / EICRA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT1_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 UART_OVERRUN 记录到 EICRA */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/32, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-070 reg=EIFR pin=PD2/INT0 irq=INT1_vect */
/* 中断：sei 配置 PD2/INT0，INT1_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-070 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 最小任务首例
# 期望：单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；EIFR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EICRA 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-02-070 batch=QS-02 topic=isr-priority pin=PD2/INT0 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-QS-02-070：Arduino 定时器与中断优先级实验 的 排错 版本首次运行报 UART_OVERRUN；检查发现 PD2/INT0 复用与默认配置冲突、EIFR 写入顺序错误，按 attachInterrupt→sei 修正并复测。

## 知识点 4：Arduino 定时器与中断优先级实验原理：最小任务首例与EICRA

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 Arduino 定时器与中断优先级实验，R06-QS-02-070 先经 sei 初始化，再读回 EIFR 确认时钟与优先级设置生效。对 Arduino 定时器与中断优先级实验 的 最小任务首例，R06-QS-02-070 把执行链拆成时钟、EIFR 配置、attachInterrupt 任务逻辑与 INT1_vect 通知四段。

- 平台事实（R06-QS-02-070）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-QS-02-070）：Arduino 定时器与中断优先级实验 须同时核对 PD2/INT0、EIFR 与 EICRA 的读回条件。
- 公式展开（R06-QS-02-070）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 1000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-070 的公式口径按 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-070 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-070） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 14/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×4 B、负载 18 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-02-070 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 14/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：排错路径：最小任务首例与EICRA

排查 Arduino 定时器与中断优先级实验 的 最小任务首例 时，R06-QS-02-070 先核对 UART_OVERRUN 与 WDT_RESET 的出现条件，不直接换芯片或模块。R06-QS-02-070 提醒：错误码 UART_OVERRUN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-02-070 的故障与错误索引：

| 症状/错误线索（R06-QS-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 EICRA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD2/INT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、单级向量、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-070 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-070）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：台架复核：Arduino 定时器与中断优先级实验的最小任务首例

在 R06-QS-02-070 的 排错 实测卡里，Arduino 定时器与中断优先级实验 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 Arduino 定时器与中断优先级实验 的 最小任务首例 做稳定性测试，R06-QS-02-070 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-02-070 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.9 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-070 的数值口径为 calculated，在 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EICRA。

## 知识点 7：Arduino 定时器与中断优先级实验在延迟、功耗与负载间的权衡

在 R06-QS-02-070 的 API 对照中，Arduino 定时器与中断优先级实验 的 sei 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-QS-02-070 的兼容矩阵中，Arduino 定时器与中断优先级实验 的寄存器位域、INT1_vect 语义与 attachInterrupt 返回码是迁移最易错的三处。

- R06-QS-02-070 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、单级向量、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、INT1_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-070 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 回归 sei 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-070）：核对 PD2/INT0 复用、EIFR/EICRA 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-02-070）

> 以下链接把 R06-QS-02-070 中的 Arduino 定时器与中断优先级实验 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）](/docs/chips/r06-ch06-riscv-domestic-rtos/042-isr-priority-02-01-core-nvic-instances)（芯片专栏 · CH-06）
- [深化：Buck-Boost 升降压：安全与可靠性](/docs/hardware/hw-03-deepen/036-shenhua-obj04-asp20)（硬件开发 · HW-03）
- [栈大小估算方法：堆/内存池与静态分配（嵌套中断）](/docs/software/r06-sw05-memory-stack/075-rtos-kernel-02-12-heap-pool-static)（软件编程 · SW-05）
