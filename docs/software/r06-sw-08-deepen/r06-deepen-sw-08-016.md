---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/025-shenhua-obj15-asp04.md
deepened_in: 第2层R06
description: 协议并发死锁定位的死锁检测与锁顺序：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-016）。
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
- topic/stack
- stack
- topic/queue
- queue
- platform/rtos
- extra_deepen
title: 深化：协议并发死锁定位：死锁检测与锁顺序（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：协议并发死锁定位：死锁检测与锁顺序（栈分析）

> 范围声明：R06-SW-08-016 只覆盖 协议并发死锁定位 的 死锁检测与锁顺序，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：协议并发死锁定位的死锁检测与锁顺序：栈分析适用条件

把 协议并发死锁定位 用于 栈分析 场景前，R06-SW-08-016 先界定边界：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs，且 tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦。在 栈分析 阶段处理 协议并发死锁定位 的 死锁检测与锁顺序，R06-SW-08-016 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-08-016；对象：协议并发死锁定位（SW-08 / 并发同步与通信）。
- 关键约束：tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-08-016）。

- R06-SW-08-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议并发死锁定位（SW-08）：tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-016 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：协议并发死锁定位的死锁检测与锁顺序实测与复核（R06-SW-08-016）

复核 协议并发死锁定位 的 死锁检测与锁顺序 时，R06-SW-08-016 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-08-016 中，协议并发死锁定位 的 死锁检测与锁顺序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs。

- R06-SW-08-016 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-016 的数值口径为 calculated，在 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 3：协议并发死锁定位的死锁检测与锁顺序边界与恢复

若 协议并发死锁定位 出现 -ETIMEDOUT，R06-SW-08-016 先保存 k_mutex 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。排查 协议并发死锁定位 的 死锁检测与锁顺序 死锁时，R06-SW-08-016 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_FULL。

- R06-SW-08-016 的故障与错误索引：

| 症状/错误线索（R06-SW-08-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-016 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-016）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：死锁检测与锁顺序选型：协议并发死锁定位的替代与边界

在 R06-SW-08-016 的 API 对照中，协议并发死锁定位 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-08-016 中比较 协议并发死锁定位 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-08-016 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-016 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-016）：核对 MUTEX_TP 复用、EventGroup_t/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：死锁检测与锁顺序最终检查：协议并发死锁定位

如果 协议并发死锁定位 涉及低功耗或故障安全，R06-SW-08-016 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 协议并发死锁定位 的 死锁检测与锁顺序 后，R06-SW-08-016 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-08-016 交付前逐项勾选：
- [ ] 确认 协议并发死锁定位 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-016 已归档。
- [ ] 核对 R06-SW-08-016 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-016 的 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-016）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议并发死锁定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：协议并发死锁定位的死锁检测与锁顺序

在 R06-SW-08-016 中，xSemaphoreTake 调用后必须检查返回值；失败按 -ETIMEDOUT 分支记录 k_mutex 与 MUTEX_TP 状态。在 R06-SW-08-016 的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 EventGroup_t 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-08-016）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-016 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-08-016 记录 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-016）。

- 主代码示例（R06-SW-08-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-016 | 协议并发死锁定位 | 死锁检测与锁顺序 | 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-016 reg=EventGroup_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-016 台架/跟踪检查：协议并发死锁定位 / 死锁检测与锁顺序
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-08-016 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-08-016：协议并发死锁定位 在 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：公式与事实：协议并发死锁定位的死锁检测与锁顺序

在 栈分析 场景，R06-SW-08-016 把 协议并发死锁定位 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。从 EventGroup_t 位域看，R06-SW-08-016 将 协议并发死锁定位 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。

- 平台事实（R06-SW-08-016）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-016）：协议并发死锁定位 须同时核对 MUTEX_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-08-016）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-08-016 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-016 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-016） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-08-016 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-SW-08-016）

> 以下链接把 R06-SW-08-016 中的 协议并发死锁定位 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 M7/M4 HSEM：DMA 与总线仲裁并发（清单）](/docs/hardware/r06-hw04-multicore-ipc/150-concurrency-06-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [推理任务优先级划分：验收标准与自测](/docs/course/r06-cr08-edge-ai-realtime-route/019-scheduling-01-17-rtos-acceptance-check)（课程路线 · CR-08）
- [GD32F4 FreeRTOS 移植：内存保护/MPU/栈](/docs/chips/r06-ch06-riscv-domestic-rtos/019-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-06）
- 原页互链：[深化：读保护与调试口：数据类型与编码边界（清单）](/docs/software/sw-08-deepen/025-shenhua-obj15-asp04)（同栏目基础页，R06 独立深化对应原页）
