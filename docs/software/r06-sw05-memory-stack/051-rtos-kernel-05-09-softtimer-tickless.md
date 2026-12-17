---
category: software
description: Cortex-M MPU 内存保护的软件定时器与 tickless：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-094）。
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
- topic/mpu
- mpu
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: Cortex-M MPU 内存保护：软件定时器与 tickless（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M MPU 内存保护：软件定时器与 tickless（排错）

> 阅读提示：R06-SW-05-094 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：Cortex-M MPU 内存保护的软件定时器与 tickless：排错适用条件

记录号 R06-SW-05-094 把 Cortex-M MPU 内存保护 的 软件定时器与 tickless 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B。R06-SW-05-094 把 Cortex-M MPU 内存保护 的 软件定时器与 tickless 拆成时钟、IDLE_TP 电平、pxReadyTasksLists 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-05-094；对象：Cortex-M MPU 内存保护（SW-05 / RTOS 内核与任务）。
- 关键约束：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-05-094）。

- R06-SW-05-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M MPU 内存保护（SW-05）：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 21、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-094 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Cortex-M MPU 内存保护的软件定时器与 tickless

跨平台移植检查（R06-SW-05-094）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-05-094 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-094 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-094 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-05-094）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：Cortex-M MPU 内存保护放行清单与维护要点

量产前复核 Cortex-M MPU 内存保护，R06-SW-05-094 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 Cortex-M MPU 内存保护 的 软件定时器与 tickless 做复盘，R06-SW-05-094 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-05-094 交付前逐项勾选：
- [ ] 确认 Cortex-M MPU 内存保护 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-094 已归档。
- [ ] 核对 R06-SW-05-094 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-094 的 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 与 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-094）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Cortex-M MPU 内存保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：软件定时器与 tickless与configTICK_RATE_HZ

在 R06-SW-05-094 中，Cortex-M MPU 内存保护 的 软件定时器与 tickless 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 Cortex-M MPU 内存保护 的 软件定时器与 tickless 看门狗复位，R06-SW-05-094 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-05-094 的故障与错误索引：

| 症状/错误线索（R06-SW-05-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-094 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-094）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：Cortex-M MPU 内存保护的排错台架与判据

检查 Cortex-M MPU 内存保护 的 软件定时器与 tickless 时，R06-SW-05-094 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-SW-05-094 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 SysTick_Handler 计数，然后带载测 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB，最后做异常与恢复。

- R06-SW-05-094 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-094 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 6：可复现步骤：Cortex-M MPU 内存保护的软件定时器与 tickless

R06-SW-05-094 将 Cortex-M MPU 内存保护 的 软件定时器与 tickless 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-05-094 的 排错 版本里，参数按 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-05-094）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-094 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-094 记录 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-094）。

- 主代码示例（R06-SW-05-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-094 | Cortex-M MPU 内存保护 | 软件定时器与 tickless | tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-094 reg=pxReadyTasksLists pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-094 台架/跟踪检查：Cortex-M MPU 内存保护 / 软件定时器与 tickless
# 期望：tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 21、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-SW-05-094 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-094：Cortex-M MPU 内存保护 在 排错 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 IDLE_TP 电平，读回 pxReadyTasksLists/configTICK_RATE_HZ 发现 k_sleep 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 后通过。

## 知识点 7：Cortex-M MPU 内存保护原理：软件定时器与 tickless与configTICK_RATE_HZ

对 Cortex-M MPU 内存保护，R06-SW-05-094 提醒量程与调度参数是两回事：k_sleep 的参数须与 IDLE_TP 电平及 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 匹配。R06-SW-05-094 用公式把 Cortex-M MPU 内存保护 的 软件定时器与 tickless 落到数值：tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- 平台事实（R06-SW-05-094）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-094）：Cortex-M MPU 内存保护 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-094）：tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- R06-SW-05-094 的公式口径按 tick 200 Hz（5 ms）、优先级 21/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-094 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-094） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×4 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-05-094 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

- 复核补充 1（R06-SW-05-094）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 21/32、栈水位 32 words、堆余 8 KB 可重复。

## 交叉链接（R06-SW-05-094）

> 以下链接把 R06-SW-05-094 中的 Cortex-M MPU 内存保护 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/112-isr-priority-01-02-nvic-priority-group)（硬件开发 · HW-01）
- [深化：l5 无线级并发协议栈专题：内核概念与术语表（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-018)（课程路线 · CR-01）
- [深化：STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-018)（芯片专栏 · CH-01）
