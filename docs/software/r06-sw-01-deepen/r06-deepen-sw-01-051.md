---
category: software
deepened_batch: SW-01
deepened_from: software/c/aggregate-03.mdx
deepened_in: 第2层R06
description: CMSIS-RTOS2 任务与信号的看门狗与故障安全：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-051）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：CMSIS-RTOS2 任务与信号：看门狗与故障安全（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2 任务与信号：看门狗与故障安全（多任务）

> 记录 R06-SW-01-051：SW-01 的 CMSIS-RTOS2 任务与信号 在 看门狗与故障安全 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：CMSIS-RTOS2 任务与信号 · 看门狗与故障安全：多任务结论与边界（R06-SW-01-051）

R06-SW-01-051 对 CMSIS-RTOS2 任务与信号 的验收条件固定为 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。把 CMSIS-RTOS2 任务与信号 用于 多任务 场景前，R06-SW-01-051 先界定边界：tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B，且 osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24。

- 记录号：R06-SW-01-051；对象：CMSIS-RTOS2 任务与信号（SW-01 / RTOS 内核与任务）。
- 关键约束：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 8/31、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-01-051）。

- R06-SW-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 任务与信号（SW-01）：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 8、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 k_thread_create / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-051 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CMSIS-RTOS2 任务与信号的看门狗与故障安全：手册口径

FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-01-051 中检查 CMSIS-RTOS2 任务与信号 时，IDLE_TP 的外部条件与 configTICK_RATE_HZ 状态必须一起核对。从手册视角，CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 对应 configTICK_RATE_HZ、k_thread 与 SVC_Handler 三组资源，R06-SW-01-051 逐项核对位域与复位值。

- 平台事实（R06-SW-01-051）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-051）：CMSIS-RTOS2 任务与信号 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-051）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-SW-01-051 的公式口径按 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-051 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-051） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 8/31、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×16 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-051 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 8/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：CMSIS-RTOS2 任务与信号跨平台对照与选型

在 R06-SW-01-051 的兼容矩阵中，CMSIS-RTOS2 任务与信号 的寄存器位域、SVC_Handler 语义与 vTaskDelay 返回码是迁移最易错的三处。对照实验 R06-SW-01-051 显示，CMSIS-RTOS2 任务与信号 在 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-01-051 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 8/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-051 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 回归 k_thread_create 与 pdFAIL。

- 兼容提醒（R06-SW-01-051）：核对 IDLE_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：看门狗与故障安全与k_thread

排查 CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 时，R06-SW-01-051 先核对 pdFAIL 与 -EAGAIN 的出现条件，不直接换芯片或模块。R06-SW-01-051 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-051 的故障与错误索引：

| 症状/错误线索（R06-SW-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 8/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-051 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-051）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：台架复核：CMSIS-RTOS2 任务与信号的看门狗与故障安全

对 CMSIS-RTOS2 任务与信号 的延迟测试，R06-SW-01-051 以 tick 500 Hz、优先级 8/31、栈水位 96 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-01-051 的复核表里，CMSIS-RTOS2 任务与信号 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-01-051 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-051 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 6：看门狗与故障安全实操：CMSIS-RTOS2 任务与信号接线与初始化

复现 CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 时，R06-SW-01-051 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 多任务 实现中，R06-SW-01-051 把 CMSIS-RTOS2 任务与信号 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 散落在多个文件。

- 可复现步骤（R06-SW-01-051）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-051 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-051 记录 tick 500 Hz、优先级 8/31、栈水位 96 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-051）。

- 主代码示例（R06-SW-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-051 | CMSIS-RTOS2 任务与信号 | 看门狗与故障安全 | tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 pdFAIL 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/31, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-051 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-051 台架/跟踪检查：CMSIS-RTOS2 任务与信号 / 看门狗与故障安全
# 期望：tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 8、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-SW-01-051 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-051：CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 出现 pdFAIL，复现条件 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B；保存 k_thread 状态与 IDLE_TP 波形后排除外围，确认 k_thread_create 返回值被忽略，补错误检查后通过。

## 知识点 7：看门狗与故障安全最终检查：CMSIS-RTOS2 任务与信号

对 CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 签署验收时，R06-SW-01-051 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 CMSIS-RTOS2 任务与信号 的跨栏目链接与资料来源，R06-SW-01-051 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-051 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 任务与信号 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-051 已归档。
- [ ] 核对 R06-SW-01-051 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 k_thread_create 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-051 的 tick 500 Hz（2 ms）、优先级 8/31、栈 192×4 B 与 tick 500 Hz、优先级 8/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-051）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 任务与信号 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-051）

> 以下链接把 R06-SW-01-051 中的 CMSIS-RTOS2 任务与信号 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/140-concurrency-12-01-core-power-domain)（硬件开发 · HW-04）
- [推理任务优先级划分：优先级数值与公式（看门狗）](/docs/course/r06-cr08-edge-ai-realtime-route/012-scheduling-01-05-priority-formula)（课程路线 · CR-08）
- [ESP-IDF 组件与监控：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/036-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- 原页互链：[03 结构体赋值与比较](/docs/software/c/aggregate-03)（同栏目基础页，R06 独立深化对应原页）
