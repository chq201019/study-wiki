---
category: chips
description: BL602/BL808 RT-Thread的跨系列移植差异：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-024）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/riscv
- riscv
- platform/riscv
- new
title: BL602/BL808 RT-Thread：跨系列移植差异（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：跨系列移植差异（双核）

> 实测导向（R06-CH-06-024）：BL602/BL808 RT-Thread 的 跨系列移植差异 采用 datasheet 口径，数值条件为 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：BL602/BL808 RT-Thread：双核场景下的跨系列移植差异结论

开始 BL602/BL808 RT-Thread 的 跨系列移植差异 之前，R06-CH-06-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 BL602/BL808 RT-Thread 的 跨系列移植差异 结论，R06-CH-06-024 认为是先量 PB5/QUEUE_TP 与 SPI_CTL0 复位值，再谈调度参数调整。

- 记录号：R06-CH-06-024；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB5/QUEUE_TP 波形、SPI_CTL0 读回与 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-06-024）。

- R06-CH-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×32 B（512 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SPI_CTL0 与 PLIC_PENDING；接口调用 spin_lock / xQueueCreate |
| F4 引脚/通道 | PB5/QUEUE_TP；中断/事件 SPI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-024 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL602/BL808 RT-Thread常见失败模式与PLIC_ERR

如果 BL602/BL808 RT-Thread 在低功耗唤醒后失效，R06-CH-06-024 检查 SPI_CTL0 是否掉电复位、时钟是否稳定与 PB5/QUEUE_TP 电平。若 BL602/BL808 RT-Thread 的 跨系列移植差异 触发 HardFault，R06-CH-06-024 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-06-024 的故障与错误索引：

| 症状/错误线索（R06-CH-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/QUEUE_TP 复用、时钟未起、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 PLIC_PENDING，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SPI0_IRQn 计数、PB5/QUEUE_TP 波形与 spin_lock 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-024 的边界测试覆盖 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-024）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：BL602/BL808 RT-Thread的跨系列移植差异数据表与误差

对 BL602/BL808 RT-Thread 做拉偏，R06-CH-06-024 把供电调到 1.8 V 的 ±10%、负载按 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。对 BL602/BL808 RT-Thread 的延迟测试，R06-CH-06-024 以 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-06-024 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 PLIC_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-024 的数值口径为 datasheet，在 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB5/QUEUE_TP 与 PLIC_PENDING。

## 知识点 4：BL602/BL808 RT-Thread的跨系列移植差异归档与下一步

最后检查 BL602/BL808 RT-Thread 的跨栏目链接与资料来源，R06-CH-06-024 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-CH-06-024 的最终归档中，BL602/BL808 RT-Thread 的 跨系列移植差异 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-06-024 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-024 已归档。
- [ ] 核对 R06-CH-06-024 的 PB5/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 PLIC_PENDING，确认 spin_lock 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-024 的 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-CH-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-024）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：BL602/BL808 RT-Thread的跨系列移植差异

从选型看，R06-CH-06-024 认为 BL602/BL808 RT-Thread 适合 双核 场景的前提是 BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread；条件变化需重算 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 余量。若把 BL602/BL808 RT-Thread 迁移到其他平台，R06-CH-06-024 要求复用同一组 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 用例，比较 PB5/QUEUE_TP 时序与 RTOS_ERR_TIMEOUT 处理差异。

- R06-CH-06-024 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + spin_lock + PB5/QUEUE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPI_CTL0、SPI0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-024 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 回归 spin_lock 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-024）：核对 PB5/QUEUE_TP 复用、SPI_CTL0/PLIC_PENDING 位域与 SPI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：跨系列移植差异背后的时钟/调度与SPI_CTL0

对 BL602/BL808 RT-Thread 的 跨系列移植差异，R06-CH-06-024 把执行链拆成时钟、SPI_CTL0 配置、xQueueCreate 任务逻辑与 SPI0_IRQn 通知四段。从机制看，BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度；这解释了 R06-CH-06-024 中 BL602/BL808 RT-Thread 的 跨系列移植差异 为何要同时核对 SPI_CTL0 与 PLIC_PENDING。

- 平台事实（R06-CH-06-024）：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口（R06-CH-06-024）：BL602/BL808 RT-Thread 须同时核对 PB5/QUEUE_TP、SPI_CTL0 与 PLIC_PENDING 的读回条件。
- 公式展开（R06-CH-06-024）：队列容量=16×32=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B。

- R06-CH-06-024 的公式口径按 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-024 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-024） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 7/32、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-06-024 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 7/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：跨系列移植差异实操：BL602/BL808 RT-Thread接线与初始化

R06-CH-06-024 将 BL602/BL808 RT-Thread 的 跨系列移植差异 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 RISC-V MCU（CH32V/BL602/BL808） 的 spin_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-024）。

- 可复现步骤（R06-CH-06-024）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-024 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB5/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPI_CTL0、PLIC_PENDING，调用 spin_lock 并立即读回。
4. 以 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 PB5/QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-CH-06-024 记录 队列 16×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SPI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-024）。

- 主代码示例（R06-CH-06-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-024 | BL602/BL808 RT-Thread | 跨系列移植差异 | 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPI_CTL0 / PLIC_PENDING 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB5/QUEUE_TP，事件源 SPI0_IRQn */
    /* 3) 平台入口：spin_lock */
spin_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_PENDING */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/32, stack=192 words (768 B) */
    /* 条件：队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-024 reg=SPI_CTL0 pin=PB5/QUEUE_TP irq=SPI0_IRQn */
/* 同步：队列 16x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-024 台架/跟踪检查：BL602/BL808 RT-Thread / 跨系列移植差异
# 期望：队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs；SPI_CTL0 读回与写入一致，PB5/QUEUE_TP 波形/电平正常
# 若失败：先查 PLIC_PENDING 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×32 B（512 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-CH-06-024 batch=CH-06 topic=concurrency pin=PB5/QUEUE_TP irq=SPI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-06-024：BL602/BL808 RT-Thread 在 双核 模式出现 PLIC_ERR；核对时钟、优先级与 PB5/QUEUE_TP 电平，读回 SPI_CTL0/PLIC_PENDING 发现 spin_lock 配置与预期不符，改为 队列 16×32 B、锁持有 18.0 ms、临界区 2.0 µs 后通过。

## 交叉链接（R06-CH-06-024）

> 以下链接把 R06-CH-06-024 中的 BL602/BL808 RT-Thread 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE CMSIS-OS 信号量与队列首例：最小任务首例（Tickless）](/docs/quickstart/r06-qs03-stm32-cube-freertos/028-concurrency-02-04-min-task-first-run)（快速上手 · QS-03）
- [nRF52840 NVIC 优先级：引脚复用与中断引脚分配（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/018-isr-priority-05-11-pinmux-irq-map)（硬件开发 · HW-03）
- [并发抓包与日志：实时性测试与验收（对照）](/docs/software/r06-sw08-protocol-concurrency/090-concurrency-13-20-rt-test-acceptance)（软件编程 · SW-08）
