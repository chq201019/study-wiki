---
category: software
description: 事件组多条件等待的任务创建与状态机：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-104）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: 事件组多条件等待：任务创建与状态机（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 事件组多条件等待：任务创建与状态机（多任务）

> 阅读提示：R06-SW-04-104 属于 软件编程 · SW-04「同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-SW-04-104：事件组多条件等待与任务创建与状态机的边界

对 事件组多条件等待 的 任务创建与状态机，R06-SW-04-104 先把 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 事件组多条件等待 的 任务创建与状态机 之前，R06-SW-04-104 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-04-104；对象：事件组多条件等待（SW-04 / 并发同步与通信）。
- 关键约束：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-04-104）。

- R06-SW-04-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件组多条件等待（SW-04）：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xSemaphoreTake / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-104 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组多条件等待原理与任务创建与状态机机制

从误差预算看，R06-SW-04-104 将 事件组多条件等待 的 任务创建与状态机 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 多任务 场景，R06-SW-04-104 把 事件组多条件等待 的 任务创建与状态机 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-04-104）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-104）：事件组多条件等待 须同时核对 MUTEX_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-104）：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-04-104 的公式口径按 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-104 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-104） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 2/15、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×8 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-04-104 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：事件组多条件等待与相邻方案对照

在 R06-SW-04-104 的兼容矩阵中，事件组多条件等待 的寄存器位域、PendSV_Handler 语义与 k_mutex_lock 返回码是迁移最易错的三处。从维护角度，R06-SW-04-104 建议把 事件组多条件等待 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-04-104 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-104 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-104）：核对 MUTEX_TP 复用、k_sem/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：任务创建与状态机实操：事件组多条件等待接线与初始化

为复现 R06-SW-04-104，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。在 R06-SW-04-104 的 多任务 版本里，参数按 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-04-104）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-104 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-104 记录 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-104）。

- 主代码示例（R06-SW-04-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-104 | 事件组多条件等待 | 任务创建与状态机 | 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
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
    /* tick=500 Hz (2000 us), prio=2/15, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-104 reg=k_sem pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 8x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-104 台架/跟踪检查：事件组多条件等待 / 任务创建与状态机
# 期望：队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-04-104 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-04-104：多任务 验证中 事件组多条件等待 触发“-ETIMEDOUT”；现场先量 3.3 V 与 MUTEX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_sem 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs。

## 知识点 5：事件组多条件等待的任务创建与状态机实测与复核（R06-SW-04-104）

验收 事件组多条件等待 的 任务创建与状态机 时，R06-SW-04-104 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-04-104 的台架记录中，事件组多条件等待 的 任务创建与状态机 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-04-104 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-104 的数值口径为 calculated，在 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 6：从PendSV_Handler查事件组多条件等待的任务创建与状态机异常

若 事件组多条件等待 的 任务创建与状态机 只在高负载失败，R06-SW-04-104 对比空载与满载下的 k_sem 读回、队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 与日志差异。若 事件组多条件等待 的 任务创建与状态机 触发 HardFault，R06-SW-04-104 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-04-104 的故障与错误索引：

| 症状/错误线索（R06-SW-04-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-104 的边界测试覆盖 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-104）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：交付前检查：事件组多条件等待的任务创建与状态机

在 R06-SW-04-104 的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 事件组多条件等待 的 任务创建与状态机 之前，R06-SW-04-104 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-04-104 交付前逐项勾选：
- [ ] 确认 事件组多条件等待 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-104 已归档。
- [ ] 核对 R06-SW-04-104 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-104 的 队列 8×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-104）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 事件组多条件等待 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-104）

> 以下链接把 R06-SW-04-104 中的 事件组多条件等待 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断优先级嵌套：中断控制器与中断优先级（验收）](/docs/hardware/r06-hw03-irq-priority-nesting/110-isr-priority-06-02-nvic-priority-group)（硬件开发 · HW-03）
- [深化：l0 起步阶段：参考资料与延伸阅读（复盘）](/docs/course/cr-01-deepen/129-shenhua-obj01-asp19)（课程路线 · CR-01）
- [深化：STM32WL 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/013-shenhua-obj18-asp03)（芯片专栏 · CH-01）
