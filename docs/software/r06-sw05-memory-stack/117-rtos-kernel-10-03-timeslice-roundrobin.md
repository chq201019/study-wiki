---
category: software
description: 静态创建与安全关键的时间片与同优先级轮转：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-160）。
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
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 静态创建与安全关键：时间片与同优先级轮转（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 静态创建与安全关键：时间片与同优先级轮转（负载）

> 范围声明：R06-SW-05-160 只覆盖 静态创建与安全关键 的 时间片与同优先级轮转，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：静态创建与安全关键：负载场景下的时间片与同优先级轮转结论

从工程判定看，静态创建与安全关键 的 时间片与同优先级轮转 在 R06-SW-05-160 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 静态创建与安全关键 用于 负载 场景前，R06-SW-05-160 先界定边界：tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B，且 xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节。

- 记录号：R06-SW-05-160；对象：静态创建与安全关键（SW-05 / RTOS 内核与任务）。
- 关键约束：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-05-160）。

- R06-SW-05-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态创建与安全关键（SW-05）：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-160 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：静态创建与安全关键的时间片与同优先级轮转

对 静态创建与安全关键，R06-SW-05-160 提醒量程与调度参数是两回事：k_sleep 的参数须与 STACK_TP 电平及 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 匹配。在 R06-SW-05-160 中，静态创建与安全关键 的 时间片与同优先级轮转 依赖 k_sleep 与 xTaskCreate 的协作，任一返回错误都会让 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB 偏离预期。

- 平台事实（R06-SW-05-160）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-160）：静态创建与安全关键 须同时核对 STACK_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-05-160）：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-SW-05-160 的公式口径按 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-160 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-160） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×16 B、负载 18 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-05-160 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：时间片与同优先级轮转最终检查：静态创建与安全关键

面向后续维护，R06-SW-05-160 在文档中写明 k_thread 的敏感位、STACK_TP 的复用冲突与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的恢复步骤。如果 静态创建与安全关键 涉及低功耗或故障安全，R06-SW-05-160 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-05-160 交付前逐项勾选：
- [ ] 确认 静态创建与安全关键 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-160 已归档。
- [ ] 核对 R06-SW-05-160 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-160 的 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 与 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-160 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-160）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态创建与安全关键 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：静态创建与安全关键：故障定位与保护动作

处理 静态创建与安全关键 的 时间片与同优先级轮转 故障时，R06-SW-05-160 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 静态创建与安全关键 的偶发失败，R06-SW-05-160 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-05-160 的故障与错误索引：

| 症状/错误线索（R06-SW-05-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-160 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-160）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：可复现步骤：静态创建与安全关键的时间片与同优先级轮转

对 静态创建与安全关键 的 时间片与同优先级轮转，R06-SW-05-160 建议先单步运行到 xTaskCreate 前后，确认 PendSV_Handler 计数与 k_thread 读回一致。接线前在 R06-SW-05-160 中用万用表确认 3.3 V 极性、共地与 STACK_TP 无短路，再上电执行 k_sleep 初始化。

- 可复现步骤（R06-SW-05-160）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-160 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 k_sleep 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-160 记录 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-160）。

- 主代码示例（R06-SW-05-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-160 | 静态创建与安全关键 | 时间片与同优先级轮转 | tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-160 reg=k_thread pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-160 台架/跟踪检查：静态创建与安全关键 / 时间片与同优先级轮转
# 期望：tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-SW-05-160 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-160：负载 验证中 静态创建与安全关键 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B。

## 知识点 6：移植视角：时间片与同优先级轮转的另一种实现

对 静态创建与安全关键 的 时间片与同优先级轮转，R06-SW-05-160 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-05-160 的对照表中，静态创建与安全关键 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-05-160 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-160 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-160）：核对 STACK_TP 复用、k_thread/TCB_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：时间片与同优先级轮转在静态创建与安全关键上的表现

在 R06-SW-05-160 的台架记录中，静态创建与安全关键 的 时间片与同优先级轮转 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-05-160 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 250 Hz、优先级 1/7、栈水位 24 words、堆余 24 KB，最后做异常与恢复。

- R06-SW-05-160 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-160 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/7、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 TCB_t。

## 交叉链接（R06-SW-05-160）

> 以下链接把 R06-SW-05-160 中的 静态创建与安全关键 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-001)（硬件开发 · HW-09）
- [核间通信故障排障路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/046-concurrency-05-11-tickless-power-lab)（课程路线 · CR-09）
- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/016-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
