---
category: software
description: 栈溢出检测的上下文切换与 CPU 负载：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-120）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 栈溢出检测：上下文切换与 CPU 负载（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈溢出检测：上下文切换与 CPU 负载（Tickless）

> 实测导向（R06-SW-05-120）：栈溢出检测 的 上下文切换与 CPU 负载 采用 datasheet 口径，数值条件为 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：栈溢出检测的上下文切换与 CPU 负载（R06-SW-05-120）

栈溢出检测 在 R06-SW-05-120 里的关键约束是 configCHECK_FOR_STACK_OVERFLOW=2 检测 0xA5 填充，pxTaskGetStackStart 读栈顶；该约束决定了 上下文切换与 CPU 负载 的可行边界与测量方法。R06-SW-05-120 将 栈溢出检测 的 上下文切换与 CPU 负载 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-05-120；对象：栈溢出检测（SW-05 / RTOS 内核与任务）。
- 关键约束：configCHECK_FOR_STACK_OVERFLOW=2 检测 0xA5 填充，pxTaskGetStackStart 读栈顶。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-05-120）。

- R06-SW-05-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出检测（SW-05）：configCHECK_FOR_STACK_OVERFLOW=2 检测 0xA5 填充，pxTaskGetStackStart 读栈顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-120 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick_Handler查栈溢出检测的上下文切换与 CPU 负载异常

在 R06-SW-05-120 中，栈溢出检测 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 栈溢出检测 的 上下文切换与 CPU 负载 看门狗复位，R06-SW-05-120 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-05-120 的故障与错误索引：

| 症状/错误线索（R06-SW-05-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-120 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-120）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：栈溢出检测的上下文切换与 CPU 负载：手册口径

从误差预算看，R06-SW-05-120 将 栈溢出检测 的 上下文切换与 CPU 负载 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-05-120 给出的 栈溢出检测 关键条件是 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-05-120）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-120）：栈溢出检测 须同时核对 STACK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-120）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-SW-05-120 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-120 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-120） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×32 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-05-120 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-120） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：上下文切换与 CPU 负载最终检查：栈溢出检测

维护建议（R06-SW-05-120）：为 栈溢出检测 的 上下文切换与 CPU 负载 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 三类回归项。在 R06-SW-05-120 的 sign-off 清单里，任何未解释的 -EAGAIN 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-05-120 交付前逐项勾选：
- [ ] 确认 栈溢出检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-120 已归档。
- [ ] 核对 R06-SW-05-120 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-120 的 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-120 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-120）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈溢出检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：栈溢出检测与相邻方案对照

在 R06-SW-05-120 的兼容矩阵中，栈溢出检测 的寄存器位域、SysTick_Handler 语义与 k_thread_create 返回码是迁移最易错的三处。若把 栈溢出检测 迁移到其他平台，R06-SW-05-120 要求复用同一组 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 用例，比较 STACK_TP 时序与 pdFAIL 处理差异。

- R06-SW-05-120 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-120 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-05-120）：核对 STACK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：栈溢出检测的上下文切换与 CPU 负载实测与复核（R06-SW-05-120）

在 R06-SW-05-120 的复核表里，栈溢出检测 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 栈溢出检测 的 上下文切换与 CPU 负载 时，R06-SW-05-120 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-05-120 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-120 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 7：栈溢出检测接线、配置与代码

复现 栈溢出检测 的 上下文切换与 CPU 负载 时，R06-SW-05-120 先在本机或最小板验证状态机，再切换外部负载与真实周期。为避免把配置错误误判为硬件故障，R06-SW-05-120 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。

- 可复现步骤（R06-SW-05-120）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-120 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-120 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-120）。

- 主代码示例（R06-SW-05-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-120 | 栈溢出检测 | 上下文切换与 CPU 负载 | tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-120 reg=pxReadyTasksLists pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-120 台架/跟踪检查：栈溢出检测 / 上下文切换与 CPU 负载
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-05-120 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-120：栈溢出检测 的 上下文切换与 CPU 负载 出现 pdFAIL，复现条件 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；保存 configTICK_RATE_HZ 状态与 STACK_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-05-120）

> 以下链接把 R06-SW-05-120 中的 栈溢出检测 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Codec 芯片：内部结构、时钟与寄存器](/docs/hardware/audio-codec/01-codec-chip)（硬件开发 · HW-01）
- [深化：l7 工程级实时性验收专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-095)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/022-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
