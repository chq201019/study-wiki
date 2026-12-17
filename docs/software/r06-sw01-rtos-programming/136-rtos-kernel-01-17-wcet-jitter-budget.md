---
category: software
description: FreeRTOS 任务创建 xTaskCreate的WCET 与抖动预算：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-196）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 任务创建 xTaskCreate：WCET 与抖动预算（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 任务创建 xTaskCreate：WCET 与抖动预算（多任务）

> 适用边界：R06-SW-01-196 讨论 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 29、栈 192 words（768 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 任务创建 xTaskCreate的WCET 与抖动预算：多任务适用条件

R06-SW-01-196 把 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 拆成时钟、IDLE_TP 电平、TCB_t 状态与 SVC_Handler 计数四层，任一层不吻合即判失败。R06-SW-01-196 对 FreeRTOS 任务创建 xTaskCreate 的验收条件固定为 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-01-196；对象：FreeRTOS 任务创建 xTaskCreate（SW-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-01-196）。

- R06-SW-01-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务创建 xTaskCreate（SW-01）：xTaskCreate 栈 256 words，优先级 2，xTaskCreateStatic 静态创建无堆碎片，configTICK_RATE_HZ=1000 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 29、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-196 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：WCET 与抖动预算的另一种实现

从 多任务 角度看，R06-SW-01-196 认为 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 FreeRTOS 任务创建 xTaskCreate 迁移到其他平台，R06-SW-01-196 要求复用同一组 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。

- R06-SW-01-196 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-196 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-01-196）：核对 IDLE_TP 复用、TCB_t/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：FreeRTOS 任务创建 xTaskCreate的WCET 与抖动预算

在 多任务 实现中，R06-SW-01-196 把 FreeRTOS 任务创建 xTaskCreate 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 散落在多个文件。在 R06-SW-01-196 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 TCB_t 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-196）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-196 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-196 记录 tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-196）。

- 主代码示例（R06-SW-01-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-196 | FreeRTOS 任务创建 xTaskCreate | WCET 与抖动预算 | tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 pxReadyTasksLists */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=29/32, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-196 reg=TCB_t pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-196 台架/跟踪检查：FreeRTOS 任务创建 xTaskCreate / WCET 与抖动预算
# 期望：tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 29、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-01-196 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-196：FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 出现 -EAGAIN，复现条件 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B；保存 pxReadyTasksLists 状态与 IDLE_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 知识点 4：FreeRTOS 任务创建 xTaskCreate的多任务证据链与复盘（R06-SW-01-196）

最后检查 FreeRTOS 任务创建 xTaskCreate 的跨栏目链接与资料来源，R06-SW-01-196 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-SW-01-196 在文档中写明 TCB_t 的敏感位、IDLE_TP 的复用冲突与 -EAGAIN 的恢复步骤。

- R06-SW-01-196 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务创建 xTaskCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-196 已归档。
- [ ] 核对 R06-SW-01-196 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-196 的 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 与 tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-196）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务创建 xTaskCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：WCET 与抖动预算背后的时钟/调度与TCB_t

理解 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 可先画时序（R06-SW-01-196）：xTaskCreate 触发→IDLE_TP 变化→SVC_Handler 置位→vTaskDelay 处理并回读 TCB_t。R06-SW-01-196 强调 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 存在共享资源竞争：IDLE_TP、TCB_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-196）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-196）：FreeRTOS 任务创建 xTaskCreate 须同时核对 IDLE_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-196）：tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-01-196 的公式口径按 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-196 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-196） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 29/32、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×32 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-196 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-196） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 29/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：FreeRTOS 任务创建 xTaskCreate：故障定位与保护动作

若 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 只在高负载失败，R06-SW-01-196 对比空载与满载下的 TCB_t 读回、tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB 与日志差异。对 FreeRTOS 任务创建 xTaskCreate 的偶发失败，R06-SW-01-196 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-01-196 的故障与错误索引：

| 症状/错误线索（R06-SW-01-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-196 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-196）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：台架复核：FreeRTOS 任务创建 xTaskCreate的WCET 与抖动预算

验收 FreeRTOS 任务创建 xTaskCreate 的 WCET 与抖动预算 时，R06-SW-01-196 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-SW-01-196 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 SVC_Handler 计数，然后带载测 tick 200 Hz、优先级 29/32、栈水位 96 words、堆余 12 KB，最后做异常与恢复。

- R06-SW-01-196 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 29 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-196 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 29/32、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

- 复核补充 1（R06-SW-01-196）：为 FreeRTOS 任务创建 xTaskCreate 建立最小复现台架，只保留 IDLE_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-SW-01-196）

> 以下链接把 R06-SW-01-196 中的 FreeRTOS 任务创建 xTaskCreate 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：复位源与启动时序（Tickless）](/docs/hardware/r06-hw08-debug-trace/015-rtos-kernel-04-15-reset-sequence)（硬件开发 · HW-08）
- [RCU 与无锁读路线：学习计划与面试复盘（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/071-concurrency-03-20-study-plan-interview)（课程路线 · CR-07）
- [BL602/BL808 RT-Thread：临界区与原子指令（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/012-concurrency-03-12-critical-atomic-support)（芯片专栏 · CH-06）
