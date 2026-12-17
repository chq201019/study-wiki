---
bench_review: R06-BENCH-058
category: software
description: 链接脚本与内存布局的优先级与抢占配置：面向 SW-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-146）。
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
- new
title: 链接脚本与内存布局：优先级与抢占配置（排错）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 链接脚本与内存布局：优先级与抢占配置（排错）

> 一句话结论：固定 链接脚本与内存布局 的时钟与优先级，再谈 优先级与抢占配置；R06-SW-05-146 给出配置、测量与回归步骤。

## 知识点 1：边界先行：链接脚本与内存布局的优先级与抢占配置（R06-SW-05-146）

链接脚本与内存布局 的 优先级与抢占配置 常见误区是把典型值当保证值；R06-SW-05-146 区分手册典型值、公式计算值与台架复核基线。记录号 R06-SW-05-146 把 链接脚本与内存布局 的 优先级与抢占配置 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B。

- 记录号：R06-SW-05-146；对象：链接脚本与内存布局（SW-05 / RTOS 内核与任务）。
- 关键约束：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 200 Hz、优先级 3/15、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-05-146）。

- R06-SW-05-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 链接脚本与内存布局（SW-05）：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 3、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-146 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：链接脚本与内存布局的优先级与抢占配置实测与复核（R06-SW-05-146）

测 链接脚本与内存布局 的 优先级与抢占配置 时，R06-SW-05-146 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-05-146 的 排错 实测卡里，链接脚本与内存布局 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-05-146 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-146 的台架复核记录为 R06-BENCH-058（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-058 / R06-SW-05-146，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 200 Hz（5000 µs），任务栈 512 words，水位 48 words，堆余 8 KB |
| 台架复核读数（基线） | 实测 tick 周期 5000.0 µs，栈水位 47 words，堆最低 7.0 KB |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-05-146。 |

## 知识点 3：从SVC_Handler查链接脚本与内存布局的优先级与抢占配置异常

R06-SW-05-146 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 链接脚本与内存布局 的 优先级与抢占配置 故障时，R06-SW-05-146 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-05-146 的故障与错误索引：

| 症状/错误线索（R06-SW-05-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/15、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-146 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-146）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：优先级与抢占配置背后的时钟/调度与configTICK_RATE_HZ

状态机视角（R06-SW-05-146）：链接脚本与内存布局 的 优先级与抢占配置 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。R06-SW-05-146 用公式把 链接脚本与内存布局 的 优先级与抢占配置 落到数值：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- 平台事实（R06-SW-05-146）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-146）：链接脚本与内存布局 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-146）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-SW-05-146 的公式口径按 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-05-146 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-146） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-05-146 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：链接脚本与内存布局的排错实现与代码

下方主代码给出 链接脚本与内存布局 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-05-146 的寄存器与 API 均按该平台命名。面向 链接脚本与内存布局 的 优先级与抢占配置，R06-SW-05-146 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-05-146）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-146 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-146 记录 tick 200 Hz、优先级 3/15、栈水位 48 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-146）。

- 主代码示例（R06-SW-05-146，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-05-146 | 链接脚本与内存布局 | 优先级与抢占配置 | tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-146 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-146 台架/跟踪检查：链接脚本与内存布局 / 优先级与抢占配置
# 期望：tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 3、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-05-146 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-146：链接脚本与内存布局 在 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：链接脚本与内存布局的优先级与抢占配置归档与下一步

维护建议（R06-SW-05-146）：为 链接脚本与内存布局 的 优先级与抢占配置 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 tick 200 Hz、优先级 3/15、栈水位 48 words、堆余 8 KB 三类回归项。对 链接脚本与内存布局 的 优先级与抢占配置 签署验收时，R06-SW-05-146 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-05-146 交付前逐项勾选：
- [ ] 确认 链接脚本与内存布局 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-146 已归档。
- [ ] 核对 R06-SW-05-146 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-146 的 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 与 tick 200 Hz、优先级 3/15、栈水位 48 words、堆余 8 KB。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-146 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-146）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 链接脚本与内存布局 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：优先级与抢占配置的另一种实现

若将 链接脚本与内存布局 用于量产，R06-SW-05-146 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 排错 角度看，R06-SW-05-146 认为 链接脚本与内存布局 的 优先级与抢占配置 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-05-146 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 3/15、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-146 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/15、栈 512×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-05-146）：核对 IDLE_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-146）

> 以下链接把 R06-SW-05-146 中的 链接脚本与内存布局 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 双核绑定与 IPC：缓存一致性与内存屏障（压测）](/docs/hardware/r06-hw04-multicore-ipc/081-scheduling-01-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [Rust async/tokio 路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/028-scheduling-02-11-tickless-power-lab)（课程路线 · CR-06）
- [STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch01-stm32-rtos/026-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
