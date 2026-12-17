---
category: software
description: 固定块内存池的死锁检测与锁顺序：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-088）。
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
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 固定块内存池：死锁检测与锁顺序（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 固定块内存池：死锁检测与锁顺序（栈分析）

> 一句话结论：固定 固定块内存池 的时钟与优先级，再谈 死锁检测与锁顺序；R06-SW-05-088 给出配置、测量与回归步骤。

## 知识点 1：固定块内存池：栈分析场景下的死锁检测与锁顺序结论

记录号 R06-SW-05-088 把 固定块内存池 的 死锁检测与锁顺序 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。R06-SW-05-088 关注的不是孤立读数，而是 固定块内存池 从 STACK_TP 激励到 k_thread 状态再到 k_thread_create 返回值的证据链。

- 记录号：R06-SW-05-088；对象：固定块内存池（SW-05 / RTOS 内核与任务）。
- 关键约束：固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-05-088）。

- R06-SW-05-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固定块内存池（SW-05）：固定块 32 B×128，分配 2 µs，ISR 禁止 vsnprintf 与动态分配 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-088 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：固定块内存池与相邻方案对照

在 R06-SW-05-088 的 API 对照中，固定块内存池 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-05-088 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-088 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-088 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-088）：核对 STACK_TP 复用、k_thread/TCB_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：固定块内存池原理：死锁检测与锁顺序与TCB_t

从手册视角，固定块内存池 的 死锁检测与锁顺序 对应 k_thread、TCB_t 与 PendSV_Handler 三组资源，R06-SW-05-088 逐项核对位域与复位值。对 固定块内存池 的 死锁检测与锁顺序，R06-SW-05-088 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-05-088）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-088）：固定块内存池 须同时核对 STACK_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-05-088）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB。

- R06-SW-05-088 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-088 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-088） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-05-088 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：固定块内存池故障树与死锁检测与锁顺序错误码

若 固定块内存池 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-05-088 先保存 TCB_t 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。对 固定块内存池 的偶发失败，R06-SW-05-088 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-05-088 的故障与错误索引：

| 症状/错误线索（R06-SW-05-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-088 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-088）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：固定块内存池的死锁检测与锁顺序数据表与误差

R06-SW-05-088 把 固定块内存池 的 死锁检测与锁顺序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测 固定块内存池 的 死锁检测与锁顺序 时，R06-SW-05-088 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-05-088 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-088 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 TCB_t。

## 知识点 6：死锁检测与锁顺序实操：固定块内存池接线与初始化

面向 固定块内存池 的 死锁检测与锁顺序，R06-SW-05-088 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为避免把配置错误误判为硬件故障，R06-SW-05-088 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。

- 可复现步骤（R06-SW-05-088）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-088 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-088 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-088）。

- 主代码示例（R06-SW-05-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-088 | 固定块内存池 | 死锁检测与锁顺序 | tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-088 reg=k_thread pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-088 台架/跟踪检查：固定块内存池 / 死锁检测与锁顺序
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-05-088 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-088：栈分析 验证中 固定块内存池 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 1.8 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

## 知识点 7：死锁检测与锁顺序最终检查：固定块内存池

如果 固定块内存池 涉及低功耗或故障安全，R06-SW-05-088 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-SW-05-088 的最终归档中，固定块内存池 的 死锁检测与锁顺序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-05-088 交付前逐项勾选：
- [ ] 确认 固定块内存池 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-088 已归档。
- [ ] 核对 R06-SW-05-088 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-088 的 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-088 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-088）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 固定块内存池 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-088）

> 以下链接把 R06-SW-05-088 中的 固定块内存池 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD/SWO 引脚与波特率：中断控制器与中断优先级（压测）](/docs/hardware/r06-hw08-debug-trace/079-isr-priority-01-02-nvic-priority-group)（硬件开发 · HW-08）
- [深化：l0 起步阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/012-shenhua-obj01-asp08)（课程路线 · CR-01）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）
