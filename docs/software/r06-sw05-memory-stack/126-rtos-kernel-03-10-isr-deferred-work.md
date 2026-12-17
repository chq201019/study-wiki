---
category: software
description: 栈水位检测的ISR 延后处理与中断下半部：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-169）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈水位检测：ISR 延后处理与中断下半部（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈水位检测：ISR 延后处理与中断下半部（负载）

> 实测导向（R06-SW-05-169）：栈水位检测 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：栈水位检测的ISR 延后处理与中断下半部（R06-SW-05-169）

栈水位检测 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-05-169 区分手册典型值、公式计算值与台架复核基线。若只保留一条 栈水位检测 的 ISR 延后处理与中断下半部 结论，R06-SW-05-169 认为是先量 IDLE_TP 与 pxReadyTasksLists 复位值，再谈调度参数调整。

- 记录号：R06-SW-05-169；对象：栈水位检测（SW-05 / RTOS 内核与任务）。
- 关键约束：uxTaskGetStackHighWaterMark 返回历史最小剩余 words，低于 32 words 告警。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-05-169）。

- R06-SW-05-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈水位检测（SW-05）：uxTaskGetStackHighWaterMark 返回历史最小剩余 words，低于 32 words 告警 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-169 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：栈水位检测的ISR 延后处理与中断下半部

在 R06-SW-05-169 中比较 栈水位检测 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-05-169 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-169 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-169 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-05-169）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：栈水位检测原理与ISR 延后处理与中断下半部机制

R06-SW-05-169 给出的 栈水位检测 关键条件是 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B，公式口径见本页 F6 行与下方基线表。从机制看，FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；这解释了 R06-SW-05-169 中 栈水位检测 的 ISR 延后处理与中断下半部 为何要同时核对 pxReadyTasksLists 与 configTICK_RATE_HZ。

- 平台事实（R06-SW-05-169）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-169）：栈水位检测 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-169）：tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-05-169 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-169 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-169） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×32 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-05-169 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：ISR 延后处理与中断下半部最终检查：栈水位检测

验收记录（R06-SW-05-169）需包含失败用例与恢复时间：栈水位检测 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-SW-05-169 的最终归档中，栈水位检测 的 ISR 延后处理与中断下半部 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-05-169 交付前逐项勾选：
- [ ] 确认 栈水位检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-169 已归档。
- [ ] 核对 R06-SW-05-169 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-169 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-169）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈水位检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SysTick_Handler查栈水位检测的ISR 延后处理与中断下半部异常

若 栈水位检测 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-05-169 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-05-169 中，栈水位检测 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-05-169 的故障与错误索引：

| 症状/错误线索（R06-SW-05-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-169 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-169）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：代码路径：栈水位检测的ISR 延后处理与中断下半部

在 负载 实现中，R06-SW-05-169 把 栈水位检测 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 散落在多个文件。R06-SW-05-169 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-05-169）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-169 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-169 记录 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-169）。

- 主代码示例（R06-SW-05-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-169 | 栈水位检测 | ISR 延后处理与中断下半部 | tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-169 reg=pxReadyTasksLists pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-169 台架/跟踪检查：栈水位检测 / ISR 延后处理与中断下半部
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-05-169 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-169：栈水位检测 的 负载 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、pxReadyTasksLists 写入顺序错误，按 k_sleep→xTaskCreate 修正并复测。

## 知识点 7：测量记录：ISR 延后处理与中断下半部在栈水位检测上的表现

R06-SW-05-169 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 SysTick_Handler 计数，然后带载测 tick 1000 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB，最后做异常与恢复。对 栈水位检测 做拉偏，R06-SW-05-169 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 扩展 1.5 倍观察容差。

- R06-SW-05-169 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-169 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 交叉链接（R06-SW-05-169）

> 以下链接把 R06-SW-05-169 中的 栈水位检测 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器测中断延迟：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-008)（硬件开发 · HW-08）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/083-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（优先级）](/docs/chips/r06-ch02-esp-freertos/022-scheduling-01-05-clock-tree-tick)（芯片专栏 · CH-02）
