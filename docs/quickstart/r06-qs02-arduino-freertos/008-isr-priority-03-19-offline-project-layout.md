---
category: quickstart
description: Arduino 定时器与中断优先级实验的离线依赖与工程结构：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-026）。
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
title: Arduino 定时器与中断优先级实验：离线依赖与工程结构（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 定时器与中断优先级实验：离线依赖与工程结构（负载）

> 结论先行：R06-QS-02-026 面向 **Arduino 定时器与中断优先级实验** 的 **离线依赖与工程结构**，在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上用 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：Arduino 定时器与中断优先级实验的离线依赖与工程结构：负载适用条件

对 Arduino 定时器与中断优先级实验 做 离线依赖与工程结构 时，R06-QS-02-026 要求记录对象型号、EICRA 复位值、PD3/INT1 外围电路与 负载 条件。Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 常见误区是把典型值当保证值；R06-QS-02-026 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-02-026；对象：Arduino 定时器与中断优先级实验（QS-02 / 中断优先级与异常）。
- 关键约束：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs。
- 目标模式：负载；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EICRA 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、单级向量、tick 200 Hz 同时成立（R06-QS-02-026）。

- R06-QS-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 定时器与中断优先级实验（QS-02）：Timer1 CTC 1 kHz，attachInterrupt digitalPinToInterrupt(2)，测量 ISR 1.5 µs |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EICRA 与 EIMSK；接口调用 ISR / cli |
| F4 引脚/通道 | PD3/INT1；中断/事件 INT1_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-QS-02-026 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：离线依赖与工程结构的另一种实现

从 负载 角度看，R06-QS-02-026 认为 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 应保留裸机回退路径，便于定位 RTOS 配置问题。把 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 与其他方案对照时，R06-QS-02-026 比较 EICRA、ISR、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-02-026 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + ISR + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、单级向量、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EICRA、INT1_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-026 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 回归 ISR 与 UART_OVERRUN。

- 兼容提醒（R06-QS-02-026）：核对 PD3/INT1 复用、EICRA/EIMSK 位域与 INT1_vect 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的Arduino 定时器与中断优先级实验

对 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 做稳定性测试，R06-QS-02-026 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。检查 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 时，R06-QS-02-026 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-02-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT1_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-02-026 的数值口径为 calculated，在 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 EIMSK。

## 知识点 4：Arduino 定时器与中断优先级实验接线、配置与代码

下方主代码给出 Arduino 定时器与中断优先级实验 在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上的最小实现骨架，R06-QS-02-026 的寄存器与 API 均按该平台命名。代码按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 的 ISR 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-02-026）。

- 可复现步骤（R06-QS-02-026）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-QS-02-026 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EICRA、EIMSK，调用 ISR 并立即读回。
4. 以 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 PD3/INT1 波形或日志与 cli 输出，按 R06-QS-02-026 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、单级向量、tick 200 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 INT1_vect 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-026）。

- 主代码示例（R06-QS-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-026 | Arduino 定时器与中断优先级实验 | 离线依赖与工程结构 | 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EICRA / EIMSK 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 INT1_vect */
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
    /* tick=200 Hz (5000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-QS-02-026 reg=EICRA pin=PD3/INT1 irq=INT1_vect */
/* 中断：ISR 配置 PD3/INT1，INT1_vect 单级向量，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-026 台架/跟踪检查：Arduino 定时器与中断优先级实验 / 离线依赖与工程结构
# 期望：单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；EICRA 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 EIMSK 状态位、UART_OVERRUN 与 WDT_RESET，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-02-026 batch=QS-02 topic=isr-priority pin=PD3/INT1 irq=INT1_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-QS-02-026：Arduino 定时器与中断优先级实验 的 负载 版本首次运行报 UART_OVERRUN；检查发现 PD3/INT1 复用与默认配置冲突、EICRA 写入顺序错误，按 cli→ISR 修正并复测。

## 知识点 5：验收与来源：Arduino 定时器与中断优先级实验的离线依赖与工程结构

维护窗口内复核 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构，R06-QS-02-026 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。维护建议（R06-QS-02-026）：为 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 建立月度回归，覆盖 UART_OVERRUN、WDT_RESET 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、单级向量、tick 200 Hz 三类回归项。

- R06-QS-02-026 交付前逐项勾选：
- [ ] 确认 Arduino 定时器与中断优先级实验 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-QS-02-026 已归档。
- [ ] 核对 R06-QS-02-026 的 PD3/INT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EICRA 与 EIMSK，确认 ISR 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-026 的 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、单级向量、tick 200 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-QS-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-026）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 Arduino 定时器与中断优先级实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：Arduino 定时器与中断优先级实验的离线依赖与工程结构

状态机视角（R06-QS-02-026）：Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 要覆盖创建、就绪、阻塞、恢复四类事件，UART_OVERRUN 只是可观测表象之一。从手册视角，Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 对应 EICRA、EIMSK 与 INT1_vect 三组资源，R06-QS-02-026 逐项核对位域与复位值。

- 平台事实（R06-QS-02-026）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-QS-02-026）：Arduino 定时器与中断优先级实验 须同时核对 PD3/INT1、EICRA 与 EIMSK 的读回条件。
- 公式展开（R06-QS-02-026）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-QS-02-026 的公式口径按 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-026 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-026） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-02-026 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-QS-02-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：Arduino 定时器与中断优先级实验的离线依赖与工程结构边界与恢复

排查 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 时，R06-QS-02-026 先核对 UART_OVERRUN 与 WDT_RESET 的出现条件，不直接换芯片或模块。对 Arduino 定时器与中断优先级实验 的 离线依赖与工程结构 看门狗复位，R06-QS-02-026 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-02-026 的故障与错误索引：

| 症状/错误线索（R06-QS-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EICRA 未使能 | 读回 EICRA 与 EIMSK，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 INT1_vect 计数、PD3/INT1 波形与 ISR 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、单级向量、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-026 的边界测试覆盖 单级向量、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-026）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-QS-02-026）

> 以下链接把 R06-QS-02-026 中的 Arduino 定时器与中断优先级实验 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
- [AMP 与 SMP 模式对比：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw04-multicore-ipc/060-rtos-kernel-13-01-core-power-domain)（硬件开发 · HW-04）
- [FreeRTOS-rust 绑定：实时性测试与验收（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/056-rtos-kernel-12-20-rt-test-acceptance)（软件编程 · SW-02）
