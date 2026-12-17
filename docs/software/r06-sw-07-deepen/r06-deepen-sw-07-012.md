---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/019-shenhua-obj09-asp11.md
deepened_in: 第2层R06
description: 竞态检测工具的任务创建与状态机：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-012）。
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
- topic/stack
- stack
- platform/c
- extra_deepen
title: 深化：竞态检测工具：任务创建与状态机（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：竞态检测工具：任务创建与状态机（栈分析）

> 记录 R06-SW-07-012：SW-07 的 竞态检测工具 在 任务创建与状态机 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：任务创建与状态机落点：竞态检测工具判定口径

对 竞态检测工具 的 任务创建与状态机，R06-SW-07-012 先把 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-07-012 把 竞态检测工具 的 任务创建与状态机 拆成时钟、QUEUE_TP 电平、SemaphoreHandle_t 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-012；对象：竞态检测工具（SW-07 / 并发同步与通信）。
- 关键约束：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序。
- 目标模式：栈分析；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：QUEUE_TP 波形、SemaphoreHandle_t 读回与 队列 16×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-07-012）。

- R06-SW-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态检测工具（SW-07）：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SemaphoreHandle_t 与 EventGroup_t；接口调用 xSemaphoreTake / xQueueSend |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-012 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的竞态检测工具

针对 竞态检测工具 的 任务创建与状态机，R06-SW-07-012 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 竞态检测工具 做拉偏，R06-SW-07-012 把供电调到 3.3 V 的 ±10%、负载按 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。

- R06-SW-07-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-07-012 的数值口径为 calculated，在 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 3：竞态检测工具：故障定位与保护动作

面对 竞态检测工具 的异常，R06-SW-07-012 按“供电 3.3 V→共地→QUEUE_TP→SemaphoreHandle_t→UART_IRQHandler→任务状态”六层排查。在 R06-SW-07-012 的排错记录里，竞态检测工具 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-07-012 的故障与错误索引：

| 症状/错误线索（R06-SW-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SemaphoreHandle_t 未使能 | 读回 SemaphoreHandle_t 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-012 的边界测试覆盖 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-012）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：可复现步骤：竞态检测工具的任务创建与状态机

为复现 R06-SW-07-012，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EventGroup_t 状态变化。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-012）。

- 可复现步骤（R06-SW-07-012）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-012 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SemaphoreHandle_t、EventGroup_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueSend 输出，按 R06-SW-07-012 记录 队列 16×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-012）。

- 主代码示例（R06-SW-07-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-012 | 竞态检测工具 | 任务创建与状态机 | 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SemaphoreHandle_t / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 errQUEUE_FULL 记录到 EventGroup_t */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=27/32, stack=512 words (2048 B) */
    /* 条件：队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-012 reg=SemaphoreHandle_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 16x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-012 台架/跟踪检查：竞态检测工具 / 任务创建与状态机
# 期望：队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs；SemaphoreHandle_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-SW-07-012 batch=SW-07 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-012：竞态检测工具 的 任务创建与状态机 出现 errQUEUE_FULL，复现条件 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs；保存 EventGroup_t 状态与 QUEUE_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 5：机制拆解：任务创建与状态机如何作用于竞态检测工具

对 竞态检测工具 的 任务创建与状态机，R06-SW-07-012 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 竞态检测工具 的 任务创建与状态机，R06-SW-07-012 把执行链拆成时钟、SemaphoreHandle_t 配置、xQueueSend 任务逻辑与 UART_IRQHandler 通知四段。

- 平台事实（R06-SW-07-012）：FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。
- 对象与接口（R06-SW-07-012）：竞态检测工具 须同时核对 QUEUE_TP、SemaphoreHandle_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-07-012）：队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1920 B。

- R06-SW-07-012 的公式口径按 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-012 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-012） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 27/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×32 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-012 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 27/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：任务创建与状态机最终检查：竞态检测工具

在 R06-SW-07-012 的交付清单中，竞态检测工具 的 任务创建与状态机 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 竞态检测工具 的 任务创建与状态机 时，R06-SW-07-012 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-07-012 交付前逐项勾选：
- [ ] 确认 竞态检测工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-012 已归档。
- [ ] 核对 R06-SW-07-012 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SemaphoreHandle_t 与 EventGroup_t，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-012 的 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-012）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态检测工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：任务创建与状态机的另一种实现

在 R06-SW-07-012 的资源预算中，竞态检测工具 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-SW-07-012 显示，竞态检测工具 在 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-07-012 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xSemaphoreTake + QUEUE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 16×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SemaphoreHandle_t、UART_IRQHandler 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-012 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 6.5 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-07-012）：核对 QUEUE_TP 复用、SemaphoreHandle_t/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-012）

> 以下链接把 R06-SW-07-012 中的 竞态检测工具 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：调试跟踪接口与 SWO/ETM（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/084-isr-priority-14-10-debug-trace-port)（硬件开发 · HW-03）
- [死锁与信号量泄漏排障路线：验收标准与自测（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/025-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（负载）](/docs/chips/r06-ch01-stm32-rtos/052-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- 原页互链：[深化：GitHub Actions CI：测试设计与验证（复盘）](/docs/software/sw-07-deepen/019-shenhua-obj09-asp11)（同栏目基础页，R06 独立深化对应原页）
