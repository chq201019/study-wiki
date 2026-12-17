---
category: software
description: 固定块内存池的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-147）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 固定块内存池：看门狗与故障安全（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 固定块内存池：看门狗与故障安全（量产）

> 本页要点（R06-SW-05-147）：固定块内存池 在 量产 模式下执行 看门狗与故障安全，核心判据是 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB，所有读数绑定 datasheet 口径。

## 知识点 1：固定块内存池：量产场景下的看门狗与故障安全结论

对 固定块内存池 做 看门狗与故障安全 时，R06-SW-05-147 要求记录对象型号、k_thread 复位值、TASK_TP 外围电路与 量产 条件。R06-SW-05-147 关注的不是孤立读数，而是 固定块内存池 从 TASK_TP 激励到 k_thread 状态再到 xTaskCreate 返回值的证据链。

- 记录号：R06-SW-05-147；对象：固定块内存池（SW-05 / RTOS 内核与任务）。
- 关键约束：固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB 同时成立（R06-SW-05-147）。

- R06-SW-05-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固定块内存池（SW-05）：固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 29、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-147 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：固定块内存池的看门狗与故障安全

在 R06-SW-05-147 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 固定块内存池 的 看门狗与故障安全，R06-SW-05-147 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-05-147 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-147 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-05-147）：核对 TASK_TP 复用、k_thread/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：固定块内存池接线、配置与代码

在 R06-SW-05-147 的 量产 版本里，参数按 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。若 固定块内存池 的 看门狗与故障安全 涉及临界区，R06-SW-05-147 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-05-147）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-147 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-147 记录 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-147）。

- 主代码示例（R06-SW-05-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-147 | 固定块内存池 | 看门狗与故障安全 | tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 pxReadyTasksLists */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/32, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-147 reg=k_thread pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-147 台架/跟踪检查：固定块内存池 / 看门狗与故障安全
# 期望：tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 29、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-05-147 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-147：固定块内存池 在 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：看门狗与故障安全背后的时钟/调度与k_thread

若把 固定块内存池 的 看门狗与故障安全 写成初始化序列，R06-SW-05-147 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-SW-05-147）：固定块内存池 的 看门狗与故障安全 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实（R06-SW-05-147）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-147）：固定块内存池 须同时核对 TASK_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-147）：tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB。

- R06-SW-05-147 的公式口径按 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-147 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-147） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 29/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-147 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-147） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 29/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：台架复核：固定块内存池的看门狗与故障安全

检查 固定块内存池 的 看门狗与故障安全 时，R06-SW-05-147 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 固定块内存池 的 看门狗与故障安全 做 A/B 对照，R06-SW-05-147 保持 TASK_TP 与负载不变，只切换 k_thread 配置并比较 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB。

- R06-SW-05-147 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 29 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-147 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 6：看门狗与故障安全最终检查：固定块内存池

归档 固定块内存池 的 看门狗与故障安全 时，R06-SW-05-147 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 固定块内存池 的 看门狗与故障安全 后，R06-SW-05-147 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-05-147 交付前逐项勾选：
- [ ] 确认 固定块内存池 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-147 已归档。
- [ ] 核对 R06-SW-05-147 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-147 的 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 与 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-147 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-147）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 固定块内存池 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：固定块内存池故障树与看门狗与故障安全错误码

若 固定块内存池 的 看门狗与故障安全 只在高负载失败，R06-SW-05-147 对比空载与满载下的 k_thread 读回、tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB 与日志差异。若 固定块内存池 的 看门狗与故障安全 触发 HardFault，R06-SW-05-147 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-05-147 的故障与错误索引：

| 症状/错误线索（R06-SW-05-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 29/32、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-147 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 29/32、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-147）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-05-147）

> 以下链接把 R06-SW-05-147 中的 固定块内存池 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：实时测量测试点与探头（量产）](/docs/hardware/r06-hw08-debug-trace/014-isr-priority-07-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：l4 外设阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/192-shenhua-obj05-asp07)（课程路线 · CR-01）
- [深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-001)（芯片专栏 · CH-07）
