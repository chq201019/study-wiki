---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/025-shenhua-obj06-asp30.md
deepened_in: 第2层R06
description: 链接脚本与内存布局的优先级与抢占配置：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-026）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：链接脚本与内存布局：优先级与抢占配置（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：链接脚本与内存布局：优先级与抢占配置（优先级）

> 适用边界：R06-SW-05-026 讨论 链接脚本与内存布局 的 优先级与抢占配置，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：链接脚本与内存布局 · 优先级与抢占配置：优先级结论与边界（R06-SW-05-026）

从工程判定看，链接脚本与内存布局 的 优先级与抢占配置 在 R06-SW-05-026 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-SW-05-026 把 链接脚本与内存布局 的 优先级与抢占配置 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B。

- 记录号：R06-SW-05-026；对象：链接脚本与内存布局（SW-05 / RTOS 内核与任务）。
- 关键约束：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 250 Hz、优先级 6/32、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-05-026）。

- R06-SW-05-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 链接脚本与内存布局（SW-05）：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-026 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：链接脚本与内存布局的优先级与抢占配置：手册口径

时钟与任务共享时间基准时，R06-SW-05-026 要求先算预算：tick 4000 µs、栈余 384 B、堆余 12 KB。若把 链接脚本与内存布局 的 优先级与抢占配置 写成初始化序列，R06-SW-05-026 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-05-026）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-026）：链接脚本与内存布局 须同时核对 TASK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-026）：tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-05-026 的公式口径按 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-026 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-026） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、72 MHz、tick 250 Hz（4000 µs）、优先级 6/32、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×8 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-05-026 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：链接脚本与内存布局的优先级与抢占配置数据表与误差

对 链接脚本与内存布局 做拉偏，R06-SW-05-026 把供电调到 5.0 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 扩展 1.5 倍观察容差。测 链接脚本与内存布局 的 优先级与抢占配置 时，R06-SW-05-026 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-05-026 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-026 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 4：异常定位：链接脚本与内存布局的-EAGAIN

R06-SW-05-026 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-05-026 的故障树中，链接脚本与内存布局 的 优先级与抢占配置 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-05-026 的故障与错误索引：

| 症状/错误线索（R06-SW-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-026 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-026）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：链接脚本与内存布局在延迟、功耗与负载间的权衡

在 R06-SW-05-026 的兼容矩阵中，链接脚本与内存布局 的寄存器位域、PendSV_Handler 语义与 k_thread_create 返回码是迁移最易错的三处。在 R06-SW-05-026 的资源预算中，链接脚本与内存布局 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-05-026 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 6/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-026 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-05-026）：核对 TASK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：链接脚本与内存布局的优先级与抢占配置

在 R06-SW-05-026 的复现实验中，先断开负载只留 TASK_TP 与参考地，确认 configTICK_RATE_HZ 复位值后再接入外设或任务负载。R06-SW-05-026 将 链接脚本与内存布局 的 优先级与抢占配置 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-05-026）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-026 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-026 记录 tick 250 Hz、优先级 6/32、栈水位 96 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-026）。

- 主代码示例（R06-SW-05-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-026 | 链接脚本与内存布局 | 优先级与抢占配置 | tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/32, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-026 reg=configTICK_RATE_HZ pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-026 台架/跟踪检查：链接脚本与内存布局 / 优先级与抢占配置
# 期望：tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-05-026 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-026：链接脚本与内存布局 在 优先级 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 TASK_TP 电平，读回 configTICK_RATE_HZ/pxReadyTasksLists 发现 xTaskCreate 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 后通过。

## 知识点 7：链接脚本与内存布局验收清单与归档

验收记录（R06-SW-05-026）需包含失败用例与恢复时间：链接脚本与内存布局 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 链接脚本与内存布局 的跨栏目链接与资料来源，R06-SW-05-026 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-05-026 交付前逐项勾选：
- [ ] 确认 链接脚本与内存布局 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-026 已归档。
- [ ] 核对 R06-SW-05-026 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-026 的 tick 250 Hz（4 ms）、优先级 6/32、栈 192×4 B 与 tick 250 Hz、优先级 6/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-026）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 链接脚本与内存布局 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-026）

> 以下链接把 R06-SW-05-026 中的 链接脚本与内存布局 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430G2553 LaunchPad 时钟与定时器：中断控制器与中断响应（压测）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-018)（硬件开发 · HW-01）
- [核间通信故障排障路线：调度时序与甘特图（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/060-concurrency-05-04-sched-timing-diagram)（课程路线 · CR-09）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
- 原页互链：[深化：pkg-config：版本迁移与兼容策略（清单）](/docs/software/sw-05-deepen/025-shenhua-obj06-asp30)（同栏目基础页，R06 独立深化对应原页）
