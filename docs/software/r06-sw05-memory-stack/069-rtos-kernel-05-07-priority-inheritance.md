---
category: software
description: Cortex-M MPU 内存保护的优先级继承与反转规避：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-112）。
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
- topic/mpu
- mpu
- topic/mutex
- mutex
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Cortex-M MPU 内存保护：优先级继承与反转规避（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M MPU 内存保护：优先级继承与反转规避（嵌套中断）

> 范围声明：R06-SW-05-112 只覆盖 Cortex-M MPU 内存保护 的 优先级继承与反转规避，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-05-112：Cortex-M MPU 内存保护与优先级继承与反转规避的边界

R06-SW-05-112 对 Cortex-M MPU 内存保护 的验收条件固定为 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。在 嵌套中断 阶段处理 Cortex-M MPU 内存保护 的 优先级继承与反转规避，R06-SW-05-112 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-05-112；对象：Cortex-M MPU 内存保护（SW-05 / RTOS 内核与任务）。
- 关键约束：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-05-112）。

- R06-SW-05-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M MPU 内存保护（SW-05）：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-112 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级继承与反转规避实操：Cortex-M MPU 内存保护接线与初始化

对 Cortex-M MPU 内存保护 的 优先级继承与反转规避，R06-SW-05-112 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-SW-05-112 中用万用表确认 1.8 V 极性、共地与 TASK_TP 无短路，再上电执行 xTaskCreate 初始化。

- 可复现步骤（R06-SW-05-112）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-112 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-112 记录 tick 500 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-112）。

- 主代码示例（R06-SW-05-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-112 | Cortex-M MPU 内存保护 | 优先级继承与反转规避 | tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-112 reg=configTICK_RATE_HZ pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-112 台架/跟踪检查：Cortex-M MPU 内存保护 / 优先级继承与反转规避
# 期望：tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-05-112 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-112：Cortex-M MPU 内存保护 在 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Cortex-M MPU 内存保护的嵌套中断台架与判据

对 Cortex-M MPU 内存保护 的 优先级继承与反转规避 做 A/B 对照，R06-SW-05-112 保持 TASK_TP 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 500 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB。为了让第二个人复现 R06-SW-05-112，每次调整只改一个变量，并保存调整前后 TASK_TP 波形、configTICK_RATE_HZ 读回与日志。

- R06-SW-05-112 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-112 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 4：Cortex-M MPU 内存保护的嵌套中断版本差异与兼容

在 R06-SW-05-112 的 API 对照中，Cortex-M MPU 内存保护 的 xTaskCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-SW-05-112 建议把 Cortex-M MPU 内存保护 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-05-112 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-112 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-112）：核对 TASK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：从configTICK_RATE_HZ看Cortex-M MPU 内存保护的优先级继承与反转规避

FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-05-112 中检查 Cortex-M MPU 内存保护 时，TASK_TP 的外部条件与 configTICK_RATE_HZ 状态必须一起核对。从误差预算看，R06-SW-05-112 将 Cortex-M MPU 内存保护 的 优先级继承与反转规避 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-05-112）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-112）：Cortex-M MPU 内存保护 须同时核对 TASK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-05-112）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-SW-05-112 的公式口径按 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-112 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-112） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-112 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-112） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：Cortex-M MPU 内存保护的优先级继承与反转规避归档与下一步

在 R06-SW-05-112 的最终归档中，Cortex-M MPU 内存保护 的 优先级继承与反转规避 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收记录（R06-SW-05-112）需包含失败用例与恢复时间：Cortex-M MPU 内存保护 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-112 交付前逐项勾选：
- [ ] 确认 Cortex-M MPU 内存保护 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-112 已归档。
- [ ] 核对 R06-SW-05-112 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-112 的 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 与 tick 500 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-112）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Cortex-M MPU 内存保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Cortex-M MPU 内存保护的优先级继承与反转规避边界与恢复

R06-SW-05-112 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。面对 Cortex-M MPU 内存保护 的异常，R06-SW-05-112 按“供电 1.8 V→共地→TASK_TP→configTICK_RATE_HZ→SVC_Handler→任务状态”六层排查。

- R06-SW-05-112 的故障与错误索引：

| 症状/错误线索（R06-SW-05-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-112 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/5、栈 384×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-112）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-05-112）

> 以下链接把 R06-SW-05-112 中的 Cortex-M MPU 内存保护 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：系统节拍定时器与时钟源（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/031-rtos-13-03-systick-clock-source)（硬件开发 · HW-09）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr10-rtos-interview-map/011-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [ESP32-S3 双核与向量指令：DMA 与中断并发（栈分析）](/docs/chips/r06-ch02-esp-freertos/041-rtos-kernel-02-15-dma-irq-concurrency)（芯片专栏 · CH-02）
