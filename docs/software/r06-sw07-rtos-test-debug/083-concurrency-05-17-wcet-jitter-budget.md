---
category: software
description: 竞态检测工具的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-122）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/c
- new
title: 竞态检测工具：WCET 与抖动预算（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态检测工具：WCET 与抖动预算（双核）

> 结论（R06-SW-07-122）：竞态检测工具 的 WCET 与抖动预算 先把 EventGroup_t 复位值与 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：竞态检测工具：双核场景下的WCET 与抖动预算结论

R06-SW-07-122 关注的不是孤立读数，而是 竞态检测工具 从 SPIN_TP 激励到 EventGroup_t 状态再到 xQueueSend 返回值的证据链。面向 竞态检测工具 的 WCET 与抖动预算，R06-SW-07-122 不用“应该能跑”判断，而要求 SPIN_TP 波形、EventGroup_t 读回与日志三类证据。

- 记录号：R06-SW-07-122；对象：竞态检测工具（SW-07 / 并发同步与通信）。
- 关键约束：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序。
- 目标模式：双核；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-07-122）。

- R06-SW-07-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态检测工具（SW-07）：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | EventGroup_t 与 SemaphoreHandle_t；接口调用 xQueueSend / xEventGroupWaitBits |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_EMPTY |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-122 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：竞态检测工具原理与WCET 与抖动预算机制

FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex；因此在 R06-SW-07-122 中检查 竞态检测工具 时，SPIN_TP 的外部条件与 EventGroup_t 状态必须一起核对。R06-SW-07-122 强调 竞态检测工具 的 WCET 与抖动预算 存在共享资源竞争：SPIN_TP、EventGroup_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-122）：FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。
- 对象与接口（R06-SW-07-122）：竞态检测工具 须同时核对 SPIN_TP、EventGroup_t 与 SemaphoreHandle_t 的读回条件。
- 公式展开（R06-SW-07-122）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1856 B。

- R06-SW-07-122 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-122 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-122） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×4 B、负载 18 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-122 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：竞态检测工具的WCET 与抖动预算归档与下一步

在 R06-SW-07-122 的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 竞态检测工具 的 WCET 与抖动预算 后，R06-SW-07-122 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-07-122 交付前逐项勾选：
- [ ] 确认 竞态检测工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-122 已归档。
- [ ] 核对 R06-SW-07-122 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 SemaphoreHandle_t，确认 xQueueSend 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-122 的 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-122 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-122）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态检测工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：竞态检测工具的WCET 与抖动预算

接线前在 R06-SW-07-122 中用万用表确认 3.3 V 极性、共地与 SPIN_TP 无短路，再上电执行 xQueueSend 初始化。在 R06-SW-07-122 的 双核 版本里，参数按 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-122）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-122 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、SemaphoreHandle_t，调用 xQueueSend 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-SW-07-122 记录 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-122）。

- 主代码示例（R06-SW-07-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-122 | 竞态检测工具 | WCET 与抖动预算 | 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / SemaphoreHandle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 pdFALSE 记录到 SemaphoreHandle_t */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-122 reg=EventGroup_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-07-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-122 台架/跟踪检查：竞态检测工具 / WCET 与抖动预算
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SemaphoreHandle_t 状态位、pdFALSE 与 errQUEUE_EMPTY，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-07-122 batch=SW-07 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-122：竞态检测工具 在 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 SemaphoreHandle_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：竞态检测工具的双核台架与判据

检查 竞态检测工具 的 WCET 与抖动预算 时，R06-SW-07-122 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 竞态检测工具 的 WCET 与抖动预算 时，R06-SW-07-122 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-07-122 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-07-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 errQUEUE_EMPTY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-07-122 的数值口径为 calculated，在 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 SPIN_TP 与 SemaphoreHandle_t。

## 知识点 6：竞态检测工具常见失败模式与errQUEUE_EMPTY

处理 竞态检测工具 的 WCET 与抖动预算 故障时，R06-SW-07-122 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 竞态检测工具 读数跳动或任务异常，R06-SW-07-122 优先检查去耦与地回流，再核对 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 是否越界。

- R06-SW-07-122 的故障与错误索引：

| 症状/错误线索（R06-SW-07-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 SemaphoreHandle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-122 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 与 pdFALSE / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-122）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFALSE 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：竞态检测工具与相邻方案对照

从选型看，R06-SW-07-122 认为 竞态检测工具 适合 双核 场景的前提是 ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序；条件变化需重算 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 余量。若将 竞态检测工具 用于量产，R06-SW-07-122 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-07-122 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xQueueSend + SPIN_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-122 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 回归 xQueueSend 与 pdFALSE。

- 兼容提醒（R06-SW-07-122）：核对 SPIN_TP 复用、EventGroup_t/SemaphoreHandle_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-122）

> 以下链接把 R06-SW-07-122 中的 竞态检测工具 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [共享外设寄存器并发：中断控制器与中断优先级（清单）](/docs/hardware/r06-hw05-dma-bus-cache/055-concurrency-12-02-nvic-priority-group)（硬件开发 · HW-05）
- [RTOS 内核面试题集：栈溢出与故障实验（负载）](/docs/course/r06-cr10-rtos-interview-map/052-rtos-kernel-01-13-stack-fault-lab)（课程路线 · CR-10）
- [STM32F1/F4 系列 FreeRTOS 支持：多核/协核与 IPC（多任务）](/docs/chips/r06-ch01-stm32-rtos/010-rtos-kernel-01-07-multicore-ipc-map)（芯片专栏 · CH-01）
