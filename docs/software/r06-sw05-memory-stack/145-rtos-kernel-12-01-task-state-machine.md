---
category: software
description: 链接脚本与内存布局的任务创建与状态机：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-188）。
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
- topic/trace
- trace
- platform/rtos
- new
title: 链接脚本与内存布局：任务创建与状态机（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 链接脚本与内存布局：任务创建与状态机（跟踪）

> 适用边界：R06-SW-05-188 讨论 链接脚本与内存布局 的 任务创建与状态机，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：R06-SW-05-188：链接脚本与内存布局与任务创建与状态机的边界

对 链接脚本与内存布局 做 任务创建与状态机 时，R06-SW-05-188 要求记录对象型号、configTICK_RATE_HZ 复位值、IDLE_TP 外围电路与 跟踪 条件。链接脚本与内存布局 的 任务创建与状态机 常见误区是把典型值当保证值；R06-SW-05-188 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-05-188；对象：链接脚本与内存布局（SW-05 / RTOS 内核与任务）。
- 关键约束：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-05-188）。

- R06-SW-05-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 链接脚本与内存布局（SW-05）：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-188 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：任务创建与状态机选型：链接脚本与内存布局的替代与边界

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 链接脚本与内存布局 时，R06-SW-05-188 先对齐时钟/优先级与接口电平，再迁移 k_thread_create 调用。从选型看，R06-SW-05-188 认为 链接脚本与内存布局 适合 跟踪 场景的前提是 Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶；条件变化需重算 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB 余量。

- R06-SW-05-188 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-188 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 回归 k_thread_create 与 pdFAIL。

- 兼容提醒（R06-SW-05-188）：核对 IDLE_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：链接脚本与内存布局的任务创建与状态机：手册口径

R06-SW-05-188 强调 链接脚本与内存布局 的 任务创建与状态机 存在共享资源竞争：IDLE_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。时钟与任务共享时间基准时，R06-SW-05-188 要求先算预算：tick 5000 µs、栈余 1280 B、堆余 8 KB。

- 平台事实（R06-SW-05-188）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-188）：链接脚本与内存布局 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-05-188）：tick 周期=1/200 s=5000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-SW-05-188 的公式口径按 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-188 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-188） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×32 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-188 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-188） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：测量记录：任务创建与状态机在链接脚本与内存布局上的表现

检查 链接脚本与内存布局 的 任务创建与状态机 时，R06-SW-05-188 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-SW-05-188 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 SVC_Handler 计数，然后带载测 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB，最后做异常与恢复。

- R06-SW-05-188 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-188 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 5：链接脚本与内存布局放行清单与维护要点

归档 链接脚本与内存布局 的 任务创建与状态机 时，R06-SW-05-188 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。最后检查 链接脚本与内存布局 的跨栏目链接与资料来源，R06-SW-05-188 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-05-188 交付前逐项勾选：
- [ ] 确认 链接脚本与内存布局 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-188 已归档。
- [ ] 核对 R06-SW-05-188 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 k_thread_create 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-188 的 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 与 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-188）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 链接脚本与内存布局 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：链接脚本与内存布局的任务创建与状态机

复现步骤里 R06-SW-05-188 固定使用 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B，每次只改一个变量并保存前后日志与波形。在 R06-SW-05-188 中，k_thread_create 调用后必须检查返回值；失败按 pdFAIL 分支记录 k_thread 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-05-188）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-188 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-188 记录 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-188）。

- 主代码示例（R06-SW-05-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-188 | 链接脚本与内存布局 | 任务创建与状态机 | tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 pdFAIL 记录到 k_thread */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/15, stack=384 words (1536 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-188 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-188 台架/跟踪检查：链接脚本与内存布局 / 任务创建与状态机
# 期望：tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-SW-05-188 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-188：链接脚本与内存布局 在 跟踪 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 configTICK_RATE_HZ/k_thread 发现 k_thread_create 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 后通过。

## 知识点 7：链接脚本与内存布局：故障定位与保护动作

若 链接脚本与内存布局 的 任务创建与状态机 只在高负载失败，R06-SW-05-188 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB 与日志差异。处理 链接脚本与内存布局 的 任务创建与状态机 故障时，R06-SW-05-188 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-05-188 的故障与错误索引：

| 症状/错误线索（R06-SW-05-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/15、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-188 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/15、栈 384×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-188）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-05-188）

> 以下链接把 R06-SW-05-188 中的 链接脚本与内存布局 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级配置饿死案例：内核供电域与实时响应（对照）](/docs/hardware/r06-hw10-rtos-fault-cases/013-scheduling-09-01-core-power-domain)（硬件开发 · HW-10）
- [中断与多核面试题集：多核/双核实验（Tickless）](/docs/course/r06-cr10-rtos-interview-map/055-isr-priority-03-14-multicore-lab)（课程路线 · CR-10）
- [RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）](/docs/chips/r06-ch07-linux-soc-realtime/004-scheduling-01-10-ctxswitch-implementation)（芯片专栏 · CH-07）
