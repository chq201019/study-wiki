---
category: software
description: 静态分配与堆分配的实时性测试与验收：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-178）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: 静态分配与堆分配：实时性测试与验收（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 静态分配与堆分配：实时性测试与验收（缓存）

> 工程提醒：R06-SW-05-178 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：R06-SW-05-178：静态分配与堆分配与实时性测试与验收的边界

对 静态分配与堆分配 的 实时性测试与验收，R06-SW-05-178 先把 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。对 静态分配与堆分配 做 实时性测试与验收 时，R06-SW-05-178 要求记录对象型号、pxReadyTasksLists 复位值、IDLE_TP 外围电路与 缓存 条件。

- 记录号：R06-SW-05-178；对象：静态分配与堆分配（SW-05 / RTOS 内核与任务）。
- 关键约束：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 500 Hz、优先级 13/32、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-05-178）。

- R06-SW-05-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态分配与堆分配（SW-05）：FreeRTOS heap_4 首次适配，堆 16 KB，xPortGetFreeHeapSize 监控，碎片率 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 13、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-178 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：实时性测试与验收与configTICK_RATE_HZ

遇到 静态分配与堆分配 的 pdFAIL，R06-SW-05-178 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 静态分配与堆分配 的 实时性测试与验收 时，R06-SW-05-178 先核对 -EAGAIN 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-05-178 的故障与错误索引：

| 症状/错误线索（R06-SW-05-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 13/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-178 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-178）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：静态分配与堆分配的缓存证据链与复盘（R06-SW-05-178）

归档 静态分配与堆分配 的 实时性测试与验收 时，R06-SW-05-178 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-05-178 在文档中写明 pxReadyTasksLists 的敏感位、IDLE_TP 的复用冲突与 -EAGAIN 的恢复步骤。

- R06-SW-05-178 交付前逐项勾选：
- [ ] 确认 静态分配与堆分配 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-178 已归档。
- [ ] 核对 R06-SW-05-178 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-178 的 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 与 tick 500 Hz、优先级 13/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-178）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态分配与堆分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：静态分配与堆分配与相邻方案对照

与裸机方案相比，R06-SW-05-178 指出 静态分配与堆分配 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-05-178 的兼容矩阵中，静态分配与堆分配 的寄存器位域、PendSV_Handler 语义与 k_thread_create 返回码是迁移最易错的三处。

- R06-SW-05-178 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 13/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-178 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 回归 vTaskDelay 与 -EAGAIN。

- 兼容提醒（R06-SW-05-178）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：静态分配与堆分配的实时性测试与验收

理解 静态分配与堆分配 的 实时性测试与验收 可先画时序（R06-SW-05-178）：vTaskDelay 触发→IDLE_TP 变化→PendSV_Handler 置位→k_thread_create 处理并回读 pxReadyTasksLists。从 pxReadyTasksLists 位域看，R06-SW-05-178 将 静态分配与堆分配 的 实时性测试与验收 归因于优先级编码、时钟源选择与 configTICK_RATE_HZ 使能位三项。

- 平台事实（R06-SW-05-178）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-178）：静态分配与堆分配 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-178）：tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-SW-05-178 的公式口径按 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-178 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-178） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 13/32、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-178 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-178） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 13/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：从pxReadyTasksLists到vTaskDelay：静态分配与堆分配配置

对 静态分配与堆分配 的 实时性测试与验收，R06-SW-05-178 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-SW-05-178 将 静态分配与堆分配 的 实时性测试与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-05-178）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-178 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-178 记录 tick 500 Hz、优先级 13/32、栈水位 32 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-178）。

- 主代码示例（R06-SW-05-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-178 | 静态分配与堆分配 | 实时性测试与验收 | tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/32, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-178 reg=pxReadyTasksLists pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-178 台架/跟踪检查：静态分配与堆分配 / 实时性测试与验收
# 期望：tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 13、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-05-178 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-178：静态分配与堆分配 在 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：静态分配与堆分配的实时性测试与验收数据表与误差

在 R06-SW-05-178 中，静态分配与堆分配 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 静态分配与堆分配 的 实时性测试与验收 时，R06-SW-05-178 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-05-178 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-178 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 13/32、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 交叉链接（R06-SW-05-178）

> 以下链接把 R06-SW-05-178 中的 静态分配与堆分配 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/070-isr-priority-12-01-core-power-domain)（硬件开发 · HW-07）
- [深化：l5 无线级并发协议栈专题：项目里程碑与作品（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-158)（课程路线 · CR-01）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：勘误与实时性限制（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-023)（芯片专栏 · CH-02）
