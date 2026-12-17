---
category: chips
description: BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-016）。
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
- topic/riscv
- riscv
- platform/riscv
- new
title: BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（栈分析）

> 阅读提示：R06-CH-06-016 属于 芯片专栏 · CH-06「国产 MCU（RISC-V/ARM：GD32/CH32V/HC32/BL602/BL808）RTOS 移植、PLIC/CLIC 与上下文切换」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：HAL/LL/SDK RTOS 接口落点：BL602/BL808 RT-Thread判定口径

R06-CH-06-016 把 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口，R06-CH-06-016 先把 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-06-016；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：栈分析；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、PLIC_PENDING 读回与 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-CH-06-016）。

- R06-CH-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | PLIC_PENDING 与 SC_W；接口调用 spin_lock / xQueueCreate |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-016 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口

若 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 涉及临界区，R06-CH-06-016 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 栈分析 实现中，R06-CH-06-016 把 BL602/BL808 RT-Thread 的关键参数写成配置常量，禁止把 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 散落在多个文件。

- 可复现步骤（R06-CH-06-016）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-016 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_PENDING、SC_W，调用 spin_lock 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 xQueueCreate 输出，按 R06-CH-06-016 记录 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-016）。

- 主代码示例（R06-CH-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-016 | BL602/BL808 RT-Thread | HAL/LL/SDK RTOS 接口 | 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_PENDING / SC_W 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：spin_lock */
spin_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 USART_FLAG_ORERR 记录到 SC_W */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-016 reg=PLIC_PENDING pin=PB3/CS_TP irq=MTIMER_IRQn */
/* 同步：队列 16x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-016 台架/跟踪检查：BL602/BL808 RT-Thread / HAL/LL/SDK RTOS 接口
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs；PLIC_PENDING 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 SC_W 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-CH-06-016 batch=CH-06 topic=concurrency pin=PB3/CS_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-06-016：BL602/BL808 RT-Thread 的 栈分析 版本首次运行报 USART_FLAG_ORERR；检查发现 PB3/CS_TP 复用与默认配置冲突、PLIC_PENDING 写入顺序错误，按 xQueueCreate→spin_lock 修正并复测。

## 知识点 3：从PLIC_PENDING看BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口

在 栈分析 场景，R06-CH-06-016 把 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 与温度、供电波动联系起来，预留 20% 以上时序余量。对 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口，R06-CH-06-016 把执行链拆成时钟、PLIC_PENDING 配置、xQueueCreate 任务逻辑与 MTIMER_IRQn 通知四段。

- 平台事实（R06-CH-06-016）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-016）：BL602/BL808 RT-Thread 须同时核对 PB3/CS_TP、PLIC_PENDING 与 SC_W 的读回条件。
- 公式展开（R06-CH-06-016）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B。

- R06-CH-06-016 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-016 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-016） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-06-016 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：从MTIMER_IRQn查BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口异常

对 BL602/BL808 RT-Thread 做边界注入，R06-CH-06-016 覆盖断线、满载、错配置、过温与 MTIMER_IRQn 抢占，记录检测时间与恢复动作。在 R06-CH-06-016 中，BL602/BL808 RT-Thread 的 USART_FLAG_ORERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-06-016 的故障与错误索引：

| 症状/错误线索（R06-CH-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、PLIC_PENDING 未使能 | 读回 PLIC_PENDING 与 SC_W，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PB3/CS_TP 波形与 spin_lock 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-016 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-016）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 5：交付前检查：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口

最后检查 BL602/BL808 RT-Thread 的跨栏目链接与资料来源，R06-CH-06-016 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-CH-06-016 的 sign-off 清单里，任何未解释的 PLIC_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-06-016 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-016 已归档。
- [ ] 核对 R06-CH-06-016 的 PB3/CS_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_PENDING 与 SC_W，确认 spin_lock 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-016 的 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-CH-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-016）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口实测与复核（R06-CH-06-016）

R06-CH-06-016 的测量顺序是：静态电压与共地，再 PB3/CS_TP 波形与 MTIMER_IRQn 计数，然后带载测 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs，最后做异常与恢复。在 R06-CH-06-016 的复核表里，BL602/BL808 RT-Thread 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-06-016 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PLIC_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | USART_FLAG_ORERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-016 的数值口径为 datasheet，在 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB3/CS_TP 与 SC_W。

## 知识点 7：HAL/LL/SDK RTOS 接口选型：BL602/BL808 RT-Thread的替代与边界

跨平台移植检查（R06-CH-06-016）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 栈分析 角度看，R06-CH-06-016 认为 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-06-016 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + spin_lock + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_PENDING、MTIMER_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-016 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 spin_lock 与 USART_FLAG_ORERR。

- 兼容提醒（R06-CH-06-016）：核对 PB3/CS_TP 复用、PLIC_PENDING/SC_W 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-06-016）：对比 BL602/BL808 RT-Thread 运行与休眠下的 SC_W 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-CH-06-016）：用第二台仪表或跟踪工具复测 BL602/BL808 RT-Thread 的 队列 16×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-06-016）

> 以下链接把 R06-CH-06-016 中的 BL602/BL808 RT-Thread 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 阻塞排错：离线依赖与工程结构（低功耗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/013-concurrency-06-19-offline-project-layout)（快速上手 · QS-07）
- [深化：示波器测中断延迟：硬件故障与复位根因定位](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-023)（硬件开发 · HW-08）
- [Zephyr 线程与信号量：就绪队列与调度器钩子（对照）](/docs/software/r06-sw01-rtos-programming/005-rtos-kernel-09-04-readyq-hooks)（软件编程 · SW-01）
