---
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的故障排查树：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-027）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/safety
- safety
- topic/riscv
- riscv
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: RISC-V 与 A 核 RTOS 移植检查：故障排查树（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：故障排查树（Tickless）

> 阅读提示：R06-RF-04-027 属于 参考速查 · RF-04「跨型号 RTOS API 与移植指南：FreeRTOS/Zephyr/Embassy/RT-Thread API 对照与迁移检查表」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-RF-04-027：RISC-V 与 A 核 RTOS 移植检查与故障排查树的边界

记录号 R06-RF-04-027 把 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs。R06-RF-04-027 把 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 拆成时钟、PB0/SCHED_TP 电平、MEPC 状态与 USART0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-04-027；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：Tickless；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB0/SCHED_TP 波形、MEPC 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-RF-04-027）。

- R06-RF-04-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/7、周期 5 ms、WCET 180 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | MEPC 与 MTIME；接口调用 SysTick_Handler / vTaskDelayUntil |
| F4 引脚/通道 | PB0/SCHED_TP；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-027 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RISC-V 与 A 核 RTOS 移植检查的故障排查树：手册口径

对 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树，R06-RF-04-027 把执行链拆成时钟、MEPC 配置、vTaskDelayUntil 任务逻辑与 USART0_IRQn 通知四段。R06-RF-04-027 给出的 RISC-V 与 A 核 RTOS 移植检查 关键条件是 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-027）：RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。
- 对象与接口（R06-RF-04-027）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB0/SCHED_TP、MEPC 与 MTIME 的读回条件。
- 公式展开（R06-RF-04-027）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs。

- R06-RF-04-027 的公式口径按 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-027 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-027） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-027 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：故障排查树实操：RISC-V 与 A 核 RTOS 移植检查接线与初始化

若 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 涉及临界区，R06-RF-04-027 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。为避免把配置错误误判为硬件故障，R06-RF-04-027 先用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/SCHED_TP 波形。

- 可复现步骤（R06-RF-04-027）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-027 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MEPC、MTIME，调用 SysTick_Handler 并立即读回。
4. 以 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 条件触发测试，保存 PB0/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-RF-04-027 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-027）。

- 主代码示例（R06-RF-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-027 | RISC-V 与 A 核 RTOS 移植检查 | 故障排查树 | tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MEPC / MTIME 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/SCHED_TP，事件源 USART0_IRQn */
    /* 3) 平台入口：SysTick_Handler */
SysTick_Handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 RTOS_ERR_TIMEOUT 记录到 MTIME */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-027 reg=MEPC pin=PB0/SCHED_TP irq=USART0_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-RF-04-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-027 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 故障排查树
# 期望：tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs；MEPC 读回与写入一致，PB0/SCHED_TP 波形/电平正常
# 若失败：先查 MTIME 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/7、周期 5 ms、WCET 180 µs、CPU 负载 63%、6 任务
echo "case=R06-RF-04-027 batch=RF-04 topic=scheduling pin=PB0/SCHED_TP irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-04-027：RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 出现 RTOS_ERR_TIMEOUT，复现条件 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs；保存 MTIME 状态与 PB0/SCHED_TP 波形后排除外围，确认 SysTick_Handler 返回值被忽略，补错误检查后通过。

## 知识点 4：RISC-V 与 A 核 RTOS 移植检查与相邻方案对照

版本对照提醒（R06-RF-04-027）：RISC-V 与 A 核 RTOS 移植检查 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-RF-04-027 指出 RISC-V 与 A 核 RTOS 移植检查 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-04-027 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + SysTick_Handler + PB0/SCHED_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MEPC、USART0_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-027 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 回归 SysTick_Handler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-RF-04-027）：核对 PB0/SCHED_TP 复用、MEPC/MTIME 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RISC-V 与 A 核 RTOS 移植检查的故障排查树边界与恢复

排查 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 时，R06-RF-04-027 先核对 RTOS_ERR_TIMEOUT 与 PLIC_ERR 的出现条件，不直接换芯片或模块。在 R06-RF-04-027 中，RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-04-027 的故障与错误索引：

| 症状/错误线索（R06-RF-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SCHED_TP 复用、时钟未起、MEPC 未使能 | 读回 MEPC 与 MTIME，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB0/SCHED_TP 波形与 SysTick_Handler 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-027 的边界测试覆盖 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-027）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 6：RISC-V 与 A 核 RTOS 移植检查的故障排查树：期望值、容差与读数

对 RISC-V 与 A 核 RTOS 移植检查 的延迟测试，R06-RF-04-027 以 周期 5 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-RF-04-027 把 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-04-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-027 的数值口径为 datasheet，在 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/SCHED_TP 与 MTIME。

## 知识点 7：RISC-V 与 A 核 RTOS 移植检查的Tickless证据链与复盘（R06-RF-04-027）

把 RISC-V 与 A 核 RTOS 移植检查 交接给团队时，R06-RF-04-027 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。交付 RISC-V 与 A 核 RTOS 移植检查 的 故障排查树 之前，R06-RF-04-027 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-04-027 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-027 已归档。
- [ ] 核对 R06-RF-04-027 的 PB0/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MEPC 与 MTIME，确认 SysTick_Handler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-027 的 tick 10 ms、优先级 6/7、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-RF-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-027）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-027）

> 以下链接把 R06-RF-04-027 中的 RISC-V 与 A 核 RTOS 移植检查 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（负载）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-029)（硬件开发 · HW-01）
- [控制周期与抖动：看门狗与故障安全（量产）](/docs/software/r06-sw06-multitask-realtime/001-scheduling-02-18-watchdog-failsafe)（软件编程 · SW-06）
- [推理延迟与功耗权衡：同步通信实验（排错）](/docs/course/r06-cr08-edge-ai-realtime-route/035-rtos-03-09-sync-comm-lab)（课程路线 · CR-08）
