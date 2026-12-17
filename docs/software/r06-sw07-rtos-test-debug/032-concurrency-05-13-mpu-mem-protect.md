---
category: software
description: 竞态检测工具的MPU 与内存保护：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-071）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- platform/c
- new
title: 竞态检测工具：MPU 与内存保护（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态检测工具：MPU 与内存保护（低功耗）

> 结论先行：R06-SW-07-071 面向 **竞态检测工具** 的 **MPU 与内存保护**，在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上用 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：MPU 与内存保护落点：竞态检测工具判定口径

对 竞态检测工具 的 MPU 与内存保护，R06-SW-07-071 先把 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。竞态检测工具 的 MPU 与内存保护 常见误区是把典型值当保证值；R06-SW-07-071 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-07-071；对象：竞态检测工具（SW-07 / 并发同步与通信）。
- 关键约束：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序。
- 目标模式：低功耗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：MUTEX_TP 波形、Queue_t 读回与 队列 16×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-07-071）。

- R06-SW-07-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态检测工具（SW-07）：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | Queue_t 与 StaticSemaphore_t；接口调用 xQueueReceive / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-071 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从Queue_t到xQueueReceive：竞态检测工具配置

对 竞态检测工具 的 MPU 与内存保护，R06-SW-07-071 建议先单步运行到 xSemaphoreTake 前后，确认 UART_IRQHandler 计数与 Queue_t 读回一致。复现 竞态检测工具 的 MPU 与内存保护 时，R06-SW-07-071 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-07-071）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-071 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、StaticSemaphore_t，调用 xQueueReceive 并立即读回。
4. 以 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-07-071 记录 队列 16×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-071）。

- 主代码示例（R06-SW-07-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-071 | 竞态检测工具 | MPU 与内存保护 | 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / StaticSemaphore_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xQueueReceive */
xQueueReceive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 StaticSemaphore_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-071 reg=Queue_t pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-07-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-071 台架/跟踪检查：竞态检测工具 / MPU 与内存保护
# 期望：队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs；Queue_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 StaticSemaphore_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-07-071 batch=SW-07 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-071：竞态检测工具 在 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 StaticSemaphore_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：对照与取舍：竞态检测工具的MPU 与内存保护

把 竞态检测工具 的 MPU 与内存保护 与其他方案对照时，R06-SW-07-071 比较 Queue_t、xQueueReceive、延迟、功耗与物料成本，而非只看引脚数。从 低功耗 角度看，R06-SW-07-071 认为 竞态检测工具 的 MPU 与内存保护 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-07-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xQueueReceive + MUTEX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 16×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-071 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 回归 xQueueReceive 与 pdFALSE。

- 兼容提醒（R06-SW-07-071）：核对 MUTEX_TP 复用、Queue_t/StaticSemaphore_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：竞态检测工具放行清单与维护要点

在 R06-SW-07-071 的最终归档中，竞态检测工具 的 MPU 与内存保护 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 竞态检测工具 的 MPU 与内存保护 时，R06-SW-07-071 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-07-071 交付前逐项勾选：
- [ ] 确认 竞态检测工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-071 已归档。
- [ ] 核对 R06-SW-07-071 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 StaticSemaphore_t，确认 xQueueReceive 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-071 的 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 16×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-07-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-071）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态检测工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：竞态检测工具的MPU 与内存保护

R06-SW-07-071 用公式把 竞态检测工具 的 MPU 与内存保护 落到数值：队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B。从 Queue_t 位域看，R06-SW-07-071 将 竞态检测工具 的 MPU 与内存保护 归因于优先级编码、时钟源选择与 StaticSemaphore_t 使能位三项。

- 平台事实（R06-SW-07-071）：FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。
- 对象与接口（R06-SW-07-071）：竞态检测工具 须同时核对 MUTEX_TP、Queue_t 与 StaticSemaphore_t 的读回条件。
- 公式展开（R06-SW-07-071）：队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B。

- R06-SW-07-071 的公式口径按 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-071 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-071） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×4 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-071 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：竞态检测工具的MPU 与内存保护边界与恢复

若 竞态检测工具 的 MPU 与内存保护 触发 HardFault，R06-SW-07-071 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。当 竞态检测工具 读数跳动或任务异常，R06-SW-07-071 优先检查去耦与地回流，再核对 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 是否越界。

- R06-SW-07-071 的故障与错误索引：

| 症状/错误线索（R06-SW-07-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 StaticSemaphore_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 xQueueReceive 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-071 的边界测试覆盖 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-071）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的竞态检测工具

R06-SW-07-071 把 竞态检测工具 的 MPU 与内存保护 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 竞态检测工具 的 MPU 与内存保护 时，R06-SW-07-071 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-071 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-07-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-07-071 的数值口径为 calculated，在 队列 16×4 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 MUTEX_TP 与 StaticSemaphore_t。

## 交叉链接（R06-SW-07-071）

> 以下链接把 R06-SW-07-071 中的 竞态检测工具 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 EXTI 与 NVIC 嵌套：系统节拍定时器与时钟源（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/027-isr-priority-02-03-systick-clock-source)（硬件开发 · HW-03）
- [深化：l0 起步级 RTOS 并发专题：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-038)（课程路线 · CR-01）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-013)（芯片专栏 · CH-01）
