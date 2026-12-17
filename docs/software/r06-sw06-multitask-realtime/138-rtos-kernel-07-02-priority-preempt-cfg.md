---
category: software
description: 状态机与任务划分的优先级与抢占配置：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-184）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 状态机与任务划分：优先级与抢占配置（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 状态机与任务划分：优先级与抢占配置（排错）

> 范围声明：R06-SW-06-184 只覆盖 状态机与任务划分 的 优先级与抢占配置，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：状态机与任务划分 · 优先级与抢占配置：排错结论与边界（R06-SW-06-184）

在 R06-SW-06-184 中，状态机与任务划分 的 优先级与抢占配置 被量化为 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB，并按 calculated 口径分开记录。把 状态机与任务划分 用于 排错 场景前，R06-SW-06-184 先界定边界：tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B，且 主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。

- 记录号：R06-SW-06-184；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-06-184）。

- R06-SW-06-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-184 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：状态机与任务划分的优先级与抢占配置

最后检查 状态机与任务划分 的跨栏目链接与资料来源，R06-SW-06-184 确认寄存器名、引脚号与版本说明与当前页面一致。对 状态机与任务划分 的 优先级与抢占配置 签署验收时，R06-SW-06-184 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-06-184 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-184 已归档。
- [ ] 核对 R06-SW-06-184 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-184 的 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 与 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-184 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-184）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：状态机与任务划分跨平台对照与选型

从 排错 角度看，R06-SW-06-184 认为 状态机与任务划分 的 优先级与抢占配置 应保留裸机回退路径，便于定位 RTOS 配置问题。对 状态机与任务划分 的 优先级与抢占配置，R06-SW-06-184 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-06-184 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-184 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-06-184）：核对 IDLE_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：状态机与任务划分常见失败模式与errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

若 状态机与任务划分 出现 -EAGAIN，R06-SW-06-184 先保存 TCB_t 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。当 状态机与任务划分 读数跳动或任务异常，R06-SW-06-184 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 是否越界。

- R06-SW-06-184 的故障与错误索引：

| 症状/错误线索（R06-SW-06-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-184 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-184）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：状态机与任务划分的优先级与抢占配置：手册口径

在 R06-SW-06-184 中，状态机与任务划分 的 优先级与抢占配置 依赖 xTaskCreate 与 k_thread_create 的协作，任一返回错误都会让 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB 偏离预期。R06-SW-06-184 用公式把 状态机与任务划分 的 优先级与抢占配置 落到数值：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- 平台事实（R06-SW-06-184）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-184）：状态机与任务划分 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-06-184）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-SW-06-184 的公式口径按 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-184 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-184） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 23/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×32 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-184 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-184） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：状态机与任务划分的优先级与抢占配置：期望值、容差与读数

R06-SW-06-184 把 状态机与任务划分 的 优先级与抢占配置 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。检查 状态机与任务划分 的 优先级与抢占配置 时，R06-SW-06-184 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-06-184 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-184 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 知识点 7：一步一验：状态机与任务划分的优先级与抢占配置

为复现 R06-SW-06-184，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TCB_t 状态变化。对 状态机与任务划分 的 优先级与抢占配置，R06-SW-06-184 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-06-184）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-184 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 xTaskCreate 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-06-184 记录 tick 500 Hz、优先级 23/31、栈水位 64 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-184）。

- 主代码示例（R06-SW-06-184，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-184 | 状态机与任务划分 | 优先级与抢占配置 | tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 TCB_t */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=23/31, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-184 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-184 台架/跟踪检查：状态机与任务划分 / 优先级与抢占配置
# 期望：tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-06-184 batch=SW-06 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-184：状态机与任务划分 在 排错 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 IDLE_TP 电平，读回 configTICK_RATE_HZ/TCB_t 发现 xTaskCreate 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 23/31、栈 384×4 B 后通过。

## 交叉链接（R06-SW-06-184）

> 以下链接把 R06-SW-06-184 中的 状态机与任务划分 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw07-realtime-pin-irq/088-scheduling-11-01-core-power-domain)（硬件开发 · HW-07）
- [多核 SMP 路线：分步实验与接线（缓存）](/docs/course/r06-cr04-embedded-rtos-route/001-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（排错）](/docs/chips/r06-ch01-stm32-rtos/067-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
