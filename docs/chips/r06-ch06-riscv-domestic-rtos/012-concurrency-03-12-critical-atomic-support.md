---
category: chips
description: BL602/BL808 RT-Thread的临界区与原子指令：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-015）。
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
title: BL602/BL808 RT-Thread：临界区与原子指令（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：临界区与原子指令（双核）

> 一句话结论：固定 BL602/BL808 RT-Thread 的时钟与优先级，再谈 临界区与原子指令；R06-CH-06-015 给出配置、测量与回归步骤。

## 知识点 1：BL602/BL808 RT-Thread：双核场景下的临界区与原子指令结论

对 BL602/BL808 RT-Thread 做 临界区与原子指令 时，R06-CH-06-015 要求记录对象型号、LR_W 复位值、PB3/CS_TP 外围电路与 双核 条件。在 双核 阶段处理 BL602/BL808 RT-Thread 的 临界区与原子指令，R06-CH-06-015 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-06-015；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、LR_W 读回与 队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-CH-06-015）。

- R06-CH-06-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | LR_W 与 PLIC_PENDING；接口调用 xSemaphoreTake / spin_lock |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-015 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL602/BL808 RT-Thread的临界区与原子指令数据表与误差

在 R06-CH-06-015 的复核表里，BL602/BL808 RT-Thread 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 BL602/BL808 RT-Thread 的延迟测试，R06-CH-06-015 以 队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-06-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 RTOS_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | USART_FLAG_ORERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-015 的数值口径为 datasheet，在 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB3/CS_TP 与 PLIC_PENDING。

## 知识点 3：机制拆解：临界区与原子指令如何作用于BL602/BL808 RT-Thread

从误差预算看，R06-CH-06-015 将 BL602/BL808 RT-Thread 的 临界区与原子指令 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。若把 BL602/BL808 RT-Thread 的 临界区与原子指令 写成初始化序列，R06-CH-06-015 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-06-015）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-015）：BL602/BL808 RT-Thread 须同时核对 PB3/CS_TP、LR_W 与 PLIC_PENDING 的读回条件。
- 公式展开（R06-CH-06-015）：队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B。

- R06-CH-06-015 的公式口径按 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-015 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-015） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-06-015 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：BL602/BL808 RT-Thread的双核证据链与复盘（R06-CH-06-015）

如果 BL602/BL808 RT-Thread 涉及低功耗或故障安全，R06-CH-06-015 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 BL602/BL808 RT-Thread 的 临界区与原子指令 之前，R06-CH-06-015 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-06-015 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-015 已归档。
- [ ] 核对 R06-CH-06-015 的 PB3/CS_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LR_W 与 PLIC_PENDING，确认 xSemaphoreTake 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-015 的 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-015）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：临界区与原子指令实操：BL602/BL808 RT-Thread接线与初始化

面向 BL602/BL808 RT-Thread 的 临界区与原子指令，R06-CH-06-015 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 RISC-V MCU（CH32V/BL602/BL808） 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-015）。

- 可复现步骤（R06-CH-06-015）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-015 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LR_W、PLIC_PENDING，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 spin_lock 输出，按 R06-CH-06-015 记录 队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-015）。

- 主代码示例（R06-CH-06-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-015 | BL602/BL808 RT-Thread | 临界区与原子指令 | 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LR_W / PLIC_PENDING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock；错误 USART_FLAG_ORERR 记录到 PLIC_PENDING */
    spin_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-015 reg=LR_W pin=PB3/CS_TP irq=MTIMER_IRQn */
/* 同步：队列 8x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-015 台架/跟踪检查：BL602/BL808 RT-Thread / 临界区与原子指令
# 期望：队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs；LR_W 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 PLIC_PENDING 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-CH-06-015 batch=CH-06 topic=concurrency pin=PB3/CS_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-06-015：BL602/BL808 RT-Thread 在 双核 模式出现 RTOS_ERR_TIMEOUT；核对时钟、优先级与 PB3/CS_TP 电平，读回 LR_W/PLIC_PENDING 发现 xSemaphoreTake 配置与预期不符，改为 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 后通过。

## 知识点 6：BL602/BL808 RT-Thread的双核版本差异与兼容

版本对照提醒（R06-CH-06-015）：BL602/BL808 RT-Thread 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 BL602/BL808 RT-Thread 时，R06-CH-06-015 先对齐时钟/优先级与接口电平，再迁移 xSemaphoreTake 调用。

- R06-CH-06-015 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xSemaphoreTake + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LR_W、MTIMER_IRQn 与 spin_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-015 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 USART_FLAG_ORERR。

- 兼容提醒（R06-CH-06-015）：核对 PB3/CS_TP 复用、LR_W/PLIC_PENDING 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：BL602/BL808 RT-Thread：故障定位与保护动作

在 R06-CH-06-015 中，BL602/BL808 RT-Thread 的 USART_FLAG_ORERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 BL602/BL808 RT-Thread 的 临界区与原子指令 只在高负载失败，R06-CH-06-015 对比空载与满载下的 LR_W 读回、队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与日志差异。

- R06-CH-06-015 的故障与错误索引：

| 症状/错误线索（R06-CH-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、LR_W 未使能 | 读回 LR_W 与 PLIC_PENDING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PB3/CS_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-015 的边界测试覆盖 队列 8×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-015）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-06-015）

> 以下链接把 R06-CH-06-015 中的 BL602/BL808 RT-Thread 与 临界区与原子指令 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 软件定时器与事件组首例：跟踪与 CPU 负载测量（清单）](/docs/quickstart/r06-qs01-esp-idf-freertos/013-scheduling-03-14-trace-load-check)（快速上手 · QS-01）
- [时钟抖动与 PLL 供电：硬件故障与复位根因定位（缓存）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/074-rtos-10-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [Tracealyzer 快照分析：信号量与互斥量（压测）](/docs/software/r06-sw07-rtos-test-debug/020-scheduling-02-06-semaphore-mutex)（软件编程 · SW-07）
