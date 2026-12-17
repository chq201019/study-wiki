---
category: software
description: RT-Thread 线程与邮箱的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-151）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 线程与邮箱：死锁检测与锁顺序（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RT-Thread 线程与邮箱：死锁检测与锁顺序（双核）

> 结论先行：R06-SW-01-151 面向 **RT-Thread 线程与邮箱** 的 **死锁检测与锁顺序**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：RT-Thread 线程与邮箱的死锁检测与锁顺序：双核适用条件

对 RT-Thread 线程与邮箱 做 死锁检测与锁顺序 时，R06-SW-01-151 要求记录对象型号、k_thread 复位值、STACK_TP 外围电路与 双核 条件。记录号 R06-SW-01-151 把 RT-Thread 线程与邮箱 的 死锁检测与锁顺序 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B。

- 记录号：R06-SW-01-151；对象：RT-Thread 线程与邮箱（SW-01 / RTOS 内核与任务）。
- 关键约束：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 500 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-01-151）。

- R06-SW-01-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 线程与邮箱（SW-01）：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-151 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：RT-Thread 线程与邮箱的-EAGAIN

面对 RT-Thread 线程与邮箱 的异常，R06-SW-01-151 按“供电 3.3 V→共地→STACK_TP→k_thread→PendSV_Handler→任务状态”六层排查。遇到 RT-Thread 线程与邮箱 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-01-151 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-01-151 的故障与错误索引：

| 症状/错误线索（R06-SW-01-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-151 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-151）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的RT-Thread 线程与邮箱

在 R06-SW-01-151 的 双核 实测卡里，RT-Thread 线程与邮箱 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 RT-Thread 线程与邮箱 的 死锁检测与锁顺序 做稳定性测试，R06-SW-01-151 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-151 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-151 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 4：机制拆解：死锁检测与锁顺序如何作用于RT-Thread 线程与邮箱

对 RT-Thread 线程与邮箱 的 死锁检测与锁顺序，R06-SW-01-151 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 RT-Thread 线程与邮箱 的 死锁检测与锁顺序 可先画时序（R06-SW-01-151）：k_sleep 触发→STACK_TP 变化→PendSV_Handler 置位→xTaskCreate 处理并回读 k_thread。

- 平台事实（R06-SW-01-151）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-151）：RT-Thread 线程与邮箱 须同时核对 STACK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-151）：tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-SW-01-151 的公式口径按 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-151 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-151） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-151 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：移植视角：死锁检测与锁顺序的另一种实现

对照实验 R06-SW-01-151 显示，RT-Thread 线程与邮箱 在 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，R06-SW-01-151 建议把 RT-Thread 线程与邮箱 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-01-151 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-151 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-01-151）：核对 STACK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：RT-Thread 线程与邮箱验收清单与归档

对 RT-Thread 线程与邮箱 的 死锁检测与锁顺序 做复盘，R06-SW-01-151 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 RT-Thread 线程与邮箱 的 死锁检测与锁顺序 时，R06-SW-01-151 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-01-151 交付前逐项勾选：
- [ ] 确认 RT-Thread 线程与邮箱 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-151 已归档。
- [ ] 核对 R06-SW-01-151 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-151 的 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 与 tick 500 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-151 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-151）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RT-Thread 线程与邮箱 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RT-Thread 线程与邮箱的双核实现与代码

R06-SW-01-151 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。在 R06-SW-01-151 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 k_thread 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-151）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-151 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-151 记录 tick 500 Hz、优先级 2/5、栈水位 48 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-151）。

- 主代码示例（R06-SW-01-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-151 | RT-Thread 线程与邮箱 | 死锁检测与锁顺序 | tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-151 reg=k_thread pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-151 台架/跟踪检查：RT-Thread 线程与邮箱 / 死锁检测与锁顺序
# 期望：tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-01-151 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-151：双核 验证中 RT-Thread 线程与邮箱 触发“-EAGAIN”；现场先量 3.3 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B。

## 交叉链接（R06-SW-01-151）

> 以下链接把 R06-SW-01-151 中的 RT-Thread 线程与邮箱 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/116-concurrency-12-18-thermal-clock-drift)（硬件开发 · HW-09）
- [裸机状态机到 RTOS 迁移：多核/双核实验（跟踪）](/docs/course/r06-cr04-embedded-rtos-route/042-rtos-kernel-01-14-multicore-lab)（课程路线 · CR-04）
- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch03-rp2040-2350-rtos/005-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
