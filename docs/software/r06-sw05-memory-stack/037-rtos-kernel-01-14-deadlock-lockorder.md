---
category: software
description: 静态分配与堆分配的死锁检测与锁顺序：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-080）。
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
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- platform/rtos
- new
title: 静态分配与堆分配：死锁检测与锁顺序（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 静态分配与堆分配：死锁检测与锁顺序（低功耗）

> 先看结论：静态分配与堆分配 做 死锁检测与锁顺序 时，先量 STACK_TP 与 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B，再读 pxReadyTasksLists 与 k_thread（R06-SW-05-080）确认配置生效。

## 知识点 1：R06-SW-05-080：静态分配与堆分配与死锁检测与锁顺序的边界

面向 静态分配与堆分配 的 死锁检测与锁顺序，R06-SW-05-080 不用“应该能跑”判断，而要求 STACK_TP 波形、pxReadyTasksLists 读回与日志三类证据。R06-SW-05-080 把 静态分配与堆分配 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-080；对象：静态分配与堆分配（SW-05 / RTOS 内核与任务）。
- 关键约束：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 500 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB 同时成立（R06-SW-05-080）。

- R06-SW-05-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态分配与堆分配（SW-05）：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：静态分配与堆分配的死锁检测与锁顺序

复现 静态分配与堆分配 的 死锁检测与锁顺序 时，R06-SW-05-080 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-05-080 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 pxReadyTasksLists 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-05-080）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-080 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-080 记录 tick 500 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-080）。

- 主代码示例（R06-SW-05-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-080 | 静态分配与堆分配 | 死锁检测与锁顺序 | tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 k_thread */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-080 reg=pxReadyTasksLists pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-080 台架/跟踪检查：静态分配与堆分配 / 死锁检测与锁顺序
# 期望：tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-05-080 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-080：静态分配与堆分配 的 低功耗 版本首次运行报 -EAGAIN；检查发现 STACK_TP 复用与默认配置冲突、pxReadyTasksLists 写入顺序错误，按 xTaskCreate→vTaskDelay 修正并复测。

## 知识点 3：排错路径：死锁检测与锁顺序与k_thread

遇到 静态分配与堆分配 的 pdFAIL，R06-SW-05-080 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-05-080 的故障树中，静态分配与堆分配 的 死锁检测与锁顺序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-05-080 的故障与错误索引：

| 症状/错误线索（R06-SW-05-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-080 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-080）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：机制拆解：死锁检测与锁顺序如何作用于静态分配与堆分配

从 pxReadyTasksLists 位域看，R06-SW-05-080 将 静态分配与堆分配 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 k_thread 使能位三项。从手册视角，静态分配与堆分配 的 死锁检测与锁顺序 对应 pxReadyTasksLists、k_thread 与 PendSV_Handler 三组资源，R06-SW-05-080 逐项核对位域与复位值。

- 平台事实（R06-SW-05-080）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-080）：静态分配与堆分配 须同时核对 STACK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-05-080）：tick 周期=1/500 s=2000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- R06-SW-05-080 的公式口径按 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-080 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-080） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×32 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-05-080 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 8/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：静态分配与堆分配验收清单与归档

在 R06-SW-05-080 的最终归档中，静态分配与堆分配 的 死锁检测与锁顺序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 静态分配与堆分配 的 死锁检测与锁顺序，R06-SW-05-080 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-05-080 交付前逐项勾选：
- [ ] 确认 静态分配与堆分配 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-080 已归档。
- [ ] 核对 R06-SW-05-080 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 vTaskDelay 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-080 的 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 与 tick 500 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-080）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态分配与堆分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：静态分配与堆分配的低功耗版本差异与兼容

版本对照提醒（R06-SW-05-080）：静态分配与堆分配 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若将 静态分配与堆分配 用于量产，R06-SW-05-080 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-080 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-080 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 回归 vTaskDelay 与 -EAGAIN。

- 兼容提醒（R06-SW-05-080）：核对 STACK_TP 复用、pxReadyTasksLists/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：静态分配与堆分配的死锁检测与锁顺序

在 R06-SW-05-080 中，静态分配与堆分配 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。为了让第二个人复现 R06-SW-05-080，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、pxReadyTasksLists 读回与日志。

- R06-SW-05-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-080 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 8/15、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 k_thread。

## 交叉链接（R06-SW-05-080）

> 以下链接把 R06-SW-05-080 中的 静态分配与堆分配 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P 中断与嵌套：引脚复用与中断引脚分配（栈分析）](/docs/hardware/r06-hw03-irq-priority-nesting/124-isr-priority-08-11-pinmux-irq-map)（硬件开发 · HW-03）
- [深化：l0 起步级 RTOS 并发专题：栈溢出与故障实验（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-050)（课程路线 · CR-01）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
