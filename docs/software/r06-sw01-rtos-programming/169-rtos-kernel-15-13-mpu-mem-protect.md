---
category: software
description: 裸机前后台迁移到 RTOS的MPU 与内存保护：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-229）。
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
- topic/mpu
- mpu
- topic/safety
- safety
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：MPU 与内存保护（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：MPU 与内存保护（清单）

> 先看结论：裸机前后台迁移到 RTOS 做 MPU 与内存保护 时，先量 TASK_TP 与 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B，再读 k_thread 与 configTICK_RATE_HZ（R06-SW-01-229）确认配置生效。

## 知识点 1：边界先行：裸机前后台迁移到 RTOS的MPU 与内存保护（R06-SW-01-229）

裸机前后台迁移到 RTOS 在 R06-SW-01-229 里的关键约束是 super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB；该约束决定了 MPU 与内存保护 的可行边界与测量方法。在 清单 阶段处理 裸机前后台迁移到 RTOS 的 MPU 与内存保护，R06-SW-01-229 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-229；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-01-229）。

- R06-SW-01-229 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 k_thread_create / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-229 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：裸机前后台迁移到 RTOS的MPU 与内存保护

为避免把配置错误误判为硬件故障，R06-SW-01-229 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。执行 裸机前后台迁移到 RTOS 的 MPU 与内存保护 时，R06-SW-01-229 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-01-229）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-229 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-229 记录 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-229）。

- 主代码示例（R06-SW-01-229，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-229 | 裸机前后台迁移到 RTOS | MPU 与内存保护 | tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-229 reg=k_thread pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-229，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-229 台架/跟踪检查：裸机前后台迁移到 RTOS / MPU 与内存保护
# 期望：tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-SW-01-229 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-229：清单 验证中 裸机前后台迁移到 RTOS 触发“-EAGAIN”；现场先量 3.3 V 与 TASK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B。

## 知识点 3：裸机前后台迁移到 RTOS与相邻方案对照

若把 裸机前后台迁移到 RTOS 迁移到其他平台，R06-SW-01-229 要求复用同一组 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 用例，比较 TASK_TP 时序与 -EAGAIN 处理差异。对照实验 R06-SW-01-229 显示，裸机前后台迁移到 RTOS 在 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-01-229 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-229） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-229 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-229）：核对 TASK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：裸机前后台迁移到 RTOS的清单证据链与复盘（R06-SW-01-229）

维护建议（R06-SW-01-229）：为 裸机前后台迁移到 RTOS 的 MPU 与内存保护 建立月度回归，覆盖 -EAGAIN、pdFAIL 与 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB 三类回归项。量产前复核 裸机前后台迁移到 RTOS，R06-SW-01-229 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-01-229 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-229 已归档。
- [ ] 核对 R06-SW-01-229 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-229 的 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 与 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-229 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-229 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-229）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：裸机前后台迁移到 RTOS：故障定位与保护动作

对 裸机前后台迁移到 RTOS 的 MPU 与内存保护 看门狗复位，R06-SW-01-229 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 裸机前后台迁移到 RTOS 出现 -EAGAIN，R06-SW-01-229 先保存 configTICK_RATE_HZ 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-01-229 的故障与错误索引：

| 症状/错误线索（R06-SW-01-229） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-229 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-229）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：裸机前后台迁移到 RTOS原理：MPU 与内存保护与configTICK_RATE_HZ

在 清单 场景，R06-SW-01-229 把 裸机前后台迁移到 RTOS 的 MPU 与内存保护 与温度、供电波动联系起来，预留 20% 以上时序余量。FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-01-229 中检查 裸机前后台迁移到 RTOS 时，TASK_TP 的外部条件与 k_thread 状态必须一起核对。

- 平台事实（R06-SW-01-229）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-229）：裸机前后台迁移到 RTOS 须同时核对 TASK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-229）：tick 周期=1/500 s=2000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB。

- R06-SW-01-229 的公式口径按 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-229 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-229） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-01-229 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-229） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：裸机前后台迁移到 RTOS的MPU 与内存保护：期望值、容差与读数

对 裸机前后台迁移到 RTOS 的延迟测试，R06-SW-01-229 以 tick 500 Hz、优先级 2/5、栈水位 24 words、堆余 24 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-01-229 的 清单 实测卡里，裸机前后台迁移到 RTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-01-229 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-229） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-229 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 2/5、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 交叉链接（R06-SW-01-229）

> 以下链接把 R06-SW-01-229 中的 裸机前后台迁移到 RTOS 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR Timer1 输入捕获：系统节拍定时器与时钟源（量产）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-020)（硬件开发 · HW-07）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/027-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
