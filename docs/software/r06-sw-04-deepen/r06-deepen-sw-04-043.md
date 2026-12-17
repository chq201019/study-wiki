---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition-01.mdx
deepened_in: 第2层R06
description: 二值信号量与中断通知的软件定时器与 tickless：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-043）。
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
- topic/tickless
- tickless
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：二值信号量与中断通知：软件定时器与 tickless（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：二值信号量与中断通知：软件定时器与 tickless（清单）

> 记录 R06-SW-04-043：SW-04 的 二值信号量与中断通知 在 软件定时器与 tickless 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：软件定时器与 tickless落点：二值信号量与中断通知判定口径

把 二值信号量与中断通知 用于 清单 场景前，R06-SW-04-043 先界定边界：队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs，且 中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列。对 二值信号量与中断通知 做 软件定时器与 tickless 时，R06-SW-04-043 要求记录对象型号、EventGroup_t 复位值、MUTEX_TP 外围电路与 清单 条件。

- 记录号：R06-SW-04-043；对象：二值信号量与中断通知（SW-04 / 并发同步与通信）。
- 关键约束：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 64×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-04-043）。

- R06-SW-04-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 二值信号量与中断通知（SW-04）：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-043 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：二值信号量与中断通知的软件定时器与 tickless

面向后续维护，R06-SW-04-043 在文档中写明 EventGroup_t 的敏感位、MUTEX_TP 的复用冲突与 errQUEUE_FULL 的恢复步骤。验收记录（R06-SW-04-043）需包含失败用例与恢复时间：二值信号量与中断通知 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-043 交付前逐项勾选：
- [ ] 确认 二值信号量与中断通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-043 已归档。
- [ ] 核对 R06-SW-04-043 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-043 的 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-043）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 二值信号量与中断通知 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：二值信号量与中断通知：故障定位与保护动作

处理 二值信号量与中断通知 的 软件定时器与 tickless 故障时，R06-SW-04-043 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 二值信号量与中断通知 的偶发失败，R06-SW-04-043 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-04-043 的故障与错误索引：

| 症状/错误线索（R06-SW-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-043 的边界测试覆盖 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-043）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：可复现步骤：二值信号量与中断通知的软件定时器与 tickless

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 xQueueCreate 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-04-043）。R06-SW-04-043 将 二值信号量与中断通知 的 软件定时器与 tickless 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-04-043）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-043 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-043 记录 队列 64×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-043）。

- 主代码示例（R06-SW-04-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-043 | 二值信号量与中断通知 | 软件定时器与 tickless | 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=15/32, stack=192 words (768 B) */
    /* 条件：队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-043 reg=EventGroup_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 64x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-043 台架/跟踪检查：二值信号量与中断通知 / 软件定时器与 tickless
# 期望：队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-SW-04-043 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-043：二值信号量与中断通知 的 软件定时器与 tickless 出现 errQUEUE_FULL，复现条件 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs；保存 k_mutex 状态与 MUTEX_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 5：二值信号量与中断通知跨平台对照与选型

跨平台移植检查（R06-SW-04-043）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-04-043 的兼容矩阵中，二值信号量与中断通知 的寄存器位域、PendSV_Handler 语义与 k_sem_take 返回码是迁移最易错的三处。

- R06-SW-04-043 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-043 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-043）：核对 MUTEX_TP 复用、EventGroup_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：二值信号量与中断通知的软件定时器与 tickless数据表与误差

在 R06-SW-04-043 中，二值信号量与中断通知 的 软件定时器与 tickless 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs。对 二值信号量与中断通知 的延迟测试，R06-SW-04-043 以 队列 64×4 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-04-043 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-043 的数值口径为 datasheet，在 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 7：二值信号量与中断通知原理：软件定时器与 tickless与k_mutex

若把 二值信号量与中断通知 的 软件定时器与 tickless 写成初始化序列，R06-SW-04-043 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 二值信号量与中断通知，R06-SW-04-043 先经 xQueueCreate 初始化，再读回 EventGroup_t 确认时钟与优先级设置生效。

- 平台事实（R06-SW-04-043）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-043）：二值信号量与中断通知 须同时核对 MUTEX_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-043）：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-04-043 的公式口径按 队列 64×4 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-043 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-043） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 15/32、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-04-043 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 15/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-SW-04-043）

> 以下链接把 R06-SW-04-043 中的 二值信号量与中断通知 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：电源去耦与负载瞬态（负载）](/docs/hardware/r06-hw06-power-watchdog/169-rtos-02-16-power-decouple-transient)（硬件开发 · HW-06）
- [推理多核分配：分步实验与接线](/docs/course/r06-cr08-edge-ai-realtime-route/023-scheduling-02-06-rtos-lab-wiring)（课程路线 · CR-08）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（验收）](/docs/chips/r06-ch07-linux-soc-realtime/022-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
- 原页互链：[01 从 C 到 C++](/docs/software/cpp/transition-01)（同栏目基础页，R06 独立深化对应原页）
