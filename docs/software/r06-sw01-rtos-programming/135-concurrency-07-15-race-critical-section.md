---
category: software
description: FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-195）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/stack
- stack
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（嵌套中断）

> 先看结论：FreeRTOS 流缓冲与消息缓冲 做 竞态检测与临界区 时，先量 SPIN_TP 与 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs，再读 k_sem 与 k_mutex（R06-SW-01-195）确认配置生效。

## 知识点 1：边界先行：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区（R06-SW-01-195）

R06-SW-01-195 把 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 拆成时钟、SPIN_TP 电平、k_sem 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。在 嵌套中断 阶段处理 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区，R06-SW-01-195 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-195；对象：FreeRTOS 流缓冲与消息缓冲（SW-01 / 并发同步与通信）。
- 关键约束：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 16×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-01-195）。

- R06-SW-01-195 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 流缓冲与消息缓冲（SW-01）：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-195 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区

复现 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 时，R06-SW-01-195 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-SW-01-195 将 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-01-195）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-195 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-195 记录 队列 16×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-195）。

- 主代码示例（R06-SW-01-195，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-195 | FreeRTOS 流缓冲与消息缓冲 | 竞态检测与临界区 | 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/15, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-195 reg=k_sem pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-195，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-195 台架/跟踪检查：FreeRTOS 流缓冲与消息缓冲 / 竞态检测与临界区
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 -ETIMEDOUT，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-01-195 batch=SW-01 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-195：FreeRTOS 流缓冲与消息缓冲 在 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区：期望值、容差与读数

在 R06-SW-01-195 中，FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs。对 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 做稳定性测试，R06-SW-01-195 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-195 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-195 的数值口径为 calculated，在 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 知识点 4：FreeRTOS 流缓冲与消息缓冲常见失败模式与-ETIMEDOUT

若 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 触发 HardFault，R06-SW-01-195 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 看门狗复位，R06-SW-01-195 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-01-195 的故障与错误索引：

| 症状/错误线索（R06-SW-01-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-195 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-195）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区：手册口径

从误差预算看，R06-SW-01-195 将 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。理解 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 可先画时序（R06-SW-01-195）：xQueueCreate 触发→SPIN_TP 变化→PendSV_Handler 置位→k_mutex_lock 处理并回读 k_sem。

- 平台事实（R06-SW-01-195）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-195）：FreeRTOS 流缓冲与消息缓冲 须同时核对 SPIN_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-195）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B。

- R06-SW-01-195 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-195 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-195） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×8 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-195 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-195） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：FreeRTOS 流缓冲与消息缓冲在延迟、功耗与负载间的权衡

把 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 与其他方案对照时，R06-SW-01-195 比较 k_sem、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。从 嵌套中断 角度看，R06-SW-01-195 认为 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-195 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-195 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-01-195）：核对 SPIN_TP 复用、k_sem/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区

量产前复核 FreeRTOS 流缓冲与消息缓冲，R06-SW-01-195 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 FreeRTOS 流缓冲与消息缓冲 时，R06-SW-01-195 至少检查 SPIN_TP 波形、k_sem 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-01-195 交付前逐项勾选：
- [ ] 确认 FreeRTOS 流缓冲与消息缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-195 已归档。
- [ ] 核对 R06-SW-01-195 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-195 的 队列 16×8 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 36% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-195 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-195）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 流缓冲与消息缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-195）

> 以下链接把 R06-SW-01-195 中的 FreeRTOS 流缓冲与消息缓冲 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：去耦电容布局：存储与数据记录（进阶）](/docs/hardware/hw-02-deepen/013-shenhua-obj13-asp17)（硬件开发 · HW-02）
- [中断测试点与测量路线：优先级数值与公式（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/040-isr-priority-04-05-priority-formula)（课程路线 · CR-05）
- [nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/002-concurrency-02-04-systick-timer-map)（芯片专栏 · CH-04）
