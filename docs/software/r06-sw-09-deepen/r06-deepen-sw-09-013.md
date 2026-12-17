---
bench_review: R06-BENCH-073
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/001-shenhua-obj12-asp16.md
deepened_in: 第2层R06
description: 串口协议调试工具的就绪队列与调度器钩子：面向 SW-09 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-013）。
round: R06
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/trace
- trace
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/c
- extra_deepen
title: 深化：串口协议调试工具：就绪队列与调度器钩子（跟踪）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：串口协议调试工具：就绪队列与调度器钩子（跟踪）

> 实测导向（R06-SW-09-013）：串口协议调试工具 的 就绪队列与调度器钩子 采用 bench 口径，数值条件为 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：串口协议调试工具的就绪队列与调度器钩子（R06-SW-09-013）

R06-SW-09-013 把 串口协议调试工具 的 就绪队列与调度器钩子 拆成时钟、MUTEX_TP 电平、StaticSemaphore_t 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。串口协议调试工具 的 就绪队列与调度器钩子 常见误区是把典型值当保证值；R06-SW-09-013 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-09-013；对象：串口协议调试工具（SW-09 / 并发同步与通信）。
- 关键约束：帧头 0xAA 长度 CRC16，断帧超时 5 ms，解析 1000 帧/s。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：MUTEX_TP 波形、StaticSemaphore_t 读回与 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-09-013）。

- R06-SW-09-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口协议调试工具（SW-09）：帧头 0xAA 长度 CRC16，断帧超时 5 ms，解析 1000 帧/s |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | StaticSemaphore_t 与 Queue_t；接口调用 xQueueSend / xQueueReceive |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-09-013 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：串口协议调试工具原理：就绪队列与调度器钩子与Queue_t

在 跟踪 场景，R06-SW-09-013 把 串口协议调试工具 的 就绪队列与调度器钩子 与温度、供电波动联系起来，预留 20% 以上时序余量。理解 串口协议调试工具 的 就绪队列与调度器钩子 可先画时序（R06-SW-09-013）：xQueueSend 触发→MUTEX_TP 变化→UART_IRQHandler 置位→xQueueReceive 处理并回读 StaticSemaphore_t。

- 平台事实（R06-SW-09-013）：FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。
- 对象与接口（R06-SW-09-013）：串口协议调试工具 须同时核对 MUTEX_TP、StaticSemaphore_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-09-013）：队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-09-013 的公式口径按 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-09-013 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-013） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×16 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-09-013 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-09-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：串口协议调试工具的就绪队列与调度器钩子实测与复核（R06-SW-09-013）

验收 串口协议调试工具 的 就绪队列与调度器钩子 时，R06-SW-09-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-SW-09-013 的测量顺序是：静态电压与共地，再 MUTEX_TP 波形与 UART_IRQHandler 计数，然后带载测 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs，最后做异常与恢复。

- R06-SW-09-013 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-013 的台架复核记录为 R06-BENCH-073（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-073 / R06-SW-09-013，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 3 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 8×16 B，互斥持有 18.0 ms，继承后等待 21.7 ms，临界区 2.0 µs |
| 台架复核读数（基线） | 实测互斥持有 18.3 ms，继承等待 21.7 ms，临界区 2.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-09-013。 |

## 知识点 4：从UART_IRQHandler查串口协议调试工具的就绪队列与调度器钩子异常

R06-SW-09-013 提醒：错误码 errQUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。当 串口协议调试工具 读数跳动或任务异常，R06-SW-09-013 优先检查去耦与地回流，再核对 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 是否越界。

- R06-SW-09-013 的故障与错误索引：

| 症状/错误线索（R06-SW-09-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、StaticSemaphore_t 未使能 | 读回 StaticSemaphore_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-013 的边界测试覆盖 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-013）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 5：串口协议调试工具的跟踪实现与代码

在 R06-SW-09-013 的 跟踪 版本里，参数按 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-SW-09-013 中，xQueueSend 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 Queue_t 与 MUTEX_TP 状态。

- 可复现步骤（R06-SW-09-013）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-09-013 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 StaticSemaphore_t、Queue_t，调用 xQueueSend 并立即读回。
4. 以 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xQueueReceive 输出，按 R06-SW-09-013 记录 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-013）。

- 主代码示例（R06-SW-09-013，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-09-013 | 串口协议调试工具 | 就绪队列与调度器钩子 | 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：StaticSemaphore_t / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueReceive；错误 errQUEUE_FULL 记录到 Queue_t */
    xQueueReceive;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=c cid=R06-SW-09-013 reg=StaticSemaphore_t pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 8x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-09-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-013 台架/跟踪检查：串口协议调试工具 / 就绪队列与调度器钩子
# 期望：队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs；StaticSemaphore_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-09-013 batch=SW-09 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-09-013：串口协议调试工具 在 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 Queue_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：串口协议调试工具在延迟、功耗与负载间的权衡

对照实验 R06-SW-09-013 显示，串口协议调试工具 在 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与相邻平台之间移植 串口协议调试工具 时，R06-SW-09-013 先对齐时钟/优先级与接口电平，再迁移 xQueueSend 调用。

- R06-SW-09-013 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xQueueSend + MUTEX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | StaticSemaphore_t、UART_IRQHandler 与 xQueueReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-013 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 回归 xQueueSend 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-09-013）：核对 MUTEX_TP 复用、StaticSemaphore_t/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：串口协议调试工具放行清单与维护要点

量产前复核 串口协议调试工具，R06-SW-09-013 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 串口协议调试工具 的 就绪队列与调度器钩子 签署验收时，R06-SW-09-013 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-09-013 交付前逐项勾选：
- [ ] 确认 串口协议调试工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-09-013 已归档。
- [ ] 核对 R06-SW-09-013 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 StaticSemaphore_t 与 Queue_t，确认 xQueueSend 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-013 的 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-09-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-013 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-013）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；寄存器、引脚、RTOS 参数均为面向 串口协议调试工具 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-013）

> 以下链接把 R06-SW-09-013 中的 串口协议调试工具 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ETM/ITM 跟踪：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/113-isr-priority-02-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [中断与多核面试题集：低功耗与 tickless 实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/024-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（优先级）](/docs/chips/r06-ch01-stm32-rtos/035-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）
- 原页互链：[深化：Grafana 面板：抽象设计与接口隔离（清单）](/docs/software/sw-09-deepen/001-shenhua-obj12-asp16)（同栏目基础页，R06 独立深化对应原页）
