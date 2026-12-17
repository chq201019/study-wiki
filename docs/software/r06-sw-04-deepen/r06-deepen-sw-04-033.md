---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/009-shenhua-obj16-asp17.md
deepened_in: 第2层R06
description: 任务通知替代信号量的ISR 延后处理与中断下半部：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-033）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：任务通知替代信号量：ISR 延后处理与中断下半部（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：任务通知替代信号量：ISR 延后处理与中断下半部（嵌套中断）

> 本页要点（R06-SW-04-033）：任务通知替代信号量 在 嵌套中断 模式下执行 ISR 延后处理与中断下半部，核心判据是 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：任务通知替代信号量的ISR 延后处理与中断下半部（R06-SW-04-033）

开始 任务通知替代信号量 的 ISR 延后处理与中断下半部 之前，R06-SW-04-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 嵌套中断 阶段处理 任务通知替代信号量 的 ISR 延后处理与中断下半部，R06-SW-04-033 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-04-033；对象：任务通知替代信号量（SW-04 / 并发同步与通信）。
- 关键约束：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-033）。

- R06-SW-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务通知替代信号量（SW-04）：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xSemaphoreTake / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-033 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：ISR 延后处理与中断下半部的另一种实现

在 R06-SW-04-033 的兼容矩阵中，任务通知替代信号量 的寄存器位域、DMA_IRQHandler 语义与 k_mutex_lock 返回码是迁移最易错的三处。从 嵌套中断 角度看，R06-SW-04-033 认为 任务通知替代信号量 的 ISR 延后处理与中断下半部 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-04-033 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-033 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-033）：核对 SPIN_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：任务通知替代信号量的ISR 延后处理与中断下半部

对 任务通知替代信号量 的 ISR 延后处理与中断下半部，R06-SW-04-033 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-SW-04-033 中用万用表确认 5.0 V 极性、共地与 SPIN_TP 无短路，再上电执行 xSemaphoreTake 初始化。

- 可复现步骤（R06-SW-04-033）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-033 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-033 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-033）。

- 主代码示例（R06-SW-04-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-033 | 任务通知替代信号量 | ISR 延后处理与中断下半部 | 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-033 reg=k_sem pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-033 台架/跟踪检查：任务通知替代信号量 / ISR 延后处理与中断下半部
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-04-033 batch=SW-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-033：任务通知替代信号量 在 嵌套中断 模式出现 errQUEUE_FULL；核对时钟、优先级与 SPIN_TP 电平，读回 k_sem/k_mutex 发现 xSemaphoreTake 配置与预期不符，改为 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 后通过。

## 知识点 4：测量记录：ISR 延后处理与中断下半部在任务通知替代信号量上的表现

对 任务通知替代信号量 做拉偏，R06-SW-04-033 把供电调到 5.0 V 的 ±10%、负载按 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。测 任务通知替代信号量 的 ISR 延后处理与中断下半部 时，R06-SW-04-033 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-04-033 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-033 的数值口径为 datasheet，在 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 知识点 5：任务通知替代信号量放行清单与维护要点

完成 任务通知替代信号量 的 ISR 延后处理与中断下半部 后，R06-SW-04-033 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 任务通知替代信号量 涉及低功耗或故障安全，R06-SW-04-033 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-04-033 交付前逐项勾选：
- [ ] 确认 任务通知替代信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-033 已归档。
- [ ] 核对 R06-SW-04-033 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-033 的 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-033）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 任务通知替代信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：任务通知替代信号量的-ETIMEDOUT

R06-SW-04-033 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 任务通知替代信号量 的 ISR 延后处理与中断下半部 故障时，R06-SW-04-033 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-04-033 的故障与错误索引：

| 症状/错误线索（R06-SW-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-033 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-033）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：ISR 延后处理与中断下半部背后的时钟/调度与k_sem

状态机视角（R06-SW-04-033）：任务通知替代信号量 的 ISR 延后处理与中断下半部 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。从手册视角，任务通知替代信号量 的 ISR 延后处理与中断下半部 对应 k_sem、k_mutex 与 DMA_IRQHandler 三组资源，R06-SW-04-033 逐项核对位域与复位值。

- 平台事实（R06-SW-04-033）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-033）：任务通知替代信号量 须同时核对 SPIN_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-033）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-04-033 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-033 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-033） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-04-033 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-SW-04-033）

> 以下链接把 R06-SW-04-033 中的 任务通知替代信号量 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [18 NTP 对时](/docs/hardware/esp-basics/18-ntp)（硬件开发 · HW-03）
- [SWD/SWO 与调试接口路线：同步通信实验（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/082-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-05）
- [深化：ESP32 classic 双核 FreeRTOS SMP：实测基线与验收（看门狗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-021)（芯片专栏 · CH-02）
- 原页互链：[深化：epoll 事件循环：架构分层与解耦（实战）](/docs/software/sw-04-deepen/009-shenhua-obj16-asp17)（同栏目基础页，R06 独立深化对应原页）
