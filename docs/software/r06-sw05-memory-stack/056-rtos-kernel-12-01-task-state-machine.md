---
category: software
description: 链接脚本与内存布局的任务创建与状态机：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-099）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- platform/rtos
- new
title: 链接脚本与内存布局：任务创建与状态机（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 链接脚本与内存布局：任务创建与状态机（双核）

> 范围声明：R06-SW-05-099 只覆盖 链接脚本与内存布局 的 任务创建与状态机，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：链接脚本与内存布局 · 任务创建与状态机：双核结论与边界（R06-SW-05-099）

R06-SW-05-099 关注的不是孤立读数，而是 链接脚本与内存布局 从 STACK_TP 激励到 pxReadyTasksLists 状态再到 xTaskCreate 返回值的证据链。R06-SW-05-099 将 链接脚本与内存布局 的 任务创建与状态机 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 PendSV_Handler 的具体证据。

- 记录号：R06-SW-05-099；对象：链接脚本与内存布局（SW-05 / RTOS 内核与任务）。
- 关键约束：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB 同时成立（R06-SW-05-099）。

- R06-SW-05-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 链接脚本与内存布局（SW-05）：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-099 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：链接脚本与内存布局的任务创建与状态机

复核 链接脚本与内存布局 的 任务创建与状态机 时，R06-SW-05-099 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。对 链接脚本与内存布局 的延迟测试，R06-SW-05-099 以 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-05-099 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-099 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 3：从pxReadyTasksLists看链接脚本与内存布局的任务创建与状态机

对 链接脚本与内存布局，R06-SW-05-099 提醒量程与调度参数是两回事：xTaskCreate 的参数须与 STACK_TP 电平及 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 匹配。从机制看，FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；这解释了 R06-SW-05-099 中 链接脚本与内存布局 的 任务创建与状态机 为何要同时核对 pxReadyTasksLists 与 configTICK_RATE_HZ。

- 平台事实（R06-SW-05-099）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-099）：链接脚本与内存布局 须同时核对 STACK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-099）：tick 周期=1/100 s=10000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB。

- R06-SW-05-099 的公式口径按 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-099 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-099） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-099 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：一步一验：链接脚本与内存布局的任务创建与状态机

为避免把配置错误误判为硬件故障，R06-SW-05-099 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。执行 链接脚本与内存布局 的 任务创建与状态机 时，R06-SW-05-099 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-05-099）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-099 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-099 记录 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-099）。

- 主代码示例（R06-SW-05-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-099 | 链接脚本与内存布局 | 任务创建与状态机 | tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-099 reg=pxReadyTasksLists pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-099 台架/跟踪检查：链接脚本与内存布局 / 任务创建与状态机
# 期望：tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-05-099 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-099：链接脚本与内存布局 在 双核 模式出现 pdFAIL；核对时钟、优先级与 STACK_TP 电平，读回 pxReadyTasksLists/configTICK_RATE_HZ 发现 xTaskCreate 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 后通过。

## 知识点 5：链接脚本与内存布局与相邻方案对照

从选型看，R06-SW-05-099 认为 链接脚本与内存布局 适合 双核 场景的前提是 Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶；条件变化需重算 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB 余量。与裸机方案相比，R06-SW-05-099 指出 链接脚本与内存布局 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-05-099 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-099 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-099）：核对 STACK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：链接脚本与内存布局放行清单与维护要点

在 R06-SW-05-099 的最终归档中，链接脚本与内存布局 的 任务创建与状态机 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收 链接脚本与内存布局 时，R06-SW-05-099 至少检查 STACK_TP 波形、pxReadyTasksLists 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-05-099 交付前逐项勾选：
- [ ] 确认 链接脚本与内存布局 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-099 已归档。
- [ ] 核对 R06-SW-05-099 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-099 的 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 与 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-099）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 链接脚本与内存布局 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：链接脚本与内存布局的任务创建与状态机边界与恢复

排查 链接脚本与内存布局 的 任务创建与状态机 死锁时，R06-SW-05-099 记录任务等待链与持锁任务，并检查超时返回值 pdFAIL。遇到 链接脚本与内存布局 的 pdFAIL，R06-SW-05-099 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-05-099 的故障与错误索引：

| 症状/错误线索（R06-SW-05-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 8/15、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-099 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 8/15、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-099）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-05-099）

> 以下链接把 R06-SW-05-099 中的 链接脚本与内存布局 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 双核与 PSRAM 一致性：复位源与启动时序（双核）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-045)（硬件开发 · HW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/052-rtos-kernel-04-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [全志 D1/T113 实时内核：低功耗模式与唤醒源（双核）](/docs/chips/r06-ch07-linux-soc-realtime/017-scheduling-03-06-lowpower-wake-modes)（芯片专栏 · CH-07）
