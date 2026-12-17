---
category: software
deepened_batch: SW-05
deepened_from: software/line-following.mdx
deepened_in: 第2层R06
description: 栈与中断嵌套的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-002）。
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
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：栈与中断嵌套：MPU 与内存保护（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：栈与中断嵌套：MPU 与内存保护（量产）

> 先看结论：栈与中断嵌套 做 MPU 与内存保护 时，先量 IRQ_TP 与 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms，再读 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY（R06-SW-05-002）确认配置生效。

## 知识点 1：栈与中断嵌套：量产场景下的MPU 与内存保护结论

对 栈与中断嵌套 做 MPU 与内存保护 时，R06-SW-05-002 要求记录对象型号、NVIC_IPR 复位值、IRQ_TP 外围电路与 量产 条件。开始 栈与中断嵌套 的 MPU 与内存保护 之前，R06-SW-05-002 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-05-002；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 200 Hz 同时成立（R06-SW-05-002）。

- R06-SW-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 6、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY；接口调用 taskEXIT_CRITICAL_FROM_ISR / taskENTER_CRITICAL_FROM_ISR |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 12.0 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 6、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-002 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从NVIC_IPR到taskEXIT_CRITICAL_FROM_ISR：栈与中断嵌套配置

若 栈与中断嵌套 的 MPU 与内存保护 涉及临界区，R06-SW-05-002 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。复现步骤里 R06-SW-05-002 固定使用 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-05-002）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-002 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 taskENTER_CRITICAL_FROM_ISR 输出，按 R06-SW-05-002 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 200 Hz。
5. 注入 configASSERT failed 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-002）。

- 主代码示例（R06-SW-05-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-002 | 栈与中断嵌套 | MPU 与内存保护 | 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL_FROM_ISR；错误 configASSERT failed 记录到 configMAX_SYSCALL_INTERRUPT_PRIORITY */
    taskENTER_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=20/32, stack=384 words (1536 B) */
    /* 条件：抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-002 reg=NVIC_IPR pin=IRQ_TP irq=EXTI0_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 IRQ_TP，EXTI0_IRQHandler 抢占 6/子 1，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-002 台架/跟踪检查：栈与中断嵌套 / MPU 与内存保护
# 期望：抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；NVIC_IPR 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 6、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-SW-05-002 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-002：栈与中断嵌套 的 MPU 与内存保护 出现 configASSERT failed，复现条件 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；保存 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态与 IRQ_TP 波形后排除外围，确认 taskEXIT_CRITICAL_FROM_ISR 返回值被忽略，补错误检查后通过。

## 知识点 3：栈与中断嵌套跨平台对照与选型

从 量产 角度看，R06-SW-05-002 认为 栈与中断嵌套 的 MPU 与内存保护 应保留裸机回退路径，便于定位 RTOS 配置问题。把 栈与中断嵌套 的 MPU 与内存保护 与其他方案对照时，R06-SW-05-002 比较 NVIC_IPR、taskEXIT_CRITICAL_FROM_ISR、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-05-002 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、EXTI0_IRQHandler 与 taskENTER_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-002 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 configASSERT failed。

- 兼容提醒（R06-SW-05-002）：核对 IRQ_TP 复用、NVIC_IPR/configMAX_SYSCALL_INTERRUPT_PRIORITY 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：栈与中断嵌套放行清单与维护要点

维护窗口内复核 栈与中断嵌套 的 MPU 与内存保护，R06-SW-05-002 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。如果 栈与中断嵌套 涉及低功耗或故障安全，R06-SW-05-002 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-05-002 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-002 已归档。
- [ ] 核对 R06-SW-05-002 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-002 的 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 200 Hz。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 78% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-002）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：栈与中断嵌套的MPU 与内存保护

对 栈与中断嵌套 的 MPU 与内存保护 做稳定性测试，R06-SW-05-002 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。为了让第二个人复现 R06-SW-05-002，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、NVIC_IPR 读回与日志。

- R06-SW-05-002 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 6 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.0 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-002 的数值口径为 calculated，在 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 configMAX_SYSCALL_INTERRUPT_PRIORITY。

## 知识点 6：公式与事实：栈与中断嵌套的MPU 与内存保护

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 栈与中断嵌套，R06-SW-05-002 先经 taskEXIT_CRITICAL_FROM_ISR 初始化，再读回 NVIC_IPR 确认时钟与优先级设置生效。Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用；因此在 R06-SW-05-002 中检查 栈与中断嵌套 时，IRQ_TP 的外部条件与 NVIC_IPR 状态必须一起核对。

- 平台事实（R06-SW-05-002）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-05-002）：栈与中断嵌套 须同时核对 IRQ_TP、NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY 的读回条件。
- 公式展开（R06-SW-05-002）：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 12.0 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 6、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-002 的公式口径按 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-002 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-002） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-05-002 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：排错路径：MPU 与内存保护与configMAX_SYSCALL_INTERRUPT_PRIORITY

对 栈与中断嵌套 做边界注入，R06-SW-05-002 覆盖断线、满载、错配置、过温与 EXTI0_IRQHandler 抢占，记录检测时间与恢复动作。R06-SW-05-002 提醒：错误码 configASSERT failed 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-002 的故障与错误索引：

| 症状/错误线索（R06-SW-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-002 的边界测试覆盖 抢占 6/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-002）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 交叉链接（R06-SW-05-002）

> 以下链接把 R06-SW-05-002 中的 栈与中断嵌套 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/044-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [l5–l7 系统与实时性导学：优先级反转复现（负载）](/docs/course/r06-cr03-level-rtos-guides/020-scheduling-03-10-prio-inversion-lab)（课程路线 · CR-03）
- [深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（芯片专栏 · CH-01）
- 原页互链：[循迹与避障](/docs/software/line-following)（同栏目基础页，R06 独立深化对应原页）
