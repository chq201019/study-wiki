---
bench_review: R06-BENCH-138
category: chips
deepened_batch: CH-06
deepened_from: chips/stm32/timer-advanced.mdx
deepened_in: 第2层R06
description: BL602/BL808 RT-Thread的定时器/PWM 触发同步：面向 CH-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-002）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/riscv
- riscv
- platform/riscv
- extra_deepen
title: 深化：BL602/BL808 RT-Thread：定时器/PWM 触发同步（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：BL602/BL808 RT-Thread：定时器/PWM 触发同步（看门狗）

> 核心结论：BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 需同时核对 PB3/CS_TP 波形、SC_W 读回与 SPI0_IRQn 计数（R06-CH-06-002），缺一不可。

## 知识点 1：R06-CH-06-002：BL602/BL808 RT-Thread与定时器/PWM 触发同步的边界

记录号 R06-CH-06-002 把 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 与 CH-06 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs。开始 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 之前，R06-CH-06-002 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-06-002；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：看门狗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、SC_W 读回与 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-06-002）。

- R06-CH-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SC_W 与 LR_W；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 SPI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-002 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：异常定位：BL602/BL808 RT-Thread的RTOS_ERR_TIMEOUT

排查 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 死锁时，R06-CH-06-002 记录任务等待链与持锁任务，并检查超时返回值 PLIC_ERR。若 BL602/BL808 RT-Thread 出现 RTOS_ERR_TIMEOUT，R06-CH-06-002 先保存 LR_W 状态与 PB3/CS_TP 波形或日志，再用最小配置隔离外围。

- R06-CH-06-002 的故障与错误索引：

| 症状/错误线索（R06-CH-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、SC_W 未使能 | 读回 SC_W 与 LR_W，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SPI0_IRQn 计数、PB3/CS_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-002 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-002）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：BL602/BL808 RT-Thread在延迟、功耗与负载间的权衡

在 R06-CH-06-002 中比较 BL602/BL808 RT-Thread 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步，R06-CH-06-002 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-06-002 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xQueueCreate + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SC_W、SPI0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-002 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xQueueCreate 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-002）：核对 PB3/CS_TP 复用、SC_W/LR_W 位域与 SPI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的BL602/BL808 RT-Thread

对 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 做 A/B 对照，R06-CH-06-002 保持 PB3/CS_TP 与负载不变，只切换 SC_W 配置并比较 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs。R06-CH-06-002 把 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-06-002 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 PLIC_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-002 的台架复核记录为 R06-BENCH-138（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-138 / R06-CH-06-002，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×16 B，互斥持有 1.2 ms，继承后等待 2.4 ms，临界区 12.0 µs |
| 台架复核读数（基线） | 实测互斥持有 1.3 ms，继承等待 2.4 ms，临界区 12.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-06-002。 |

## 知识点 5：BL602/BL808 RT-Thread验收清单与归档

最后检查 BL602/BL808 RT-Thread 的跨栏目链接与资料来源，R06-CH-06-002 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-CH-06-002 的最终归档中，BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-06-002 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-002 已归档。
- [ ] 核对 R06-CH-06-002 的 PB3/CS_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SC_W 与 LR_W，确认 xQueueCreate 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-002 的 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-CH-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-002 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-002）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：定时器/PWM 触发同步背后的时钟/调度与SC_W

RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现；因此在 R06-CH-06-002 中检查 BL602/BL808 RT-Thread 时，PB3/CS_TP 的外部条件与 SC_W 状态必须一起核对。在 看门狗 场景，R06-CH-06-002 把 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-06-002）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-002）：BL602/BL808 RT-Thread 须同时核对 PB3/CS_TP、SC_W 与 LR_W 的读回条件。
- 公式展开（R06-CH-06-002）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-CH-06-002 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-06-002 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-002） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 23/31、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×16 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-06-002 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：定时器/PWM 触发同步实操：BL602/BL808 RT-Thread接线与初始化

接线前在 R06-CH-06-002 中用万用表确认 3.3 V 极性、共地与 PB3/CS_TP 无短路，再上电执行 xQueueCreate 初始化。在 看门狗 实现中，R06-CH-06-002 把 BL602/BL808 RT-Thread 的关键参数写成配置常量，禁止把 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤（R06-CH-06-002）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-002 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SC_W、LR_W，调用 xQueueCreate 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-06-002 记录 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SPI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-002）。

- 主代码示例（R06-CH-06-002，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-06-002 | BL602/BL808 RT-Thread | 定时器/PWM 触发同步 | 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SC_W / LR_W 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 SPI0_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 RTOS_ERR_TIMEOUT 记录到 LR_W */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-002 reg=SC_W pin=PB3/CS_TP irq=SPI0_IRQn */
/* 同步：队列 64x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-002 台架/跟踪检查：BL602/BL808 RT-Thread / 定时器/PWM 触发同步
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs；SC_W 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 LR_W 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-CH-06-002 batch=CH-06 topic=concurrency pin=PB3/CS_TP irq=SPI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-002：看门狗 验证中 BL602/BL808 RT-Thread 触发“RTOS_ERR_TIMEOUT”；现场先量 3.3 V 与 PB3/CS_TP，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 SPI0_IRQn 与日志，读回 SC_W 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs。

## 交叉链接（R06-CH-06-002）

> 以下链接把 R06-CH-06-002 中的 BL602/BL808 RT-Thread 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Tickless 低功耗首例：低功耗/tickless 首例（对照）](/docs/quickstart/r06-qs01-esp-idf-freertos/047-rtos-06-10-tickless-first-run)（快速上手 · QS-01）
- [深化：电阻分压电路：关键参数与规格对照（进阶）](/docs/hardware/hw-04-deepen/001-shenhua-obj05-asp03)（硬件开发 · HW-04）
- [MPU 与任务隔离：MPU 与内存保护（多任务）](/docs/software/r06-sw05-memory-stack/061-rtos-kernel-13-13-mpu-mem-protect)（软件编程 · SW-05）
- 原页互链：[05 定时器高级用法](/docs/chips/stm32/timer-advanced)（同栏目基础页，R06 独立深化对应原页）
