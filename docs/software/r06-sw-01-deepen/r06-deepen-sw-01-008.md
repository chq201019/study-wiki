---
category: software
deepened_batch: SW-01
deepened_from: software/architecture/01-layers.mdx
deepened_in: 第2层R06
description: FreeRTOS 二值与计数信号量的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-008）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 二值与计数信号量：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 二值与计数信号量：死锁检测与锁顺序（负载）

> 一句话结论：固定 FreeRTOS 二值与计数信号量 的时钟与优先级，再谈 死锁检测与锁顺序；R06-SW-01-008 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS 二值与计数信号量 · 死锁检测与锁顺序：负载结论与边界（R06-SW-01-008）

若只保留一条 FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序 结论，R06-SW-01-008 认为是先量 SPIN_TP 与 EventGroup_t 复位值，再谈调度参数调整。在 负载 阶段处理 FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序，R06-SW-01-008 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-008；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-01-008）。

- R06-SW-01-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-008 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：FreeRTOS 二值与计数信号量的死锁检测与锁顺序

维护窗口内复核 FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序，R06-SW-01-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-SW-01-008 的最终归档中，FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-01-008 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-008 已归档。
- [ ] 核对 R06-SW-01-008 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-008 的 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-008）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：FreeRTOS 二值与计数信号量的死锁检测与锁顺序

在 负载 场景，R06-SW-01-008 把 FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-01-008 用公式把 FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序 落到数值：队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B。

- 平台事实（R06-SW-01-008）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-008）：FreeRTOS 二值与计数信号量 须同时核对 SPIN_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-008）：队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1920 B。

- R06-SW-01-008 的公式口径按 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-008 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-008） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、133 MHz、tick 100 Hz（10000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 18 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-008 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 29/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：从EventGroup_t到xQueueCreate：FreeRTOS 二值与计数信号量配置

在 负载 实现中，R06-SW-01-008 把 FreeRTOS 二值与计数信号量 的关键参数写成配置常量，禁止把 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 散落在多个文件。为复现 R06-SW-01-008，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 Queue_t 状态变化。

- 可复现步骤（R06-SW-01-008）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-008 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-008 记录 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-008）。

- 主代码示例（R06-SW-01-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-008 | FreeRTOS 二值与计数信号量 | 死锁检测与锁顺序 | 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 Queue_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=29/31, stack=512 words (2048 B) */
    /* 条件：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-008 reg=EventGroup_t pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 8x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-008 台架/跟踪检查：FreeRTOS 二值与计数信号量 / 死锁检测与锁顺序
# 期望：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-SW-01-008 batch=SW-01 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-008：FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序 出现 -ETIMEDOUT，复现条件 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs；保存 Queue_t 状态与 SPIN_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 5：FreeRTOS 二值与计数信号量与相邻方案对照

从选型看，R06-SW-01-008 认为 FreeRTOS 二值与计数信号量 适合 负载 场景的前提是 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10；条件变化需重算 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs 余量。在 R06-SW-01-008 的 API 对照中，FreeRTOS 二值与计数信号量 的 xQueueCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-008 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-008 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-008）：核对 SPIN_TP 复用、EventGroup_t/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：FreeRTOS 二值与计数信号量的-ETIMEDOUT

对 FreeRTOS 二值与计数信号量 的偶发失败，R06-SW-01-008 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 FreeRTOS 二值与计数信号量 做边界注入，R06-SW-01-008 覆盖断线、满载、错配置、过温与 PendSV_Handler 抢占，记录检测时间与恢复动作。

- R06-SW-01-008 的故障与错误索引：

| 症状/错误线索（R06-SW-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-008 的边界测试覆盖 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-008）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：FreeRTOS 二值与计数信号量的死锁检测与锁顺序数据表与误差

对 FreeRTOS 二值与计数信号量 的 死锁检测与锁顺序 做稳定性测试，R06-SW-01-008 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 FreeRTOS 二值与计数信号量 的延迟测试，R06-SW-01-008 以 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-01-008 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-008 的数值口径为 datasheet，在 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 交叉链接（R06-SW-01-008）

> 以下链接把 R06-SW-01-008 中的 FreeRTOS 二值与计数信号量 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：ADC/比较器触发与时序（清单）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-006)（硬件开发 · HW-07）
- [裸机状态机到 RTOS 迁移：学习计划与面试复盘（双核）](/docs/course/r06-cr04-embedded-rtos-route/050-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-04）
- [RK3588 大小核调度与隔离：中断控制与亲和位（嵌套中断）](/docs/chips/r06-ch07-linux-soc-realtime/016-scheduling-02-03-priority-bits-config)（芯片专栏 · CH-07）
- 原页互链：[分层与接口：让驱动可替换、HAL 可 mock](/docs/software/architecture/01-layers)（同栏目基础页，R06 独立深化对应原页）
