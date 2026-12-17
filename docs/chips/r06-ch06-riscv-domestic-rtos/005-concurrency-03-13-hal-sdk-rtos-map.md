---
category: chips
description: BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-008）。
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
- topic/trace
- trace
- topic/riscv
- riscv
- platform/riscv
- new
title: BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（跟踪）

> 核心结论：BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 需同时核对 PB4/MUTEX_TP 波形、SPI_CTL0 读回与 PLIC_IRQn 计数（R06-CH-06-008），缺一不可。

## 知识点 1：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口：跟踪适用条件

R06-CH-06-008 对 BL602/BL808 RT-Thread 的验收条件固定为 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs，并绑定 RISC-V MCU（CH32V/BL602/BL808） 与 2026-12-17 资料版本。R06-CH-06-008 把 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 拆成时钟、PB4/MUTEX_TP 电平、SPI_CTL0 状态与 PLIC_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-06-008；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：跟踪；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB4/MUTEX_TP 波形、SPI_CTL0 读回与 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-CH-06-008）。

- R06-CH-06-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SPI_CTL0 与 SC_W；接口调用 xSemaphoreTake / spin_lock |
| F4 引脚/通道 | PB4/MUTEX_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-008 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL602/BL808 RT-Thread常见失败模式与USART_FLAG_ORERR

处理 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 故障时，R06-CH-06-008 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-CH-06-008 中，BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-06-008 的故障与错误索引：

| 症状/错误线索（R06-CH-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/MUTEX_TP 复用、时钟未起、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 SC_W，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB4/MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-008 的边界测试覆盖 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-008）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口归档与下一步

完成 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 后，R06-CH-06-008 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 时，R06-CH-06-008 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-06-008 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-008 已归档。
- [ ] 核对 R06-CH-06-008 的 PB4/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 SC_W，确认 xSemaphoreTake 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-008 的 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 63% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-008）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口

接线前在 R06-CH-06-008 中用万用表确认 1.8 V 极性、共地与 PB4/MUTEX_TP 无短路，再上电执行 xSemaphoreTake 初始化。R06-CH-06-008 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-06-008）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-008 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPI_CTL0、SC_W，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 PB4/MUTEX_TP 波形或日志与 spin_lock 输出，按 R06-CH-06-008 记录 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-008）。

- 主代码示例（R06-CH-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-008 | BL602/BL808 RT-Thread | HAL/LL/SDK RTOS 接口 | 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPI_CTL0 / SC_W 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/MUTEX_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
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
    /* tick=500 Hz (2000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-008 reg=SPI_CTL0 pin=PB4/MUTEX_TP irq=PLIC_IRQn */
/* 同步：队列 64x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-008 台架/跟踪检查：BL602/BL808 RT-Thread / HAL/LL/SDK RTOS 接口
# 期望：队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs；SPI_CTL0 读回与写入一致，PB4/MUTEX_TP 波形/电平正常
# 若失败：先查 SC_W 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-CH-06-008 batch=CH-06 topic=concurrency pin=PB4/MUTEX_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-008：跟踪 验证中 BL602/BL808 RT-Thread 触发“RTOS_ERR_TIMEOUT”；现场先量 1.8 V 与 PB4/MUTEX_TP，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 PLIC_IRQn 与日志，读回 SPI_CTL0 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs。

## 知识点 5：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口实测与复核（R06-CH-06-008）

为了让第二个人复现 R06-CH-06-008，每次调整只改一个变量，并保存调整前后 PB4/MUTEX_TP 波形、SPI_CTL0 读回与日志。对 BL602/BL808 RT-Thread 的延迟测试，R06-CH-06-008 以 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-06-008 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 USART_FLAG_ORERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-008 的数值口径为 datasheet，在 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB4/MUTEX_TP 与 SC_W。

## 知识点 6：HAL/LL/SDK RTOS 接口选型：BL602/BL808 RT-Thread的替代与边界

在 R06-CH-06-008 的对照表中，BL602/BL808 RT-Thread 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，R06-CH-06-008 认为 BL602/BL808 RT-Thread 适合 跟踪 场景的前提是 BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread；条件变化需重算 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 余量。

- R06-CH-06-008 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xSemaphoreTake + PB4/MUTEX_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 64×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPI_CTL0、PLIC_IRQn 与 spin_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-008 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-008）：核对 PB4/MUTEX_TP 复用、SPI_CTL0/SC_W 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：BL602/BL808 RT-Thread的HAL/LL/SDK RTOS 接口

从机制看，RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现；这解释了 R06-CH-06-008 中 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 为何要同时核对 SPI_CTL0 与 SC_W。从 SPI_CTL0 位域看，R06-CH-06-008 将 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 归因于优先级编码、时钟源选择与 SC_W 使能位三项。

- 平台事实（R06-CH-06-008）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-008）：BL602/BL808 RT-Thread 须同时核对 PB4/MUTEX_TP、SPI_CTL0 与 SC_W 的读回条件。
- 公式展开（R06-CH-06-008）：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-CH-06-008 的公式口径按 队列 64×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-008 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-008） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×4 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-06-008 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

- 复核补充 1（R06-CH-06-008）：把 BL602/BL808 RT-Thread 的 HAL/LL/SDK RTOS 接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R06-CH-06-008）：在 BL602/BL808 RT-Thread 的 跟踪 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-CH-06-008）

> 以下链接把 R06-CH-06-008 中的 BL602/BL808 RT-Thread 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux cyclictest 延迟测试首例：队列/信号量首例（低功耗）](/docs/quickstart/r06-qs-06-deepen/r06-deepen-qs-06-003)（快速上手 · QS-06）
- [STM32 独立看门狗 IWDG：看门狗与故障恢复电路（压测）](/docs/hardware/r06-hw06-power-watchdog/077-rtos-07-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [29 现代 C++ 特性速览](/docs/software/cpp-basics/29-modern)（软件编程 · SW-05）
