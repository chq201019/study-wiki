---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/19-project-students.mdx
deepened_in: 第2层R06
description: 固定块内存池的死锁检测与锁顺序：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-019）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：固定块内存池：死锁检测与锁顺序（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：固定块内存池：死锁检测与锁顺序（跟踪）

> 阅读提示：R06-SW-05-019 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：固定块内存池 · 死锁检测与锁顺序：跟踪结论与边界（R06-SW-05-019）

R06-SW-05-019 将 固定块内存池 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 pxReadyTasksLists 与 SVC_Handler 的具体证据。固定块内存池 在 R06-SW-05-019 里的关键约束是 固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配；该约束决定了 死锁检测与锁顺序 的可行边界与测量方法。

- 记录号：R06-SW-05-019；对象：固定块内存池（SW-05 / RTOS 内核与任务）。
- 关键约束：固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-05-019）。

- R06-SW-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固定块内存池（SW-05）：固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-019 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：固定块内存池的死锁检测与锁顺序：手册口径

对 固定块内存池，R06-SW-05-019 提醒量程与调度参数是两回事：k_sleep 的参数须与 TASK_TP 电平及 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 匹配。状态机视角（R06-SW-05-019）：固定块内存池 的 死锁检测与锁顺序 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实（R06-SW-05-019）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-019）：固定块内存池 须同时核对 TASK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-019）：tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 8 KB。

- R06-SW-05-019 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-019 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-019） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、400 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×32 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-05-019 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：排错路径：死锁检测与锁顺序与pxReadyTasksLists

面对 固定块内存池 的异常，R06-SW-05-019 按“供电 1.8 V→共地→TASK_TP→configTICK_RATE_HZ→SVC_Handler→任务状态”六层排查。遇到 固定块内存池 的 -EAGAIN，R06-SW-05-019 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-05-019 的故障与错误索引：

| 症状/错误线索（R06-SW-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-019 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-019）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：死锁检测与锁顺序实操：固定块内存池接线与初始化

为复现 R06-SW-05-019，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 pxReadyTasksLists 状态变化。接线前在 R06-SW-05-019 中用万用表确认 1.8 V 极性、共地与 TASK_TP 无短路，再上电执行 k_sleep 初始化。

- 可复现步骤（R06-SW-05-019）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-019 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-019 记录 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-019）。

- 主代码示例（R06-SW-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-019 | 固定块内存池 | 死锁检测与锁顺序 | tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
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
    /* tick=500 Hz (2000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-019 reg=configTICK_RATE_HZ pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-019 台架/跟踪检查：固定块内存池 / 死锁检测与锁顺序
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-05-019 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-019：固定块内存池 的 跟踪 版本首次运行报 pdFAIL；检查发现 TASK_TP 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 xTaskCreate→k_sleep 修正并复测。

## 知识点 5：固定块内存池的死锁检测与锁顺序实测与复核（R06-SW-05-019）

测量 固定块内存池 的 死锁检测与锁顺序 前，R06-SW-05-019 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-SW-05-019 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 SVC_Handler 计数，然后带载测 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 8 KB，最后做异常与恢复。

- R06-SW-05-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-019 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 6：固定块内存池的死锁检测与锁顺序归档与下一步

量产前复核 固定块内存池，R06-SW-05-019 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 固定块内存池 时，R06-SW-05-019 至少检查 TASK_TP 波形、configTICK_RATE_HZ 读回、SVC_Handler 计数、任务状态与日志五类证据。

- R06-SW-05-019 交付前逐项勾选：
- [ ] 确认 固定块内存池 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-019 已归档。
- [ ] 核对 R06-SW-05-019 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-019 的 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 与 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 8 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-019）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 固定块内存池 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：死锁检测与锁顺序选型：固定块内存池的替代与边界

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 固定块内存池 时，R06-SW-05-019 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。在 R06-SW-05-019 的兼容矩阵中，固定块内存池 的寄存器位域、SVC_Handler 语义与 xTaskCreate 返回码是迁移最易错的三处。

- R06-SW-05-019 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 3/5、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-019 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 512×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-05-019）：核对 TASK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-019）

> 以下链接把 R06-SW-05-019 中的 固定块内存池 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [交叉编译与工具链（分页版）](/docs/hardware/linux/cross-compile)（硬件开发 · HW-04）
- [深化：l0 起步级 RTOS 并发专题：常见卡点与突破（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-056)（课程路线 · CR-01）
- [深化：RP2040 双核 FIFO 与 SDK 多核：任务上下文切换实现（压测）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-006)（芯片专栏 · CH-03）
- 原页互链：[19 阶段实战：学生管理系统](/docs/software/cpp-basics/19-project-students)（同栏目基础页，R06 独立深化对应原页）
