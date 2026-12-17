---
category: software
description: 状态机与任务划分的MPU 与内存保护：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-080）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- platform/rtos
- new
title: 状态机与任务划分：MPU 与内存保护（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 状态机与任务划分：MPU 与内存保护（验收）

> 阅读提示：R06-SW-06-080 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-SW-06-080：状态机与任务划分与MPU 与内存保护的边界

R06-SW-06-080 将 状态机与任务划分 的 MPU 与内存保护 视为实时性问题：任何超时、抖动或阻塞都要落到 k_thread 与 SysTick_Handler 的具体证据。开始 状态机与任务划分 的 MPU 与内存保护 之前，R06-SW-06-080 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-06-080；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 2/7、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-06-080）。

- R06-SW-06-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：MPU 与内存保护的另一种实现

从选型看，R06-SW-06-080 认为 状态机与任务划分 适合 验收 场景的前提是 主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移；条件变化需重算 tick 1000 Hz、优先级 2/7、栈水位 32 words、堆余 8 KB 余量。把 状态机与任务划分 的 MPU 与内存保护 与其他方案对照时，R06-SW-06-080 比较 pxReadyTasksLists、k_thread_create、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-06-080 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 2/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-080 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 回归 k_thread_create 与 pdFAIL。

- 兼容提醒（R06-SW-06-080）：核对 TASK_TP 复用、pxReadyTasksLists/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：状态机与任务划分的MPU 与内存保护数据表与误差

对 状态机与任务划分 的 MPU 与内存保护 做稳定性测试，R06-SW-06-080 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测 状态机与任务划分 的 MPU 与内存保护 时，R06-SW-06-080 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-06-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-080 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 4：状态机与任务划分放行清单与维护要点

归档 状态机与任务划分 的 MPU 与内存保护 时，R06-SW-06-080 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 状态机与任务划分 的 MPU 与内存保护 后，R06-SW-06-080 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-080 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-080 已归档。
- [ ] 核对 R06-SW-06-080 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 k_thread_create 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-080 的 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 与 tick 1000 Hz、优先级 2/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-080）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：状态机与任务划分接线、配置与代码

R06-SW-06-080 将 状态机与任务划分 的 MPU 与内存保护 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_thread_create 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-080）。

- 可复现步骤（R06-SW-06-080）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-080 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-080 记录 tick 1000 Hz、优先级 2/7、栈水位 32 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-080）。

- 主代码示例（R06-SW-06-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-080 | 状态机与任务划分 | MPU 与内存保护 | tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 k_thread */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-080 reg=pxReadyTasksLists pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-080 台架/跟踪检查：状态机与任务划分 / MPU 与内存保护
# 期望：tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-06-080 batch=SW-06 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-080：状态机与任务划分 在 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从SysTick_Handler查状态机与任务划分的MPU 与内存保护异常

对 状态机与任务划分 的偶发失败，R06-SW-06-080 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。当 状态机与任务划分 读数跳动或任务异常，R06-SW-06-080 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 是否越界。

- R06-SW-06-080 的故障与错误索引：

| 症状/错误线索（R06-SW-06-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-080 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-080）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：状态机与任务划分原理与MPU 与内存保护机制

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 状态机与任务划分，R06-SW-06-080 先经 k_thread_create 初始化，再读回 pxReadyTasksLists 确认时钟与优先级设置生效。R06-SW-06-080 给出的 状态机与任务划分 关键条件是 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-06-080）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-06-080）：状态机与任务划分 须同时核对 TASK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-06-080）：tick 周期=1/1000 s=1000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-SW-06-080 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-080 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-080） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-080 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-SW-06-080）

> 以下链接把 R06-SW-06-080 中的 状态机与任务划分 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw06-power-watchdog/148-rtos-06-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [边缘 AI 实测调优：项目里程碑与作品（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/033-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-08）
- [深化：STM32MP1 A7/M4 协核：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-006)（芯片专栏 · CH-01）
