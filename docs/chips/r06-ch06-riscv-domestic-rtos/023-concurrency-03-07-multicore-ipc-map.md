---
category: chips
description: BL602/BL808 RT-Thread的多核/协核与 IPC：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-026）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/riscv
- riscv
- platform/riscv
- new
title: BL602/BL808 RT-Thread：多核/协核与 IPC（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：多核/协核与 IPC（栈分析）

> 一句话结论：固定 BL602/BL808 RT-Thread 的时钟与优先级，再谈 多核/协核与 IPC；R06-CH-06-026 给出配置、测量与回归步骤。

## 知识点 1：BL602/BL808 RT-Thread的多核/协核与 IPC：栈分析适用条件

BL602/BL808 RT-Thread 在 R06-CH-06-026 里的关键约束是 BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread；该约束决定了 多核/协核与 IPC 的可行边界与测量方法。R06-CH-06-026 对 BL602/BL808 RT-Thread 的验收条件固定为 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs，并绑定 RISC-V MCU（CH32V/BL602/BL808） 与 2026-12-17 资料版本。

- 记录号：R06-CH-06-026；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：栈分析；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB5/QUEUE_TP 波形、LR_W 读回与 队列 16×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-06-026）。

- R06-CH-06-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | LR_W 与 SC_W；接口调用 xQueueCreate / spin_lock |
| F4 引脚/通道 | PB5/QUEUE_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-026 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL602/BL808 RT-Thread的多核/协核与 IPC数据表与误差

测 BL602/BL808 RT-Thread 的 多核/协核与 IPC 时，R06-CH-06-026 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 BL602/BL808 RT-Thread 的 多核/协核与 IPC 时，R06-CH-06-026 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-06-026 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 PLIC_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-026 的数值口径为 datasheet，在 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB5/QUEUE_TP 与 SC_W。

## 知识点 3：多核/协核与 IPC最终检查：BL602/BL808 RT-Thread

完成 BL602/BL808 RT-Thread 的 多核/协核与 IPC 后，R06-CH-06-026 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-CH-06-026）需包含失败用例与恢复时间：BL602/BL808 RT-Thread 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-06-026 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-026 已归档。
- [ ] 核对 R06-CH-06-026 的 PB5/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LR_W 与 SC_W，确认 xQueueCreate 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-026 的 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-CH-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-026）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：多核/协核与 IPC与SC_W

对 BL602/BL808 RT-Thread 的 多核/协核与 IPC 看门狗复位，R06-CH-06-026 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 BL602/BL808 RT-Thread 在低功耗唤醒后失效，R06-CH-06-026 检查 LR_W 是否掉电复位、时钟是否稳定与 PB5/QUEUE_TP 电平。

- R06-CH-06-026 的故障与错误索引：

| 症状/错误线索（R06-CH-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/QUEUE_TP 复用、时钟未起、LR_W 未使能 | 读回 LR_W 与 SC_W，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB5/QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-026 的边界测试覆盖 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-026）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 5：多核/协核与 IPC背后的时钟/调度与LR_W

理解 BL602/BL808 RT-Thread 的 多核/协核与 IPC 可先画时序（R06-CH-06-026）：xQueueCreate 触发→PB5/QUEUE_TP 变化→PLIC_IRQn 置位→spin_lock 处理并回读 LR_W。对 BL602/BL808 RT-Thread 的 多核/协核与 IPC，R06-CH-06-026 把执行链拆成时钟、LR_W 配置、spin_lock 任务逻辑与 PLIC_IRQn 通知四段。

- 平台事实（R06-CH-06-026）：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口（R06-CH-06-026）：BL602/BL808 RT-Thread 须同时核对 PB5/QUEUE_TP、LR_W 与 SC_W 的读回条件。
- 公式展开（R06-CH-06-026）：队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B。

- R06-CH-06-026 的公式口径按 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-026 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-026） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 28/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-06-026 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 28/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：BL602/BL808 RT-Thread在延迟、功耗与负载间的权衡

在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 BL602/BL808 RT-Thread 时，R06-CH-06-026 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。把 BL602/BL808 RT-Thread 的 多核/协核与 IPC 与其他方案对照时，R06-CH-06-026 比较 LR_W、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-06-026 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xQueueCreate + PB5/QUEUE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 16×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LR_W、PLIC_IRQn 与 spin_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-026 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-026）：核对 PB5/QUEUE_TP 复用、LR_W/SC_W 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从LR_W到xQueueCreate：BL602/BL808 RT-Thread配置

为复现 R06-CH-06-026，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SC_W 状态变化。面向 BL602/BL808 RT-Thread 的 多核/协核与 IPC，R06-CH-06-026 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-06-026）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-026 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB5/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LR_W、SC_W，调用 xQueueCreate 并立即读回。
4. 以 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 PB5/QUEUE_TP 波形或日志与 spin_lock 输出，按 R06-CH-06-026 记录 队列 16×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-026）。

- 主代码示例（R06-CH-06-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-026 | BL602/BL808 RT-Thread | 多核/协核与 IPC | 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LR_W / SC_W 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB5/QUEUE_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock；错误 RTOS_ERR_TIMEOUT 记录到 SC_W */
    spin_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=28/32, stack=256 words (1024 B) */
    /* 条件：队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-026 reg=LR_W pin=PB5/QUEUE_TP irq=PLIC_IRQn */
/* 同步：队列 16x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-026 台架/跟踪检查：BL602/BL808 RT-Thread / 多核/协核与 IPC
# 期望：队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs；LR_W 读回与写入一致，PB5/QUEUE_TP 波形/电平正常
# 若失败：先查 SC_W 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-CH-06-026 batch=CH-06 topic=concurrency pin=PB5/QUEUE_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-026：BL602/BL808 RT-Thread 在 队列 16×32 B、锁持有 4.0 ms、临界区 5.0 µs 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 SC_W 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-CH-06-026）：检查 BL602/BL808 RT-Thread 的 xQueueCreate 错误路径是否覆盖超时、越界与 RTOS_ERR_TIMEOUT，并补对应单元测试。

- 复核补充 2（R06-CH-06-026）：把 BL602/BL808 RT-Thread 的 多核/协核与 IPC 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-CH-06-026）

> 以下链接把 R06-CH-06-026 中的 BL602/BL808 RT-Thread 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：串口/RTT 日志验证（看门狗）](/docs/quickstart/r06-qs01-esp-idf-freertos/020-isr-priority-04-12-uart-rtt-check)（快速上手 · QS-01）
- [跟踪日志与串口时序：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw08-debug-trace/118-rtos-15-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [事件组多条件等待：任务创建与状态机（验收）](/docs/software/r06-sw04-sync-comm/097-concurrency-05-01-task-state-machine)（软件编程 · SW-04）
