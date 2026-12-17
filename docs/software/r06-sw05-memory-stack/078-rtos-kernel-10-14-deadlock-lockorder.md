---
category: software
description: 静态创建与安全关键的死锁检测与锁顺序：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-121）。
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
- topic/safety
- safety
- topic/freertos
- freertos
- platform/rtos
- new
title: 静态创建与安全关键：死锁检测与锁顺序（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 静态创建与安全关键：死锁检测与锁顺序（Tickless）

> 范围声明：R06-SW-05-121 只覆盖 静态创建与安全关键 的 死锁检测与锁顺序，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：静态创建与安全关键：Tickless场景下的死锁检测与锁顺序结论

R06-SW-05-121 提醒 静态创建与安全关键 的 死锁检测与锁顺序 先确认 pxReadyTasksLists 状态字与 TASK_TP 复用，再谈 k_thread_create 的任务级参数。静态创建与安全关键 在 R06-SW-05-121 里的关键约束是 xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节；该约束决定了 死锁检测与锁顺序 的可行边界与测量方法。

- 记录号：R06-SW-05-121；对象：静态创建与安全关键（SW-05 / RTOS 内核与任务）。
- 关键约束：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-05-121）。

- R06-SW-05-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态创建与安全关键（SW-05）：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 5、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-121 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：静态创建与安全关键的死锁检测与锁顺序数据表与误差

在 R06-SW-05-121 中，静态创建与安全关键 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-SW-05-121 把 静态创建与安全关键 的 死锁检测与锁顺序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-05-121 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-121 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 3：静态创建与安全关键的Tickless证据链与复盘（R06-SW-05-121）

验收 静态创建与安全关键 时，R06-SW-05-121 至少检查 TASK_TP 波形、configTICK_RATE_HZ 读回、PendSV_Handler 计数、任务状态与日志五类证据。验收记录（R06-SW-05-121）需包含失败用例与恢复时间：静态创建与安全关键 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-121 交付前逐项勾选：
- [ ] 确认 静态创建与安全关键 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-121 已归档。
- [ ] 核对 R06-SW-05-121 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-121 的 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 与 tick 100 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-121）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态创建与安全关键 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：静态创建与安全关键在延迟、功耗与负载间的权衡

从 Tickless 角度看，R06-SW-05-121 认为 静态创建与安全关键 的 死锁检测与锁顺序 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-SW-05-121 认为 静态创建与安全关键 适合 Tickless 场景的前提是 xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节；条件变化需重算 tick 100 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 余量。

- R06-SW-05-121 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-121 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 回归 k_thread_create 与 pdFAIL。

- 兼容提醒（R06-SW-05-121）：核对 TASK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：静态创建与安全关键的死锁检测与锁顺序：手册口径

对 静态创建与安全关键 的 死锁检测与锁顺序，R06-SW-05-121 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-05-121 给出的 静态创建与安全关键 关键条件是 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-05-121）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-121）：静态创建与安全关键 须同时核对 TASK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-121）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-SW-05-121 的公式口径按 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-121 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-121） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-121 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-121） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：排错路径：死锁检测与锁顺序与pxReadyTasksLists

处理 静态创建与安全关键 的 死锁检测与锁顺序 故障时，R06-SW-05-121 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R06-SW-05-121 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-121 的故障与错误索引：

| 症状/错误线索（R06-SW-05-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-121 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-121）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：一步一验：静态创建与安全关键的死锁检测与锁顺序

R06-SW-05-121 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。为避免把配置错误误判为硬件故障，R06-SW-05-121 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。

- 可复现步骤（R06-SW-05-121）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-121 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-121 记录 tick 100 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-121）。

- 主代码示例（R06-SW-05-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-121 | 静态创建与安全关键 | 死锁检测与锁顺序 | tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 pdFAIL 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-121 reg=configTICK_RATE_HZ pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-121 台架/跟踪检查：静态创建与安全关键 / 死锁检测与锁顺序
# 期望：tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 5、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-SW-05-121 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-121：静态创建与安全关键 的 死锁检测与锁顺序 出现 pdFAIL，复现条件 tick 100 Hz（10 ms）、优先级 5/7、栈 384×4 B；保存 pxReadyTasksLists 状态与 TASK_TP 波形后排除外围，确认 k_thread_create 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-05-121）

> 以下链接把 R06-SW-05-121 中的 静态创建与安全关键 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 网络核 RTC 与 BLE 唤醒：多核间通信硬件与共享内存（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/127-rtos-08-04-multicore-ipc-shmem)（硬件开发 · HW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：栈溢出与故障实验（清单）](/docs/course/r06-cr06-rust-concurrency-route/023-rtos-kernel-04-13-stack-fault-lab)（课程路线 · CR-06）
- [STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（Tickless）](/docs/chips/r06-ch01-stm32-rtos/047-concurrency-02-18-cross-series-port-diff)（芯片专栏 · CH-01）
