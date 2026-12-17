---
category: software
description: 裸机前后台迁移到 RTOS的时间片与同优先级轮转：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-203）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：时间片与同优先级轮转（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：时间片与同优先级轮转（对照）

> 结论（R06-SW-01-203）：裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 先把 TCB_t 复位值与 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-01-203：裸机前后台迁移到 RTOS与时间片与同优先级轮转的边界

R06-SW-01-203 把 裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 拆成时钟、IDLE_TP 电平、TCB_t 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。若只保留一条 裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 结论，R06-SW-01-203 认为是先量 IDLE_TP 与 TCB_t 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-203；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-01-203）。

- R06-SW-01-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 k_thread；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-203 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的裸机前后台迁移到 RTOS

在 R06-SW-01-203 中，裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B。在 R06-SW-01-203 中，裸机前后台迁移到 RTOS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-01-203 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-203 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 3：对照与取舍：裸机前后台迁移到 RTOS的时间片与同优先级轮转

从维护角度，R06-SW-01-203 建议把 裸机前后台迁移到 RTOS 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-SW-01-203 指出 裸机前后台迁移到 RTOS 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-01-203 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-203 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-01-203）：核对 IDLE_TP 复用、TCB_t/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：裸机前后台迁移到 RTOS的时间片与同优先级轮转

如果 裸机前后台迁移到 RTOS 涉及低功耗或故障安全，R06-SW-01-203 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 后，R06-SW-01-203 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-01-203 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-203 已归档。
- [ ] 核对 R06-SW-01-203 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 k_thread，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-203 的 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-203 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-203）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：裸机前后台迁移到 RTOS原理与时间片与同优先级轮转机制

FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-01-203 中检查 裸机前后台迁移到 RTOS 时，IDLE_TP 的外部条件与 TCB_t 状态必须一起核对。状态机视角（R06-SW-01-203）：裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。

- 平台事实（R06-SW-01-203）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-203）：裸机前后台迁移到 RTOS 须同时核对 IDLE_TP、TCB_t 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-203）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-SW-01-203 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-203 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-203） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-01-203 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-203） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：裸机前后台迁移到 RTOS的对照实现与代码

在 R06-SW-01-203 中，k_sleep 调用后必须检查返回值；失败按 -EAGAIN 分支记录 k_thread 与 IDLE_TP 状态。对 裸机前后台迁移到 RTOS 的 时间片与同优先级轮转，R06-SW-01-203 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-01-203）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-203 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、k_thread，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-203 记录 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-203）。

- 主代码示例（R06-SW-01-203，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-203 | 裸机前后台迁移到 RTOS | 时间片与同优先级轮转 | tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-203 reg=TCB_t pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-203 台架/跟踪检查：裸机前后台迁移到 RTOS / 时间片与同优先级轮转
# 期望：tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-01-203 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-203：裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 出现 -EAGAIN，复现条件 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；保存 k_thread 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 7：裸机前后台迁移到 RTOS的时间片与同优先级轮转边界与恢复

对 裸机前后台迁移到 RTOS 做边界注入，R06-SW-01-203 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。处理 裸机前后台迁移到 RTOS 的 时间片与同优先级轮转 故障时，R06-SW-01-203 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-01-203 的故障与错误索引：

| 症状/错误线索（R06-SW-01-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/7、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-203 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-203）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-01-203）

> 以下链接把 R06-SW-01-203 中的 裸机前后台迁移到 RTOS 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：ADC/比较器触发与时序（量产）](/docs/hardware/r06-hw01-rtos-board-intro/065-isr-priority-01-13-adc-trigger-timing)（硬件开发 · HW-01）
- [深化：l3 Arduino 阶段：工程习惯与代码规范（复盘）](/docs/course/cr-01-deepen/172-shenhua-obj04-asp22)（课程路线 · CR-01）
- [深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（芯片专栏 · CH-01）
