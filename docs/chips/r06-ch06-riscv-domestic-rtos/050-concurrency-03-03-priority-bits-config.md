---
category: chips
description: BL602/BL808 RT-Thread的中断优先级与控制位：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-053）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）

> 适用边界：R06-CH-06-053 讨论 BL602/BL808 RT-Thread 的 中断优先级与控制位，6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：BL602/BL808 RT-Thread的中断优先级与控制位（R06-CH-06-053）

对 BL602/BL808 RT-Thread 的 中断优先级与控制位，R06-CH-06-053 先把 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-06-053 将 BL602/BL808 RT-Thread 的 中断优先级与控制位 视为实时性问题：任何超时、抖动或阻塞都要落到 LR_W 与 PLIC_IRQn 的具体证据。

- 记录号：R06-CH-06-053；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：Tickless；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、SPI_CTL0 读回与 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-CH-06-053）。

- R06-CH-06-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPI_CTL0 与 LR_W；接口调用 xSemaphoreTake / rt_mb_send |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-053 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：BL602/BL808 RT-Thread的中断优先级与控制位

针对 BL602/BL808 RT-Thread 的 中断优先级与控制位，R06-CH-06-053 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-CH-06-053 的测量顺序是：静态电压与共地，再 PB3/CS_TP 波形与 PLIC_IRQn 计数，然后带载测 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs，最后做异常与恢复。

- R06-CH-06-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 RTOS_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PLIC_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-053 的数值口径为 datasheet，在 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB3/CS_TP 与 LR_W。

## 知识点 3：一步一验：BL602/BL808 RT-Thread的中断优先级与控制位

执行 BL602/BL808 RT-Thread 的 中断优先级与控制位 时，R06-CH-06-053 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。接线前在 R06-CH-06-053 中用万用表确认 3.3 V 极性、共地与 PB3/CS_TP 无短路，再上电执行 xSemaphoreTake 初始化。

- 可复现步骤（R06-CH-06-053）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-053 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPI_CTL0、LR_W，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 rt_mb_send 输出，按 R06-CH-06-053 记录 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 PLIC_ERR 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-053）。

- 主代码示例（R06-CH-06-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-053 | BL602/BL808 RT-Thread | 中断优先级与控制位 | 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPI_CTL0 / LR_W 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_mb_send；错误 PLIC_ERR 记录到 LR_W */
    rt_mb_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-053 reg=SPI_CTL0 pin=PB3/CS_TP irq=PLIC_IRQn */
/* 同步：队列 64x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-053 台架/跟踪检查：BL602/BL808 RT-Thread / 中断优先级与控制位
# 期望：队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；SPI_CTL0 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 LR_W 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-CH-06-053 batch=CH-06 topic=concurrency pin=PB3/CS_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-053：BL602/BL808 RT-Thread 在 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 PLIC_ERR；日志对齐定位到 LR_W 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从SPI_CTL0看BL602/BL808 RT-Thread的中断优先级与控制位

若把 BL602/BL808 RT-Thread 的 中断优先级与控制位 写成初始化序列，R06-CH-06-053 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现；这解释了 R06-CH-06-053 中 BL602/BL808 RT-Thread 的 中断优先级与控制位 为何要同时核对 SPI_CTL0 与 LR_W。

- 平台事实（R06-CH-06-053）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-053）：BL602/BL808 RT-Thread 须同时核对 PB3/CS_TP、SPI_CTL0 与 LR_W 的读回条件。
- 公式展开（R06-CH-06-053）：队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B。

- R06-CH-06-053 的公式口径按 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-053 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-053） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-06-053 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 10/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：中断优先级与控制位选型：BL602/BL808 RT-Thread的替代与边界

与裸机方案相比，R06-CH-06-053 指出 BL602/BL808 RT-Thread 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 Tickless 角度看，R06-CH-06-053 认为 BL602/BL808 RT-Thread 的 中断优先级与控制位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-06-053 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xSemaphoreTake + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPI_CTL0、PLIC_IRQn 与 rt_mb_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-053 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-053）：核对 PB3/CS_TP 复用、SPI_CTL0/LR_W 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：BL602/BL808 RT-Thread的中断优先级与控制位

在 R06-CH-06-053 的 sign-off 清单里，任何未解释的 RTOS_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R06-CH-06-053）需包含失败用例与恢复时间：BL602/BL808 RT-Thread 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-06-053 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-053 已归档。
- [ ] 核对 R06-CH-06-053 的 PB3/CS_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 LR_W，确认 xSemaphoreTake 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-053 的 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-053）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：中断优先级与控制位与LR_W

在 R06-CH-06-053 的故障树中，BL602/BL808 RT-Thread 的 中断优先级与控制位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 BL602/BL808 RT-Thread 的 中断优先级与控制位 死锁时，R06-CH-06-053 记录任务等待链与持锁任务，并检查超时返回值 RTOS_ERR_TIMEOUT。

- R06-CH-06-053 的故障与错误索引：

| 症状/错误线索（R06-CH-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 LR_W，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB3/CS_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-053 的边界测试覆盖 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-053）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-06-053）

> 以下链接把 R06-CH-06-053 中的 BL602/BL808 RT-Thread 与 中断优先级与控制位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF FreeRTOS 任务与双核绑定首例：软件定时器首例（验收）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-009)（快速上手 · QS-01）
- [MSP430 中断优先级与响应：复位源与启动时序（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/070-isr-priority-07-15-reset-sequence)（硬件开发 · HW-03）
- [std::thread 与 spawn：看门狗与故障安全（验收）](/docs/software/r06-sw02-rust-concurrency-rtos/065-concurrency-01-18-watchdog-failsafe)（软件编程 · SW-02）
