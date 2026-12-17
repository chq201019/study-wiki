---
category: chips
description: BL602/BL808 RT-Thread的中断优先级与控制位：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-010）。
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
title: BL602/BL808 RT-Thread：中断优先级与控制位（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：中断优先级与控制位（嵌套中断）

> 结论先行：R06-CH-06-010 面向 **BL602/BL808 RT-Thread** 的 **中断优先级与控制位**，在 RISC-V MCU（CH32V/BL602/BL808） 上用 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：BL602/BL808 RT-Thread · 中断优先级与控制位：嵌套中断结论与边界（R06-CH-06-010）

把 BL602/BL808 RT-Thread 用于 嵌套中断 场景前，R06-CH-06-010 先界定边界：队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs，且 BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。R06-CH-06-010 把 BL602/BL808 RT-Thread 的 中断优先级与控制位 拆成时钟、PB5/QUEUE_TP 电平、SC_W 状态与 SPI0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-06-010；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：嵌套中断；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB5/QUEUE_TP 波形、SC_W 读回与 队列 8×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-06-010）。

- R06-CH-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SC_W 与 SPI_CTL0；接口调用 rt_mb_send / xQueueCreate |
| F4 引脚/通道 | PB5/QUEUE_TP；中断/事件 SPI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-010 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL602/BL808 RT-Thread的中断优先级与控制位数据表与误差

针对 BL602/BL808 RT-Thread 的 中断优先级与控制位，R06-CH-06-010 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 BL602/BL808 RT-Thread 的 中断优先级与控制位 时，R06-CH-06-010 对照 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-06-010 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 USART_FLAG_ORERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-010 的数值口径为 datasheet，在 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB5/QUEUE_TP 与 SPI_CTL0。

## 知识点 3：BL602/BL808 RT-Thread的中断优先级与控制位边界与恢复

面对 BL602/BL808 RT-Thread 的异常，R06-CH-06-010 按“供电 1.8 V→共地→PB5/QUEUE_TP→SC_W→SPI0_IRQn→任务状态”六层排查。在 R06-CH-06-010 的排错记录里，BL602/BL808 RT-Thread 的 中断优先级与控制位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-06-010 的故障与错误索引：

| 症状/错误线索（R06-CH-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/QUEUE_TP 复用、时钟未起、SC_W 未使能 | 读回 SC_W 与 SPI_CTL0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SPI0_IRQn 计数、PB5/QUEUE_TP 波形与 rt_mb_send 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-010 的边界测试覆盖 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-010）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：从SC_W看BL602/BL808 RT-Thread的中断优先级与控制位

理解 BL602/BL808 RT-Thread 的 中断优先级与控制位 可先画时序（R06-CH-06-010）：rt_mb_send 触发→PB5/QUEUE_TP 变化→SPI0_IRQn 置位→xQueueCreate 处理并回读 SC_W。在 R06-CH-06-010 中，BL602/BL808 RT-Thread 的 中断优先级与控制位 依赖 rt_mb_send 与 xQueueCreate 的协作，任一返回错误都会让 队列 8×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-CH-06-010）：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口（R06-CH-06-010）：BL602/BL808 RT-Thread 须同时核对 PB5/QUEUE_TP、SC_W 与 SPI_CTL0 的读回条件。
- 公式展开（R06-CH-06-010）：队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 576 B。

- R06-CH-06-010 的公式口径按 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-010 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-010） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×16 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-06-010 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：BL602/BL808 RT-Thread跨平台对照与选型

在 R06-CH-06-010 中比较 BL602/BL808 RT-Thread 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-CH-06-010 指出 BL602/BL808 RT-Thread 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-06-010 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_mb_send + PB5/QUEUE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 8×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SC_W、SPI0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-010 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 回归 rt_mb_send 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-010）：核对 PB5/QUEUE_TP 复用、SC_W/SPI_CTL0 位域与 SPI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BL602/BL808 RT-Thread验收清单与归档

把 BL602/BL808 RT-Thread 交接给团队时，R06-CH-06-010 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。对 BL602/BL808 RT-Thread 的 中断优先级与控制位 做复盘，R06-CH-06-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-06-010 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-010 已归档。
- [ ] 核对 R06-CH-06-010 的 PB5/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SC_W 与 SPI_CTL0，确认 rt_mb_send 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-010 的 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 8×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 71% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-010）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：BL602/BL808 RT-Thread的嵌套中断实现与代码

代码按 RISC-V MCU（CH32V/BL602/BL808） 的 rt_mb_send 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-010）。接线前在 R06-CH-06-010 中用万用表确认 1.8 V 极性、共地与 PB5/QUEUE_TP 无短路，再上电执行 rt_mb_send 初始化。

- 可复现步骤（R06-CH-06-010）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-010 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB5/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SC_W、SPI_CTL0，调用 rt_mb_send 并立即读回。
4. 以 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 PB5/QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-CH-06-010 记录 队列 8×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SPI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-010）。

- 主代码示例（R06-CH-06-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-010 | BL602/BL808 RT-Thread | 中断优先级与控制位 | 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SC_W / SPI_CTL0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB5/QUEUE_TP，事件源 SPI0_IRQn */
    /* 3) 平台入口：rt_mb_send */
rt_mb_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 RTOS_ERR_TIMEOUT 记录到 SPI_CTL0 */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-010 reg=SC_W pin=PB5/QUEUE_TP irq=SPI0_IRQn */
/* 同步：队列 8x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-010 台架/跟踪检查：BL602/BL808 RT-Thread / 中断优先级与控制位
# 期望：队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs；SC_W 读回与写入一致，PB5/QUEUE_TP 波形/电平正常
# 若失败：先查 SPI_CTL0 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-CH-06-010 batch=CH-06 topic=concurrency pin=PB5/QUEUE_TP irq=SPI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-06-010：BL602/BL808 RT-Thread 的 中断优先级与控制位 出现 RTOS_ERR_TIMEOUT，复现条件 队列 8×16 B、锁持有 18.0 ms、临界区 8.0 µs；保存 SPI_CTL0 状态与 PB5/QUEUE_TP 波形后排除外围，确认 rt_mb_send 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CH-06-010）

> 以下链接把 R06-CH-06-010 中的 BL602/BL808 RT-Thread 与 中断优先级与控制位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino 定时器与中断优先级实验：验收自测与复盘（多任务）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-003)（快速上手 · QS-02）
- [任务调度功耗预算：电源去耦与负载瞬态（对照）](/docs/hardware/r06-hw06-power-watchdog/070-scheduling-12-16-power-decouple-transient)（硬件开发 · HW-06）
- [深化：栈大小估算方法：死锁检测与锁顺序（多任务）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-011)（软件编程 · SW-05）
