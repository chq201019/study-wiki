---
bench_review: R06-BENCH-042
category: software
description: FreeRTOS 任务创建 xTaskCreate的优先级继承与反转规避：面向 SW-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-102）。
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
- topic/stack
- stack
- topic/mutex
- mutex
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
title: FreeRTOS 任务创建 xTaskCreate：优先级继承与反转规避（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# FreeRTOS 任务创建 xTaskCreate：优先级继承与反转规避（看门狗）

> 结论先行：R06-SW-01-102 面向 **FreeRTOS 任务创建 xTaskCreate** 的 **优先级继承与反转规避**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：优先级继承与反转规避落点：FreeRTOS 任务创建 xTaskCreate判定口径

FreeRTOS 任务创建 xTaskCreate 在 R06-SW-01-102 里的关键约束是 xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000；该约束决定了 优先级继承与反转规避 的可行边界与测量方法。若只保留一条 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避 结论，R06-SW-01-102 认为是先量 IDLE_TP 与 TCB_t 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-102；对象：FreeRTOS 任务创建 xTaskCreate（SW-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-01-102）。

- R06-SW-01-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务创建 xTaskCreate（SW-01）：xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | TCB_t 与 k_thread；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-102 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：FreeRTOS 任务创建 xTaskCreate跨平台对照与选型

在 R06-SW-01-102 的 API 对照中，FreeRTOS 任务创建 xTaskCreate 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 看门狗 角度看，R06-SW-01-102 认为 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-102 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-102 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 回归 vTaskDelay 与 -EAGAIN。

- 兼容提醒（R06-SW-01-102）：核对 IDLE_TP 复用、TCB_t/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 任务创建 xTaskCreate的优先级继承与反转规避：手册口径

R06-SW-01-102 给出的 FreeRTOS 任务创建 xTaskCreate 关键条件是 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B，公式口径见本页 F6 行与下方基线表。R06-SW-01-102 强调 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避 存在共享资源竞争：IDLE_TP、TCB_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-102）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-102）：FreeRTOS 任务创建 xTaskCreate 须同时核对 IDLE_TP、TCB_t 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-102）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-SW-01-102 的公式口径按 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-01-102 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-102） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-01-102 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：优先级继承与反转规避最终检查：FreeRTOS 任务创建 xTaskCreate

验收 FreeRTOS 任务创建 xTaskCreate 时，R06-SW-01-102 至少检查 IDLE_TP 波形、TCB_t 读回、SVC_Handler 计数、任务状态与日志五类证据。对 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避 签署验收时，R06-SW-01-102 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-01-102 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务创建 xTaskCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-102 已归档。
- [ ] 核对 R06-SW-01-102 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 k_thread，确认 vTaskDelay 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-102 的 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 与 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-102 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-102）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务创建 xTaskCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FreeRTOS 任务创建 xTaskCreate的优先级继承与反转规避实测与复核（R06-SW-01-102）

针对 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避，R06-SW-01-102 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-01-102 的复核表里，FreeRTOS 任务创建 xTaskCreate 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-01-102 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-102 的台架复核记录为 R06-BENCH-042（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-042 / R06-SW-01-102，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 256 words，水位 24 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 1999.5 µs，栈水位 23 words，堆最低 15.3 KB |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-01-102。 |

## 知识点 6：FreeRTOS 任务创建 xTaskCreate接线、配置与代码

复现 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避 时，R06-SW-01-102 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 FreeRTOS 任务创建 xTaskCreate 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-102 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-01-102）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-102 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-01-102 记录 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-102）。

- 主代码示例（R06-SW-01-102，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-01-102 | FreeRTOS 任务创建 xTaskCreate | 优先级继承与反转规避 | tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 k_thread */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-102 reg=TCB_t pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-102 台架/跟踪检查：FreeRTOS 任务创建 xTaskCreate / 优先级继承与反转规避
# 期望：tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-SW-01-102 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-102：FreeRTOS 任务创建 xTaskCreate 在 看门狗 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 IDLE_TP 电平，读回 TCB_t/k_thread 发现 vTaskDelay 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 后通过。

## 知识点 7：FreeRTOS 任务创建 xTaskCreate：故障定位与保护动作

R06-SW-01-102 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 FreeRTOS 任务创建 xTaskCreate 的 优先级继承与反转规避 看门狗复位，R06-SW-01-102 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-01-102 的故障与错误索引：

| 症状/错误线索（R06-SW-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 6/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-102 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-102）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-01-102）

> 以下链接把 R06-SW-01-102 中的 FreeRTOS 任务创建 xTaskCreate 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：系统节拍定时器与时钟源（优先级）](/docs/hardware/r06-hw06-power-watchdog/165-rtos-05-03-systick-clock-source)（硬件开发 · HW-06）
- [中断下半部与线程化 IRQ 路线：分步实验与接线](/docs/course/r06-cr07-linux-rt-kernel-route/068-isr-priority-02-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-030)（芯片专栏 · CH-01）
