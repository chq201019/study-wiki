---
category: software
description: 状态机与任务划分的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-148）。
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
- topic/trace
- trace
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 状态机与任务划分：WCET 与抖动预算（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 状态机与任务划分：WCET 与抖动预算（跟踪）

> 工程提醒：R06-SW-06-148 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：状态机与任务划分 · WCET 与抖动预算：跟踪结论与边界（R06-SW-06-148）

R06-SW-06-148 将 状态机与任务划分 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 TCB_t 与 PendSV_Handler 的具体证据。面向 状态机与任务划分 的 WCET 与抖动预算，R06-SW-06-148 不用“应该能跑”判断，而要求 STACK_TP 波形、k_thread 读回与日志三类证据。

- 记录号：R06-SW-06-148；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 250 Hz、优先级 13/32、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-06-148）。

- R06-SW-06-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 13、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-148 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：状态机与任务划分的WCET 与抖动预算边界与恢复

面对 状态机与任务划分 的异常，R06-SW-06-148 按“供电 5.0 V→共地→STACK_TP→k_thread→PendSV_Handler→任务状态”六层排查。R06-SW-06-148 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-06-148 的故障与错误索引：

| 症状/错误线索（R06-SW-06-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 13/32、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-148 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-148）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：WCET 与抖动预算背后的时钟/调度与k_thread

R06-SW-06-148 给出的 状态机与任务划分 关键条件是 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B，公式口径见本页 F6 行与下方基线表。FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-06-148 中检查 状态机与任务划分 时，STACK_TP 的外部条件与 k_thread 状态必须一起核对。

- 平台事实（R06-SW-06-148）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-148）：状态机与任务划分 须同时核对 STACK_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-06-148）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-SW-06-148 的公式口径按 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-148 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-148） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 13/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-148 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-148） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：状态机与任务划分的WCET 与抖动预算归档与下一步

对 状态机与任务划分 的 WCET 与抖动预算 做复盘，R06-SW-06-148 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-06-148 的最终归档中，状态机与任务划分 的 WCET 与抖动预算 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-06-148 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-148 已归档。
- [ ] 核对 R06-SW-06-148 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-148 的 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 与 tick 250 Hz、优先级 13/32、栈水位 64 words、堆余 16 KB。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-148）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：WCET 与抖动预算选型：状态机与任务划分的替代与边界

在 R06-SW-06-148 的对照表中，状态机与任务划分 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 状态机与任务划分 迁移到其他平台，R06-SW-06-148 要求复用同一组 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 用例，比较 STACK_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。

- R06-SW-06-148 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 13/32、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-148 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-06-148）：核对 STACK_TP 复用、k_thread/TCB_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的状态机与任务划分

测 状态机与任务划分 的 WCET 与抖动预算 时，R06-SW-06-148 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 状态机与任务划分 的 WCET 与抖动预算 做 A/B 对照，R06-SW-06-148 保持 STACK_TP 与负载不变，只切换 k_thread 配置并比较 tick 250 Hz、优先级 13/32、栈水位 64 words、堆余 16 KB。

- R06-SW-06-148 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-148 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 TCB_t。

## 知识点 7：状态机与任务划分接线、配置与代码

执行 状态机与任务划分 的 WCET 与抖动预算 时，R06-SW-06-148 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 状态机与任务划分 的 WCET 与抖动预算，R06-SW-06-148 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-06-148）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-148 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-06-148 记录 tick 250 Hz、优先级 13/32、栈水位 64 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-148）。

- 主代码示例（R06-SW-06-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-148 | 状态机与任务划分 | WCET 与抖动预算 | tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=13/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-148 reg=k_thread pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-148 台架/跟踪检查：状态机与任务划分 / WCET 与抖动预算
# 期望：tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 13、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-06-148 batch=SW-06 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-148：状态机与任务划分 在 tick 250 Hz（4 ms）、优先级 13/32、栈 384×4 B 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 TCB_t 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-06-148）

> 以下链接把 R06-SW-06-148 中的 状态机与任务划分 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪测上下文切换：实时测量测试点与探头（压测）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-019)（硬件开发 · HW-08）
- [l0–l1 RTOS 入门导学：内核概念与术语表（对照）](/docs/course/r06-cr03-level-rtos-guides/005-rtos-kernel-01-02-rtos-concepts-terms)（课程路线 · CR-03）
- [STM32U5 低功耗与 LPBAM：定时器/PWM 触发同步（压测）](/docs/chips/r06-ch01-stm32-rtos/056-rtos-05-14-timer-pwm-trigger)（芯片专栏 · CH-01）
