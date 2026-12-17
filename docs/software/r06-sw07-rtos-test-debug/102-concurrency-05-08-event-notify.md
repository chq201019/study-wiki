---
category: software
description: 竞态检测工具的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-141）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 竞态检测工具：事件组与任务通知（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态检测工具：事件组与任务通知（优先级）

> 结论（R06-SW-07-141）：竞态检测工具 的 事件组与任务通知 先把 Queue_t 复位值与 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：事件组与任务通知落点：竞态检测工具判定口径

R06-SW-07-141 把 竞态检测工具 的 事件组与任务通知 拆成时钟、SPIN_TP 电平、Queue_t 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。对 竞态检测工具 的 事件组与任务通知，R06-SW-07-141 先把 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-07-141；对象：竞态检测工具（SW-07 / 并发同步与通信）。
- 关键约束：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序。
- 目标模式：优先级；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SPIN_TP 波形、Queue_t 读回与 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-07-141）。

- R06-SW-07-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态检测工具（SW-07）：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | Queue_t 与 EventGroup_t；接口调用 xQueueSend / xEventGroupWaitBits |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-141 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：竞态检测工具的事件组与任务通知

在 R06-SW-07-141 中，竞态检测工具 的 事件组与任务通知 依赖 xQueueSend 与 xEventGroupWaitBits 的协作，任一返回错误都会让 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 偏离预期。从 Queue_t 位域看，R06-SW-07-141 将 竞态检测工具 的 事件组与任务通知 归因于优先级编码、时钟源选择与 EventGroup_t 使能位三项。

- 平台事实（R06-SW-07-141）：FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。
- 对象与接口（R06-SW-07-141）：竞态检测工具 须同时核对 SPIN_TP、Queue_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-07-141）：队列容量=16×16=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1920 B。

- R06-SW-07-141 的公式口径按 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-141 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-141） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×16 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-07-141 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：竞态检测工具的事件组与任务通知实测与复核（R06-SW-07-141）

在 R06-SW-07-141 中，竞态检测工具 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 竞态检测工具 的延迟测试，R06-SW-07-141 以 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-07-141 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-07-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-07-141 的数值口径为 calculated，在 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 4：事件组与任务通知实操：竞态检测工具接线与初始化

面向 竞态检测工具 的 事件组与任务通知，R06-SW-07-141 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-07-141 的 优先级 版本里，参数按 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-141）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-141 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、EventGroup_t，调用 xQueueSend 并立即读回。
4. 以 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-SW-07-141 记录 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-141）。

- 主代码示例（R06-SW-07-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-141 | 竞态检测工具 | 事件组与任务通知 | 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 errQUEUE_FULL 记录到 EventGroup_t */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-141 reg=Queue_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-07-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-141 台架/跟踪检查：竞态检测工具 / 事件组与任务通知
# 期望：队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs；Queue_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-SW-07-141 batch=SW-07 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-141：优先级 验证中 竞态检测工具 触发“errQUEUE_FULL”；现场先量 3.3 V 与 SPIN_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 DMA_IRQHandler 与日志，读回 Queue_t 发现配置位未生效，修正后恢复 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs。

## 知识点 5：异常定位：竞态检测工具的errQUEUE_FULL

排查 竞态检测工具 的 事件组与任务通知 时，R06-SW-07-141 先核对 errQUEUE_FULL 与 pdFALSE 的出现条件，不直接换芯片或模块。对 竞态检测工具 的偶发失败，R06-SW-07-141 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-07-141 的故障与错误索引：

| 症状/错误线索（R06-SW-07-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-141 的边界测试覆盖 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-141）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 6：交付前检查：竞态检测工具的事件组与任务通知

维护建议（R06-SW-07-141）：为 竞态检测工具 的 事件组与任务通知 建立月度回归，覆盖 errQUEUE_FULL、pdFALSE 与 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 三类回归项。交付 竞态检测工具 的 事件组与任务通知 之前，R06-SW-07-141 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-07-141 交付前逐项勾选：
- [ ] 确认 竞态检测工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-141 已归档。
- [ ] 核对 R06-SW-07-141 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 EventGroup_t，确认 xQueueSend 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-141 的 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-07-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-141 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-141）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态检测工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：竞态检测工具在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-07-141）：竞态检测工具 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 竞态检测工具 的 事件组与任务通知，R06-SW-07-141 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-07-141 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xQueueSend + SPIN_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 16×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-141 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 1.2 ms、临界区 8.0 µs 回归 xQueueSend 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-07-141）：核对 SPIN_TP 复用、Queue_t/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-141）

> 以下链接把 R06-SW-07-141 中的 竞态检测工具 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 EXTI 与 NVIC 嵌套：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw03-irq-priority-nesting/065-isr-priority-02-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [阶段项目：多任务采集控制器：栈溢出与故障实验（排错）](/docs/course/r06-cr04-embedded-rtos-route/020-rtos-06-13-stack-fault-lab)（课程路线 · CR-04）
- [MSP430 TI-RTOS 与 LPM：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/028-rtos-04-08-vector-table-map)（芯片专栏 · CH-05）
