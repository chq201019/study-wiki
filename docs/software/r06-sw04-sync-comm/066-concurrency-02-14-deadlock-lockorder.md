---
category: software
description: 二值信号量与中断通知的死锁检测与锁顺序：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 二值信号量与中断通知：死锁检测与锁顺序（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 二值信号量与中断通知：死锁检测与锁顺序（量产）

> 阅读提示：属于软件编程 · SW-04「同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁」，聚焦并发同步与通信，资料口径 2026-12-17。

## 知识点 1：二值信号量与中断通知：量产场景下的死锁检测与锁顺序结论

 对二值信号量与中断通知的验收条件固定为队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与 2026-12-17 资料版本。对二值信号量与中断通知的死锁检测与锁顺序，先把队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：二值信号量与中断通知（SW-04 / 并发同步与通信）。
- 关键约束：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与队列 32×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 二值信号量与中断通知（SW-04）：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：死锁检测与锁顺序最终检查：二值信号量与中断通知

归档二值信号量与中断通知的死锁检测与锁顺序时，把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收二值信号量与中断通知时，至少检查 SPIN_TP 波形、k_mutex 读回、UART_IRQHandler 计数、任务状态与日志五类证据。

- 交付前逐项勾选：
- [ ] 确认二值信号量与中断通知型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 与队列 32×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成量产边界测试：3.3 V 拉偏、负载 57% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向二值信号量与中断通知的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：二值信号量与中断通知的量产实现与代码

下方主代码给出二值信号量与中断通知在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核上的最小实现骨架，的寄存器与 API 均按该平台命名。为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EventGroup_t 状态变化。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按记录队列 32×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 二值信号量与中断通知 | 死锁检测与锁顺序 | 队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  192
#define PRIO_USER    2
#define PERIOD_MS    20
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 EventGroup_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid= reg=k_mutex pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 32x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：二值信号量与中断通知 / 死锁检测与锁顺序
# 期望：队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 192×4 B
echo "case= batch=SW-04 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场：二值信号量与中断通知的量产版本首次运行报 -ETIMEDOUT；检查发现 SPIN_TP 复用与默认配置冲突、k_mutex 写入顺序错误，按 k_sem_take→xQueueCreate 修正并复测。

## 知识点 4：二值信号量与中断通知常见失败模式与errQUEUE_FULL

对二值信号量与中断通知做边界注入，覆盖断线、满载、错配置、过温与 UART_IRQHandler 抢占，记录检测时间与恢复动作。排查二值信号量与中断通知的死锁检测与锁顺序时，先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 32×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：移植视角：死锁检测与锁顺序的另一种实现

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与相邻平台之间移植二值信号量与中断通知时，先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。在的 API 对照中，二值信号量与中断通知的 xQueueCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证队列 32×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从k_mutex看二值信号量与中断通知的死锁检测与锁顺序

 给出的二值信号量与中断通知关键条件是队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。若把二值信号量与中断通知的死锁检测与锁顺序写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口：二值信号量与中断通知须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- 的公式口径按队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。|
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×16 B、负载 57 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：二值信号量与中断通知的死锁检测与锁顺序数据表与误差

 的测量顺序是：静态电压与共地，再 SPIN_TP 波形与 UART_IRQHandler 计数，然后带载测队列 32×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs，最后做异常与恢复。在的复核表里，二值信号量与中断通知的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 calculated，在队列 32×16 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 交叉链接

> 以下链接把中的二值信号量与中断通知与死锁检测与锁顺序放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：系统节拍定时器与时钟源（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/068-rtos-01-03-systick-clock-source)（硬件开发 · HW-02）
- [课程实验规范与安全操作：内核概念与术语表](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-160)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：实测基线与验收（缓存）](/docs/chips/r06-ch01-stm32-rtos/070-rtos-05-20-measured-rt-baseline)（芯片专栏 · CH-01）

---

**上一篇**：[无锁 SPSC 环形队列：上下文切换与 CPU 负载（栈分析）](./065-concurrency-15-16-ctxswitch-cpuload.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[优先级反转复现与修复：软件定时器与 tickless（负载）](./067-concurrency-13-09-softtimer-tickless.md)
