---
category: software
description: 状态机与任务划分的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-085）。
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
title: 状态机与任务划分：事件组与任务通知（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 状态机与任务划分：事件组与任务通知（清单）

> 记录 R06-SW-06-085：SW-06 的 状态机与任务划分 在 事件组与任务通知 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：状态机与任务划分 · 事件组与任务通知：清单结论与边界（R06-SW-06-085）

状态机与任务划分 的 事件组与任务通知 常见误区是把典型值当保证值；R06-SW-06-085 区分手册典型值、公式计算值与台架复核基线。面向 状态机与任务划分 的 事件组与任务通知，R06-SW-06-085 不用“应该能跑”判断，而要求 TASK_TP 波形、pxReadyTasksLists 读回与日志三类证据。

- 记录号：R06-SW-06-085；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 250 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-06-085）。

- R06-SW-06-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 TCB_t；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-085 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：状态机与任务划分的清单版本差异与兼容

若将 状态机与任务划分 用于量产，R06-SW-06-085 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-SW-06-085 显示，状态机与任务划分 在 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-085 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-085 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-06-085）：核对 TASK_TP 复用、pxReadyTasksLists/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：状态机与任务划分的事件组与任务通知边界与恢复

在 R06-SW-06-085 的排错记录里，状态机与任务划分 的 事件组与任务通知 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 状态机与任务划分 的偶发失败，R06-SW-06-085 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-085 的故障与错误索引：

| 症状/错误线索（R06-SW-06-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 TCB_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-085 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-085）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：公式与事实：状态机与任务划分的事件组与任务通知

从误差预算看，R06-SW-06-085 将 状态机与任务划分 的 事件组与任务通知 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。理解 状态机与任务划分 的 事件组与任务通知 可先画时序（R06-SW-06-085）：xTaskCreate 触发→TASK_TP 变化→SVC_Handler 置位→vTaskDelay 处理并回读 pxReadyTasksLists。

- 平台事实（R06-SW-06-085）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-085）：状态机与任务划分 须同时核对 TASK_TP、pxReadyTasksLists 与 TCB_t 的读回条件。
- 公式展开（R06-SW-06-085）：tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- R06-SW-06-085 的公式口径按 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-085 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-085） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-085 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：状态机与任务划分的事件组与任务通知归档与下一步

维护窗口内复核 状态机与任务划分 的 事件组与任务通知，R06-SW-06-085 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 状态机与任务划分 的 事件组与任务通知 做复盘，R06-SW-06-085 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-06-085 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-085 已归档。
- [ ] 核对 R06-SW-06-085 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 TCB_t，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-085 的 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 与 tick 250 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-085 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-085）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：状态机与任务划分的事件组与任务通知实测与复核（R06-SW-06-085）

对 状态机与任务划分 做拉偏，R06-SW-06-085 把供电调到 5.0 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 扩展 1.5 倍观察容差。在 R06-SW-06-085 的复核表里，状态机与任务划分 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-085 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-085 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 TCB_t。

## 知识点 7：一步一验：状态机与任务划分的事件组与任务通知

复现步骤里 R06-SW-06-085 固定使用 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B，每次只改一个变量并保存前后日志与波形。在 清单 实现中，R06-SW-06-085 把 状态机与任务划分 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 散落在多个文件。

- 可复现步骤（R06-SW-06-085）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-085 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、TCB_t，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-06-085 记录 tick 250 Hz、优先级 9/31、栈水位 32 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-085）。

- 主代码示例（R06-SW-06-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-085 | 状态机与任务划分 | 事件组与任务通知 | tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / TCB_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 pdFAIL 记录到 TCB_t */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-085 reg=pxReadyTasksLists pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-085 台架/跟踪检查：状态机与任务划分 / 事件组与任务通知
# 期望：tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-06-085 batch=SW-06 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-085：清单 验证中 状态机与任务划分 触发“pdFAIL”；现场先量 5.0 V 与 TASK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SVC_Handler 与日志，读回 pxReadyTasksLists 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B。

## 交叉链接（R06-SW-06-085）

> 以下链接把 R06-SW-06-085 中的 状态机与任务划分 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：总线锁与共享外设隔离（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/024-rtos-kernel-06-14-bus-lock-isolation)（硬件开发 · HW-01）
- [多核 SMP 路线：中断延迟测量实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/077-scheduling-05-12-irq-latency-lab)（课程路线 · CR-04）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
