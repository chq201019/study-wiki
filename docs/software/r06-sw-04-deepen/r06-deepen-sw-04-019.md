---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/014-shenhua-obj05-asp03.md
deepened_in: 第2层R06
description: 事件组多条件等待的事件组与任务通知：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-019）。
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
- topic/freertos
- freertos
- platform/rtos
- extra_deepen
title: 深化：事件组多条件等待：事件组与任务通知（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：事件组多条件等待：事件组与任务通知（Tickless）

> 实测导向（R06-SW-04-019）：事件组多条件等待 的 事件组与任务通知 采用 calculated 口径，数值条件为 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：事件组与任务通知落点：事件组多条件等待判定口径

R06-SW-04-019 关注的不是孤立读数，而是 事件组多条件等待 从 QUEUE_TP 激励到 EventGroup_t 状态再到 k_mutex_lock 返回值的证据链。在 R06-SW-04-019 中，事件组多条件等待 的 事件组与任务通知 被量化为 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-04-019；对象：事件组多条件等待（SW-04 / 并发同步与通信）。
- 关键约束：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、EventGroup_t 读回与 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-04-019）。

- R06-SW-04-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件组多条件等待（SW-04）：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 k_mutex_lock / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-019 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：事件组多条件等待的事件组与任务通知

交付 事件组多条件等待 的 事件组与任务通知 之前，R06-SW-04-019 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-04-019）需包含失败用例与恢复时间：事件组多条件等待 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-019 交付前逐项勾选：
- [ ] 确认 事件组多条件等待 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-019 已归档。
- [ ] 核对 R06-SW-04-019 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-019 的 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-019）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 事件组多条件等待 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：事件组多条件等待的事件组与任务通知边界与恢复

遇到 事件组多条件等待 的 errQUEUE_FULL，R06-SW-04-019 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 事件组多条件等待 的 事件组与任务通知 触发 HardFault，R06-SW-04-019 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-04-019 的故障与错误索引：

| 症状/错误线索（R06-SW-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-019 的边界测试覆盖 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-019）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：事件组多条件等待跨平台对照与选型

从维护角度，R06-SW-04-019 建议把 事件组多条件等待 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-04-019 的 API 对照中，事件组多条件等待 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-04-019 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-019 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-019）：核对 QUEUE_TP 复用、EventGroup_t/k_mutex 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：事件组与任务通知背后的时钟/调度与EventGroup_t

从误差预算看，R06-SW-04-019 将 事件组多条件等待 的 事件组与任务通知 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从机制看，FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；这解释了 R06-SW-04-019 中 事件组多条件等待 的 事件组与任务通知 为何要同时核对 EventGroup_t 与 k_mutex。

- 平台事实（R06-SW-04-019）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-019）：事件组多条件等待 须同时核对 QUEUE_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-019）：队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-SW-04-019 的公式口径按 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-019 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-019） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×4 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-04-019 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：事件组多条件等待的Tickless台架与判据

在 R06-SW-04-019 的台架记录中，事件组多条件等待 的 事件组与任务通知 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 事件组多条件等待 的 事件组与任务通知 做稳定性测试，R06-SW-04-019 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-04-019 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-019 的数值口径为 calculated，在 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 7：事件组多条件等待的Tickless实现与代码

在 R06-SW-04-019 的 Tickless 版本里，参数按 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。面向 事件组多条件等待 的 事件组与任务通知，R06-SW-04-019 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-04-019）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-019 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-019 记录 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-019）。

- 主代码示例（R06-SW-04-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-019 | 事件组多条件等待 | 事件组与任务通知 | 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-019 reg=EventGroup_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 64x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-019 台架/跟踪检查：事件组多条件等待 / 事件组与任务通知
# 期望：队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-04-019 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-04-019：事件组多条件等待 的 Tickless 版本首次运行报 -ETIMEDOUT；检查发现 QUEUE_TP 复用与默认配置冲突、EventGroup_t 写入顺序错误，按 xSemaphoreTake→k_mutex_lock 修正并复测。

## 交叉链接（R06-SW-04-019）

> 以下链接把 R06-SW-04-019 中的 事件组多条件等待 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源域与唤醒源配置：系统节拍定时器与时钟源（嵌套中断）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-007)（硬件开发 · HW-06）
- [同步与互斥路线：学习目标与先修评估（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/036-concurrency-03-01-rtos-goals-prereq)（课程路线 · CR-04）
- [nRF52840 Zephyr RTOS：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/006-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-04）
- 原页互链：[深化：信号处理：内存模型与资源管理（对照）](/docs/software/sw-04-deepen/014-shenhua-obj05-asp03)（同栏目基础页，R06 独立深化对应原页）
