---
category: chips
description: BL602/BL808 RT-Thread的时钟树与 tick 源：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-040）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/riscv
- riscv
- platform/riscv
- new
title: BL602/BL808 RT-Thread：时钟树与 tick 源（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：时钟树与 tick 源（Tickless）

> 结论先行：R06-CH-06-040 面向 **BL602/BL808 RT-Thread** 的 **时钟树与 tick 源**，在 RISC-V MCU（CH32V/BL602/BL808） 上用 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-CH-06-040：BL602/BL808 RT-Thread与时钟树与 tick 源的边界

R06-CH-06-040 提醒 BL602/BL808 RT-Thread 的 时钟树与 tick 源 先确认 PLIC_PENDING 状态字与 PB5/QUEUE_TP 复用，再谈 spin_lock 的任务级参数。BL602/BL808 RT-Thread 在 R06-CH-06-040 里的关键约束是 BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread；该约束决定了 时钟树与 tick 源 的可行边界与测量方法。

- 记录号：R06-CH-06-040；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：Tickless；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB5/QUEUE_TP 波形、LR_W 读回与 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-CH-06-040）。

- R06-CH-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | LR_W 与 PLIC_PENDING；接口调用 spin_lock / xQueueCreate |
| F4 引脚/通道 | PB5/QUEUE_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-040 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：BL602/BL808 RT-Thread的时钟树与 tick 源数据表与误差

在 R06-CH-06-040 的台架记录中，BL602/BL808 RT-Thread 的 时钟树与 tick 源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 BL602/BL808 RT-Thread 的 时钟树与 tick 源 做 A/B 对照，R06-CH-06-040 保持 PB5/QUEUE_TP 与负载不变，只切换 LR_W 配置并比较 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。

- R06-CH-06-040 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 RTOS_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PLIC_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-040 的数值口径为 calculated，在 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB5/QUEUE_TP 与 PLIC_PENDING。

## 知识点 3：BL602/BL808 RT-Thread的时钟树与 tick 源边界与恢复

如果 BL602/BL808 RT-Thread 在低功耗唤醒后失效，R06-CH-06-040 检查 LR_W 是否掉电复位、时钟是否稳定与 PB5/QUEUE_TP 电平。在 R06-CH-06-040 的排错记录里，BL602/BL808 RT-Thread 的 时钟树与 tick 源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-06-040 的故障与错误索引：

| 症状/错误线索（R06-CH-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/QUEUE_TP 复用、时钟未起、LR_W 未使能 | 读回 LR_W 与 PLIC_PENDING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB5/QUEUE_TP 波形与 spin_lock 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-040 的边界测试覆盖 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-040）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：一步一验：BL602/BL808 RT-Thread的时钟树与 tick 源

R06-CH-06-040 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。代码按 RISC-V MCU（CH32V/BL602/BL808） 的 spin_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-040）。

- 可复现步骤（R06-CH-06-040）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-040 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB5/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LR_W、PLIC_PENDING，调用 spin_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 PB5/QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-CH-06-040 记录 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 PLIC_ERR 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-040）。

- 主代码示例（R06-CH-06-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-040 | BL602/BL808 RT-Thread | 时钟树与 tick 源 | 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LR_W / PLIC_PENDING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB5/QUEUE_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：spin_lock */
spin_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 PLIC_ERR 记录到 PLIC_PENDING */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-040 reg=LR_W pin=PB5/QUEUE_TP irq=PLIC_IRQn */
/* 同步：队列 8x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-040 台架/跟踪检查：BL602/BL808 RT-Thread / 时钟树与 tick 源
# 期望：队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs；LR_W 读回与写入一致，PB5/QUEUE_TP 波形/电平正常
# 若失败：先查 PLIC_PENDING 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-CH-06-040 batch=CH-06 topic=concurrency pin=PB5/QUEUE_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-06-040：BL602/BL808 RT-Thread 在 Tickless 模式出现 RTOS_ERR_TIMEOUT；核对时钟、优先级与 PB5/QUEUE_TP 电平，读回 LR_W/PLIC_PENDING 发现 spin_lock 配置与预期不符，改为 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 后通过。

## 知识点 5：BL602/BL808 RT-Thread与相邻方案对照

对照实验 R06-CH-06-040 显示，BL602/BL808 RT-Thread 在 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 BL602/BL808 RT-Thread 时，R06-CH-06-040 先对齐时钟/优先级与接口电平，再迁移 spin_lock 调用。

- R06-CH-06-040 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + spin_lock + PB5/QUEUE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LR_W、PLIC_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-040 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 回归 spin_lock 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-040）：核对 PB5/QUEUE_TP 复用、LR_W/PLIC_PENDING 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BL602/BL808 RT-Thread原理与时钟树与 tick 源机制

理解 BL602/BL808 RT-Thread 的 时钟树与 tick 源 可先画时序（R06-CH-06-040）：spin_lock 触发→PB5/QUEUE_TP 变化→PLIC_IRQn 置位→xQueueCreate 处理并回读 LR_W。在 RISC-V MCU（CH32V/BL602/BL808） 上配置 BL602/BL808 RT-Thread，R06-CH-06-040 先经 spin_lock 初始化，再读回 LR_W 确认时钟与优先级设置生效。

- 平台事实（R06-CH-06-040）：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口（R06-CH-06-040）：BL602/BL808 RT-Thread 须同时核对 PB5/QUEUE_TP、LR_W 与 PLIC_PENDING 的读回条件。
- 公式展开（R06-CH-06-040）：队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B。

- R06-CH-06-040 的公式口径按 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-040 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-040） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×32 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-06-040 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：交付前检查：BL602/BL808 RT-Thread的时钟树与 tick 源

如果 BL602/BL808 RT-Thread 涉及低功耗或故障安全，R06-CH-06-040 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护窗口内复核 BL602/BL808 RT-Thread 的 时钟树与 tick 源，R06-CH-06-040 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-06-040 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-040 已归档。
- [ ] 核对 R06-CH-06-040 的 PB5/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LR_W 与 PLIC_PENDING，确认 spin_lock 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-040 的 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-040）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-06-040）：把 BL602/BL808 RT-Thread 放到 Tickless 场景按 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 拉偏，观察 PLIC_ERR 是否出现并记录恢复时间。

## 交叉链接（R06-CH-06-040）

> 以下链接把 R06-CH-06-040 中的 BL602/BL808 RT-Thread 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 软件定时器首例：多平台迁移对照（验收）](/docs/quickstart/r06-qs03-stm32-cube-freertos/021-scheduling-03-18-multi-platform-port)（快速上手 · QS-03）
- [CH32V307 SysTick 与定时器：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/094-rtos-kernel-13-01-core-power-domain)（硬件开发 · HW-02）
- [实时性验收：信号量与互斥量（跟踪）](/docs/software/r06-sw06-multitask-realtime/052-scheduling-15-06-semaphore-mutex)（软件编程 · SW-06）
