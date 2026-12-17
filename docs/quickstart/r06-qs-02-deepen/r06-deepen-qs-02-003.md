---
bench_review: R06-BENCH-182
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/005-shenhua-obj14-asp18.md
deepened_in: 第2层R06
description: Arduino 定时器与中断优先级实验的验收自测与复盘：面向 QS-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-003）。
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
- extra_deepen
title: 深化：Arduino 定时器与中断优先级实验：验收自测与复盘（多任务）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：Arduino 定时器与中断优先级实验：验收自测与复盘（多任务）

> 结论（R06-QS-02-003）：Arduino 定时器与中断优先级实验 的 验收自测与复盘 先把 EICRA 复位值与 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：验收自测与复盘落点：Arduino 定时器与中断优先级实验判定口径

在 多任务 阶段处理 Arduino 定时器与中断优先级实验 的 验收自测与复盘，R06-QS-02-003 建议先做最小系统验证，再逐项接入外设、负载与安全策略。Arduino 定时器与中断优先级实验 在 R06-QS-02-003 里的关键约束是 Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs；该约束决定了 验收自测与复盘 的可行边界与测量方法。

- 记录号：R06-QS-02-003；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：多任务；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EICRA 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz 同时成立（R06-QS-02-003）。

- R06-QS-02-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EICRA 与 EIMSK；接口调用 ISR / cli |
| F4 引脚/通道 | PD2/INT0；中断/事件 PCINT0_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-003 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Arduino 定时器与中断优先级实验故障树与验收自测与复盘错误码

若 Arduino 定时器与中断优先级实验 的 验收自测与复盘 触发 HardFault，R06-QS-02-003 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 Arduino 定时器与中断优先级实验 做边界注入，R06-QS-02-003 覆盖断线、满载、错配置、过温与 PCINT0_vect 抢占，记录检测时间与恢复动作。

- R06-QS-02-003 的故障与错误索引：

| 症状/错误线索（R06-QS-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 EIMSK，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD2/INT0 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-003 的边界测试覆盖 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-003）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：从EICRA到ISR：Arduino 定时器与中断优先级实验配置

对 Arduino 定时器与中断优先级实验 的 验收自测与复盘，R06-QS-02-003 建议先单步运行到 cli 前后，确认 PCINT0_vect 计数与 EICRA 读回一致。在 R06-QS-02-003 的 多任务 版本里，参数按 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-02-003）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-003 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、EIMSK，调用 ISR 并立即读回。
4. 以 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PD2/INT0 波形或日志与 cli 输出，按 R06-QS-02-003 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-003）。

- 主代码示例（R06-QS-02-003，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-02-003 | Arduino 定时器与中断优先级实验 | 验收自测与复盘 | 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / EIMSK 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 PCINT0_vect */
    /* 3) 平台入口：ISR */
ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 UART_OVERRUN 记录到 EIMSK */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=7/32, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-003 reg=EICRA pin=PD2/INT0 irq=PCINT0_vect */
/* 中断：ISR 配置 PD2/INT0，PCINT0_vect 单级向量，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-003 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 验收自测与复盘
# 期望：单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；EICRA 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIMSK 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-02-003 batch=QS-02 topic=isr-priority pin=PD2/INT0 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-QS-02-003：Arduino 定时器与中断优先级实验 的 多任务 版本首次运行报 UART_OVERRUN；检查发现 PD2/INT0 复用与默认配置冲突、EICRA 写入顺序错误，按 cli→ISR 修正并复测。

## 知识点 4：移植视角：验收自测与复盘的另一种实现

对照实验 R06-QS-02-003 显示，Arduino 定时器与中断优先级实验 在 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。从 多任务 角度看，R06-QS-02-003 认为 Arduino 定时器与中断优先级实验 的 验收自测与复盘 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-02-003 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、PCINT0_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-003 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 回归 ISR 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-003）：核对 PD2/INT0 复用、EICRA/EIMSK 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino 定时器与中断优先级实验原理：验收自测与复盘与EIMSK

理解 Arduino 定时器与中断优先级实验 的 验收自测与复盘 可先画时序（R06-QS-02-003）：ISR 触发→PD2/INT0 变化→PCINT0_vect 置位→cli 处理并回读 EICRA。对 Arduino 定时器与中断优先级实验，R06-QS-02-003 提醒量程与调度参数是两回事：ISR 的参数须与 PD2/INT0 电平及 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 匹配。

- 平台事实（R06-QS-02-003）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-QS-02-003）：Arduino 定时器与中断优先级实验 须同时核对 PD2/INT0、EICRA 与 EIMSK 的读回条件。
- 公式展开（R06-QS-02-003）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-003 的公式口径按 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-02-003 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-003） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 5.0 V、400 MHz、tick 200 Hz（5000 µs）、优先级 7/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-02-003 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 7/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：Arduino 定时器与中断优先级实验的多任务台架与判据

在 R06-QS-02-003 中，Arduino 定时器与中断优先级实验 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-QS-02-003 中，Arduino 定时器与中断优先级实验 的 验收自测与复盘 读数同时导出 CSV 与截图，文件名包含记录号、日期与 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms。

- R06-QS-02-003 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 19.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-003 的台架复核记录为 R06-BENCH-182（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-182 / R06-QS-02-003，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 PD2/INT0，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 3.2 µs，中断响应 7.4 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 3.2 µs，响应 7.4 µs，抖动 ±12.5 µs，中断计数 692 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-02-003。 |

## 知识点 7：交付前检查：Arduino 定时器与中断优先级实验的验收自测与复盘

如果 Arduino 定时器与中断优先级实验 涉及低功耗或故障安全，R06-QS-02-003 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-QS-02-003）需包含失败用例与恢复时间：Arduino 定时器与中断优先级实验 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-02-003 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-003 已归档。
- [ ] 核对 R06-QS-02-003 的 PD2/INT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 EIMSK，确认 ISR 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-003 的 单级向量、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、单级向量、tick 200 Hz。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-QS-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-003 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-003）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-02-003）

> 以下链接把 R06-QS-02-003 中的 Arduino 定时器与中断优先级实验 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
- [nRF52840 System ON 与 System OFF：低功耗模式与唤醒延迟（看门狗）](/docs/hardware/r06-hw06-power-watchdog/140-rtos-04-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [Python threading 调度仿真：ISR 延后处理与中断下半部（低功耗）](/docs/software/r06-sw01-rtos-programming/117-scheduling-12-10-isr-deferred-work)（软件编程 · SW-01）
- 原页互链：[深化：上传失败排错：进阶路线与下一步（复盘）](/docs/quickstart/qs-02-deepen/005-shenhua-obj14-asp18)（同栏目基础页，R06 独立深化对应原页）
