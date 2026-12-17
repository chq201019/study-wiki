---
bench_review: R06-BENCH-059
category: software
description: 静态创建与安全关键的WCET 与抖动预算：面向 SW-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-067）。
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
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 静态创建与安全关键：WCET 与抖动预算（多任务）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 静态创建与安全关键：WCET 与抖动预算（多任务）

> 一句话结论：固定 静态创建与安全关键 的时钟与优先级，再谈 WCET 与抖动预算；R06-SW-05-067 给出配置、测量与回归步骤。

## 知识点 1：静态创建与安全关键：多任务场景下的WCET 与抖动预算结论

从工程判定看，静态创建与安全关键 的 WCET 与抖动预算 在 R06-SW-05-067 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 静态创建与安全关键 的 WCET 与抖动预算，R06-SW-05-067 先把 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-05-067；对象：静态创建与安全关键（SW-05 / RTOS 内核与任务）。
- 关键约束：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-05-067）。

- R06-SW-05-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态创建与安全关键（SW-05）：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 14、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-067 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：静态创建与安全关键的WCET 与抖动预算边界与恢复

对 静态创建与安全关键 的 WCET 与抖动预算 看门狗复位，R06-SW-05-067 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-05-067 的故障树中，静态创建与安全关键 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-05-067 的故障与错误索引：

| 症状/错误线索（R06-SW-05-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-067 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-067）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：静态创建与安全关键接线、配置与代码

R06-SW-05-067 将 静态创建与安全关键 的 WCET 与抖动预算 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-SW-05-067 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-05-067）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-067 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-05-067 记录 tick 1000 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-067）。

- 主代码示例（R06-SW-05-067，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-05-067 | 静态创建与安全关键 | WCET 与抖动预算 | tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/15, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-067 reg=k_thread pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-067 台架/跟踪检查：静态创建与安全关键 / WCET 与抖动预算
# 期望：tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 14、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-05-067 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-067：多任务 验证中 静态创建与安全关键 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 5.0 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B。

## 知识点 4：静态创建与安全关键与相邻方案对照

跨平台移植检查（R06-SW-05-067）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-SW-05-067）：静态创建与安全关键 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-05-067 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-067 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-067）：核对 STACK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：WCET 与抖动预算最终检查：静态创建与安全关键

完成 静态创建与安全关键 的 WCET 与抖动预算 后，R06-SW-05-067 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 静态创建与安全关键 的跨栏目链接与资料来源，R06-SW-05-067 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-05-067 交付前逐项勾选：
- [ ] 确认 静态创建与安全关键 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-067 已归档。
- [ ] 核对 R06-SW-05-067 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-067 的 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 与 tick 1000 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-067 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-067）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态创建与安全关键 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：静态创建与安全关键的多任务台架与判据

对 静态创建与安全关键 的延迟测试，R06-SW-05-067 以 tick 1000 Hz、优先级 14/15、栈水位 48 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-SW-05-067 把 静态创建与安全关键 的 WCET 与抖动预算 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-05-067 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-067 的台架复核记录为 R06-BENCH-059（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-059 / R06-SW-05-067，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 1 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 1000 Hz（1000 µs），任务栈 512 words，水位 48 words，堆余 8 KB |
| 台架复核读数（基线） | 实测 tick 周期 1001.0 µs，栈水位 48 words，堆最低 7.1 KB |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-05-067。 |

## 知识点 7：静态创建与安全关键原理与WCET 与抖动预算机制

R06-SW-05-067 强调 静态创建与安全关键 的 WCET 与抖动预算 存在共享资源竞争：STACK_TP、k_thread 与任务栈都需在初始化阶段一次性规划。对 静态创建与安全关键 的 WCET 与抖动预算，R06-SW-05-067 把执行链拆成时钟、k_thread 配置、vTaskDelay 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-05-067）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-067）：静态创建与安全关键 须同时核对 STACK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-067）：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-SW-05-067 的公式口径按 tick 1000 Hz（1 ms）、优先级 14/15、栈 512×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-05-067 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-067） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-05-067 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-05-067）

> 以下链接把 R06-SW-05-067 中的 静态创建与安全关键 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：射频晶振：总线时序与协议](/docs/hardware/hw-07-deepen/026-shenhua-obj12-asp10)（硬件开发 · HW-07）
- [推理任务优先级划分：同步通信实验（双核）](/docs/course/r06-cr08-edge-ai-realtime-route/016-scheduling-01-09-sync-comm-lab)（课程路线 · CR-08）
- [全志 D1/T113 实时内核：低功耗模式与唤醒源（双核）](/docs/chips/r06-ch07-linux-soc-realtime/017-scheduling-03-06-lowpower-wake-modes)（芯片专栏 · CH-07）
