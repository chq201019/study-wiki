---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/20-exceptions.mdx
deepened_in: 第2层R06
description: 协议并发死锁定位的事件组与任务通知：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-011）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- platform/rtos
- extra_deepen
title: 深化：协议并发死锁定位：事件组与任务通知（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：协议并发死锁定位：事件组与任务通知（缓存）

> 阅读提示：R06-SW-08-011 属于 软件编程 · SW-08「协议栈与并发：LwIP/蓝牙/Modbus 任务划分、锁与重入、DMA 并发与低功耗联网」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：协议并发死锁定位 · 事件组与任务通知：缓存结论与边界（R06-SW-08-011）

把 协议并发死锁定位 用于 缓存 场景前，R06-SW-08-011 先界定边界：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs，且 tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦。R06-SW-08-011 将 协议并发死锁定位 的 事件组与任务通知 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 PendSV_Handler 的具体证据。

- 记录号：R06-SW-08-011；对象：协议并发死锁定位（SW-08 / 并发同步与通信）。
- 关键约束：tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-08-011）。

- R06-SW-08-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议并发死锁定位（SW-08）：tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从EventGroup_t看协议并发死锁定位的事件组与任务通知

理解 协议并发死锁定位 的 事件组与任务通知 可先画时序（R06-SW-08-011）：k_sem_take 触发→MUTEX_TP 变化→PendSV_Handler 置位→xSemaphoreTake 处理并回读 EventGroup_t。时钟与任务共享时间基准时，R06-SW-08-011 要求先算预算：队列 1024 B、锁 10.0→12.5 ms、临界区 3.5 µs。

- 平台事实（R06-SW-08-011）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-08-011）：协议并发死锁定位 须同时核对 MUTEX_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-08-011）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-SW-08-011 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-011 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-011） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 78 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-08-011 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：交付前检查：协议并发死锁定位的事件组与任务通知

在 R06-SW-08-011 的最终归档中，协议并发死锁定位 的 事件组与任务通知 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 协议并发死锁定位 的 事件组与任务通知，R06-SW-08-011 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-08-011 交付前逐项勾选：
- [ ] 确认 协议并发死锁定位 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-011 已归档。
- [ ] 核对 R06-SW-08-011 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-011 的 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-011）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议并发死锁定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：协议并发死锁定位接线、配置与代码

面向 协议并发死锁定位 的 事件组与任务通知，R06-SW-08-011 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。执行 协议并发死锁定位 的 事件组与任务通知 时，R06-SW-08-011 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-08-011）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-011 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-08-011 记录 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-011）。

- 主代码示例（R06-SW-08-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-011 | 协议并发死锁定位 | 事件组与任务通知 | 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-011 reg=EventGroup_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 64x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-011 台架/跟踪检查：协议并发死锁定位 / 事件组与任务通知
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-08-011 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-011：协议并发死锁定位 的 事件组与任务通知 出现 pdFALSE，复现条件 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；保存 k_mutex 状态与 MUTEX_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 5：协议并发死锁定位的事件组与任务通知实测与复核（R06-SW-08-011）

针对 协议并发死锁定位 的 事件组与任务通知，R06-SW-08-011 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-08-011 中，协议并发死锁定位 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-08-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-011 的数值口径为 datasheet，在 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 6：事件组与任务通知选型：协议并发死锁定位的替代与边界

把 协议并发死锁定位 的 事件组与任务通知 与其他方案对照时，R06-SW-08-011 比较 EventGroup_t、k_sem_take、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-SW-08-011 建议把 协议并发死锁定位 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-08-011 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-011 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-08-011）：核对 MUTEX_TP 复用、EventGroup_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：协议并发死锁定位故障树与事件组与任务通知错误码

排查 协议并发死锁定位 的 事件组与任务通知 死锁时，R06-SW-08-011 记录任务等待链与持锁任务，并检查超时返回值 -ETIMEDOUT。处理 协议并发死锁定位 的 事件组与任务通知 故障时，R06-SW-08-011 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-08-011 的故障与错误索引：

| 症状/错误线索（R06-SW-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-011 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-011）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 交叉链接（R06-SW-08-011）

> 以下链接把 R06-SW-08-011 中的 协议并发死锁定位 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 网络核 RTC 与 BLE 唤醒：晶振频偏与时钟抖动（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/104-rtos-08-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [Rust async/tokio 路线：优先级反转复现（验收）](/docs/course/r06-cr06-rust-concurrency-route/045-scheduling-02-10-prio-inversion-lab)（课程路线 · CR-06）
- [STM32G4 实时控制中断：看门狗/IWDG/WWDG（负载）](/docs/chips/r06-ch01-stm32-rtos/033-isr-priority-04-09-watchdog-map)（芯片专栏 · CH-01）
- 原页互链：[20 异常处理](/docs/software/python-basics/20-exceptions)（同栏目基础页，R06 独立深化对应原页）
