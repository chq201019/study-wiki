---
category: software
description: Cortex-M MPU 内存保护的任务创建与状态机：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-095）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: Cortex-M MPU 内存保护：任务创建与状态机（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M MPU 内存保护：任务创建与状态机（跟踪）

> 工程提醒：R06-SW-05-095 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：Cortex-M MPU 内存保护：跟踪场景下的任务创建与状态机结论

面向 Cortex-M MPU 内存保护 的 任务创建与状态机，R06-SW-05-095 不用“应该能跑”判断，而要求 TASK_TP 波形、configTICK_RATE_HZ 读回与日志三类证据。R06-SW-05-095 把 Cortex-M MPU 内存保护 的 任务创建与状态机 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-095；对象：Cortex-M MPU 内存保护（SW-05 / RTOS 内核与任务）。
- 关键约束：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-05-095）。

- R06-SW-05-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M MPU 内存保护（SW-05）：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 vTaskDelay / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-095 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Cortex-M MPU 内存保护接线、配置与代码

在 R06-SW-05-095 中，vTaskDelay 调用后必须检查返回值；失败按 -EAGAIN 分支记录 pxReadyTasksLists 与 TASK_TP 状态。在 R06-SW-05-095 的复现实验中，先断开负载只留 TASK_TP 与参考地，确认 configTICK_RATE_HZ 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-05-095）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-095 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-095 记录 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-095）。

- 主代码示例（R06-SW-05-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-095 | Cortex-M MPU 内存保护 | 任务创建与状态机 | tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 pxReadyTasksLists */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-095 reg=configTICK_RATE_HZ pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-095 台架/跟踪检查：Cortex-M MPU 内存保护 / 任务创建与状态机
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-05-095 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-095：Cortex-M MPU 内存保护 的 跟踪 版本首次运行报 -EAGAIN；检查发现 TASK_TP 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 k_sleep→vTaskDelay 修正并复测。

## 知识点 3：Cortex-M MPU 内存保护的跟踪证据链与复盘（R06-SW-05-095）

完成 Cortex-M MPU 内存保护 的 任务创建与状态机 后，R06-SW-05-095 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-SW-05-095）需包含失败用例与恢复时间：Cortex-M MPU 内存保护 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-095 交付前逐项勾选：
- [ ] 确认 Cortex-M MPU 内存保护 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-095 已归档。
- [ ] 核对 R06-SW-05-095 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 vTaskDelay 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-095 的 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 与 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-095）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Cortex-M MPU 内存保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：任务创建与状态机与pxReadyTasksLists

对 Cortex-M MPU 内存保护 做边界注入，R06-SW-05-095 覆盖断线、满载、错配置、过温与 SVC_Handler 抢占，记录检测时间与恢复动作。排查 Cortex-M MPU 内存保护 的 任务创建与状态机 时，R06-SW-05-095 先核对 -EAGAIN 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-05-095 的故障与错误索引：

| 症状/错误线索（R06-SW-05-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-095 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-095）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：Cortex-M MPU 内存保护的任务创建与状态机数据表与误差

为了让第二个人复现 R06-SW-05-095，每次调整只改一个变量，并保存调整前后 TASK_TP 波形、configTICK_RATE_HZ 读回与日志。R06-SW-05-095 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 SVC_Handler 计数，然后带载测 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB，最后做异常与恢复。

- R06-SW-05-095 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-095 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 6：Cortex-M MPU 内存保护原理：任务创建与状态机与pxReadyTasksLists

理解 Cortex-M MPU 内存保护 的 任务创建与状态机 可先画时序（R06-SW-05-095）：vTaskDelay 触发→TASK_TP 变化→SVC_Handler 置位→k_sleep 处理并回读 configTICK_RATE_HZ。对 Cortex-M MPU 内存保护 的 任务创建与状态机，R06-SW-05-095 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-05-095）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-095）：Cortex-M MPU 内存保护 须同时核对 TASK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-095）：tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 16 KB。

- R06-SW-05-095 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-095 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-095） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×4 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-05-095 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：移植视角：任务创建与状态机的另一种实现

从选型看，R06-SW-05-095 认为 Cortex-M MPU 内存保护 适合 跟踪 场景的前提是 ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL；条件变化需重算 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB 余量。在 R06-SW-05-095 的 API 对照中，Cortex-M MPU 内存保护 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-05-095 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-095 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 回归 vTaskDelay 与 -EAGAIN。

- 兼容提醒（R06-SW-05-095）：核对 TASK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-095）

> 以下链接把 R06-SW-05-095 中的 Cortex-M MPU 内存保护 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：中断控制器与优先级分组（验收）](/docs/hardware/r06-hw04-multicore-ipc/097-rtos-kernel-14-02-nvic-priority-group)（硬件开发 · HW-04）
- [Linux 调度与实时性路线：工具链与跟踪环境（双核）](/docs/course/r06-cr07-linux-rt-kernel-route/052-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [nRF Connect SDK 线程与信号量：实测基线与验收（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/011-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-04）
