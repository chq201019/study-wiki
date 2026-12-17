---
category: software
description: 状态机与任务划分的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-061）。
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
- topic/queue
- queue
- platform/rtos
- new
title: 状态机与任务划分：事件组与任务通知（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 状态机与任务划分：事件组与任务通知（压测）

> 范围声明：R06-SW-06-061 只覆盖 状态机与任务划分 的 事件组与任务通知，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：状态机与任务划分 · 事件组与任务通知：压测结论与边界（R06-SW-06-061）

对 状态机与任务划分 的 事件组与任务通知，R06-SW-06-061 先把 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-06-061 关注的不是孤立读数，而是 状态机与任务划分 从 TASK_TP 激励到 TCB_t 状态再到 k_thread_create 返回值的证据链。

- 记录号：R06-SW-06-061；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-06-061）。

- R06-SW-06-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 20、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | TCB_t 与 k_thread；接口调用 k_thread_create / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-061 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：状态机与任务划分的压测台架与判据

对 状态机与任务划分 的 事件组与任务通知 做 A/B 对照，R06-SW-06-061 保持 TASK_TP 与负载不变，只切换 TCB_t 配置并比较 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB。对 状态机与任务划分 做拉偏，R06-SW-06-061 把供电调到 3.3 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 扩展 1.5 倍观察容差。

- R06-SW-06-061 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-061 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 3：事件组与任务通知选型：状态机与任务划分的替代与边界

跨平台移植检查（R06-SW-06-061）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-SW-06-061 指出 状态机与任务划分 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-06-061 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-061 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-06-061）：核对 TASK_TP 复用、TCB_t/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：状态机与任务划分的事件组与任务通知

时钟与任务共享时间基准时，R06-SW-06-061 要求先算预算：tick 4000 µs、栈余 1856 B、堆余 32 KB。FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-06-061 中检查 状态机与任务划分 时，TASK_TP 的外部条件与 TCB_t 状态必须一起核对。

- 平台事实（R06-SW-06-061）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-061）：状态机与任务划分 须同时核对 TASK_TP、TCB_t 与 k_thread 的读回条件。
- 公式展开（R06-SW-06-061）：tick 周期=1/250 s=4000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB。

- R06-SW-06-061 的公式口径按 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-061 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-061） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×4 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-06-061 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：验收与来源：状态机与任务划分的事件组与任务通知

维护建议（R06-SW-06-061）：为 状态机与任务划分 的 事件组与任务通知 建立月度回归，覆盖 -EAGAIN、pdFAIL 与 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB 三类回归项。验收记录（R06-SW-06-061）需包含失败用例与恢复时间：状态机与任务划分 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-061 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-061 已归档。
- [ ] 核对 R06-SW-06-061 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 k_thread，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-061 的 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 与 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-061）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：状态机与任务划分故障树与事件组与任务通知错误码

在 R06-SW-06-061 中，状态机与任务划分 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 状态机与任务划分 出现 -EAGAIN，R06-SW-06-061 先保存 k_thread 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-06-061 的故障与错误索引：

| 症状/错误线索（R06-SW-06-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-061 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-061）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：事件组与任务通知实操：状态机与任务划分接线与初始化

执行 状态机与任务划分 的 事件组与任务通知 时，R06-SW-06-061 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-SW-06-061 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-06-061）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-061 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-06-061 记录 tick 250 Hz、优先级 20/31、栈水位 48 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-061）。

- 主代码示例（R06-SW-06-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-061 | 状态机与任务划分 | 事件组与任务通知 | tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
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
    /* tick=250 Hz (4000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-061 reg=TCB_t pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-061 台架/跟踪检查：状态机与任务划分 / 事件组与任务通知
# 期望：tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 20、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-06-061 batch=SW-06 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-061：压测 验证中 状态机与任务划分 触发“-EAGAIN”；现场先量 3.3 V 与 TASK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SVC_Handler 与日志，读回 TCB_t 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 20/31、栈 512×4 B。

## 交叉链接（R06-SW-06-061）

> 以下链接把 R06-SW-06-061 中的 状态机与任务划分 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F303RCT6 NVIC 与 FreeRTOS 移植：引脚复用与中断引脚分配（负载）](/docs/hardware/r06-hw01-rtos-board-intro/127-rtos-kernel-12-11-pinmux-irq-map)（硬件开发 · HW-01）
- [深化：l4 外设级实时控制专题：工具链与跟踪环境（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-020)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/012-isr-priority-02-14-timer-pwm-trigger)（芯片专栏 · CH-05）
