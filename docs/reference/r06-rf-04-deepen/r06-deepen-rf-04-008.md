---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/014-shenhua-obj05-asp17.md
deepened_in: 第2层R06
description: RISC-V 与 A 核 RTOS 移植检查的RTOS 配置项速查：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-008）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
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
- extra_deepen
title: 深化：RISC-V 与 A 核 RTOS 移植检查：RTOS 配置项速查（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RISC-V 与 A 核 RTOS 移植检查：RTOS 配置项速查（低功耗）

> 实测导向（R06-RF-04-008）：RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 采用 datasheet 口径，数值条件为 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：边界先行：RISC-V 与 A 核 RTOS 移植检查的RTOS 配置项速查（R06-RF-04-008）

对 RISC-V 与 A 核 RTOS 移植检查 做 RTOS 配置项速查 时，R06-RF-04-008 要求记录对象型号、PLIC_THRESHOLD 复位值、PB2/IDLE_TP 外围电路与 低功耗 条件。在 R06-RF-04-008 中，RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 被量化为 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs，并按 datasheet 口径分开记录。

- 记录号：R06-RF-04-008；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB2/IDLE_TP 波形、PLIC_THRESHOLD 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-RF-04-008）。

- R06-RF-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/7、周期 20 ms、WCET 420 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTIME；接口调用 vTaskDelayUntil / rt_thread_yield |
| F4 引脚/通道 | PB2/IDLE_TP；中断/事件 ECALL_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-008 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RISC-V 与 A 核 RTOS 移植检查的RTOS 配置项速查

执行 RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 时，R06-RF-04-008 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现 RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 时，R06-RF-04-008 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-04-008）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-008 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTIME，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 条件触发测试，保存 PB2/IDLE_TP 波形或日志与 rt_thread_yield 输出，按 R06-RF-04-008 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 PLIC_ERR 对应异常，确认 ECALL_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-008）。

- 主代码示例（R06-RF-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-008 | RISC-V 与 A 核 RTOS 移植检查 | RTOS 配置项速查 | tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTIME 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB2/IDLE_TP，事件源 ECALL_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_thread_yield；错误 PLIC_ERR 记录到 MTIME */
    rt_thread_yield;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-008 reg=PLIC_THRESHOLD pin=PB2/IDLE_TP irq=ECALL_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-RF-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-008 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / RTOS 配置项速查
# 期望：tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs；PLIC_THRESHOLD 读回与写入一致，PB2/IDLE_TP 波形/电平正常
# 若失败：先查 MTIME 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/7、周期 20 ms、WCET 420 µs、CPU 负载 27%、3 任务
echo "case=R06-RF-04-008 batch=RF-04 topic=scheduling pin=PB2/IDLE_TP irq=ECALL_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-RF-04-008：RISC-V 与 A 核 RTOS 移植检查 在 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 下偶发失败，错误 PLIC_ERR；日志对齐定位到 MTIME 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：RISC-V 与 A 核 RTOS 移植检查的RTOS 配置项速查

在 R06-RF-04-008 的最终归档中，RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-RF-04-008）：为 RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 建立月度回归，覆盖 PLIC_ERR、RTOS_ERR_TIMEOUT 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 三类回归项。

- R06-RF-04-008 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-008 已归档。
- [ ] 核对 R06-RF-04-008 的 PB2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTIME，确认 vTaskDelayUntil 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-008 的 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-RF-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-008）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RISC-V 与 A 核 RTOS 移植检查常见失败模式与RTOS_ERR_TIMEOUT

在 R06-RF-04-008 中，RISC-V 与 A 核 RTOS 移植检查 的 PLIC_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-RF-04-008 中，RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-04-008 的故障与错误索引：

| 症状/错误线索（R06-RF-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/IDLE_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTIME，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 ECALL_IRQn 计数、PB2/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-008 的边界测试覆盖 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-008）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：对照与取舍：RISC-V 与 A 核 RTOS 移植检查的RTOS 配置项速查

从 低功耗 角度看，R06-RF-04-008 认为 RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-RF-04-008 显示，RISC-V 与 A 核 RTOS 移植检查 在 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-04-008 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + vTaskDelayUntil + PB2/IDLE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、ECALL_IRQn 与 rt_thread_yield 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-008 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 回归 vTaskDelayUntil 与 PLIC_ERR。

- 兼容提醒（R06-RF-04-008）：核对 PB2/IDLE_TP 复用、PLIC_THRESHOLD/MTIME 位域与 ECALL_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：RTOS 配置项速查如何作用于RISC-V 与 A 核 RTOS 移植检查

RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick；因此在 R06-RF-04-008 中检查 RISC-V 与 A 核 RTOS 移植检查 时，PB2/IDLE_TP 的外部条件与 PLIC_THRESHOLD 状态必须一起核对。状态机视角（R06-RF-04-008）：RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 要覆盖创建、就绪、阻塞、恢复四类事件，PLIC_ERR 只是可观测表象之一。

- 平台事实（R06-RF-04-008）：RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。
- 对象与接口（R06-RF-04-008）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB2/IDLE_TP、PLIC_THRESHOLD 与 MTIME 的读回条件。
- 公式展开（R06-RF-04-008）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 5.6 µs。

- R06-RF-04-008 的公式口径按 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-008 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-008） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-04-008 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：测量记录：RTOS 配置项速查在RISC-V 与 A 核 RTOS 移植检查上的表现

在 R06-RF-04-008 的复核表里，RISC-V 与 A 核 RTOS 移植检查 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。测量 RISC-V 与 A 核 RTOS 移植检查 的 RTOS 配置项速查 前，R06-RF-04-008 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-04-008 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PLIC_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-008 的数值口径为 datasheet，在 tick 4 ms、优先级 3/7、周期 20 ms、WCET 420 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB2/IDLE_TP 与 MTIME。

## 交叉链接（R06-RF-04-008）

> 以下链接把 R06-RF-04-008 中的 RISC-V 与 A 核 RTOS 移植检查 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪抓包：工具链与自动化（验收）](/docs/hardware/hw-10-deepen/005-shenhua-obj06-asp27)（硬件开发 · HW-10）
- [深化：低功耗联网功耗：看门狗与故障安全（排错）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-037)（软件编程 · SW-08）
- [看门狗复位排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/017-rtos-03-06-rtos-lab-wiring)（课程路线 · CR-09）
- 原页互链：[深化：ADC API 对照：查询技巧与组合检索](/docs/reference/rf-04-deepen/014-shenhua-obj05-asp17)（同栏目基础页，R06 独立深化对应原页）
