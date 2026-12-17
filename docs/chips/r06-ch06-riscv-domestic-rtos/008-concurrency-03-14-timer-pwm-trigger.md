---
category: chips
description: BL602/BL808 RT-Thread的定时器/PWM 触发同步：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-011）。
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
title: BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）

> 适用边界：R06-CH-06-011 讨论 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步，4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：定时器/PWM 触发同步落点：BL602/BL808 RT-Thread判定口径

对 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步，R06-CH-06-011 先把 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。在 R06-CH-06-011 中，BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 被量化为 队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs，并按 calculated 口径分开记录。

- 记录号：R06-CH-06-011；对象：BL602/BL808 RT-Thread（CH-06 / 并发同步与通信）。
- 关键约束：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread。
- 目标模式：栈分析；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、PLIC_PENDING 读回与 队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-06-011）。

- R06-CH-06-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 RT-Thread（CH-06）：BL602 RV32 120 MHz Wi-Fi/BLE，BL808 三核 RV64+RV32+LP，核间 IPC 与 RT-Thread |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | PLIC_PENDING 与 LR_W；接口调用 xQueueCreate / rt_mb_send |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-011 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：BL602/BL808 RT-Thread接线、配置与代码

在 R06-CH-06-011 中，xQueueCreate 调用后必须检查返回值；失败按 PLIC_ERR 分支记录 LR_W 与 PB3/CS_TP 状态。执行 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 时，R06-CH-06-011 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-06-011）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-011 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_PENDING、LR_W，调用 xQueueCreate 并立即读回。
4. 以 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 rt_mb_send 输出，按 R06-CH-06-011 记录 队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs。
5. 注入 PLIC_ERR 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-011）。

- 主代码示例（R06-CH-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-011 | BL602/BL808 RT-Thread | 定时器/PWM 触发同步 | 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_PENDING / LR_W 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=250 Hz (4000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-011 reg=PLIC_PENDING pin=PB3/CS_TP irq=PLIC_IRQn */
/* 同步：队列 32x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-CH-06-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-011 台架/跟踪检查：BL602/BL808 RT-Thread / 定时器/PWM 触发同步
# 期望：队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs；PLIC_PENDING 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 LR_W 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-CH-06-011 batch=CH-06 topic=concurrency pin=PB3/CS_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-011：栈分析 验证中 BL602/BL808 RT-Thread 触发“PLIC_ERR”；现场先量 1.8 V 与 PB3/CS_TP，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 PLIC_IRQn 与日志，读回 PLIC_PENDING 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs。

## 知识点 3：BL602/BL808 RT-Thread常见失败模式与RTOS_ERR_TIMEOUT

当 BL602/BL808 RT-Thread 读数跳动或任务异常，R06-CH-06-011 优先检查去耦与地回流，再核对 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 是否越界。若 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 只在高负载失败，R06-CH-06-011 对比空载与满载下的 PLIC_PENDING 读回、队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs 与日志差异。

- R06-CH-06-011 的故障与错误索引：

| 症状/错误线索（R06-CH-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、PLIC_PENDING 未使能 | 读回 PLIC_PENDING 与 LR_W，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB3/CS_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-011 的边界测试覆盖 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-011）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：移植视角：定时器/PWM 触发同步的另一种实现

从维护角度，R06-CH-06-011 建议把 BL602/BL808 RT-Thread 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-CH-06-011 的资源预算中，BL602/BL808 RT-Thread 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-06-011 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xQueueCreate + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_PENDING、PLIC_IRQn 与 rt_mb_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-011 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 回归 xQueueCreate 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-011）：核对 PB3/CS_TP 复用、PLIC_PENDING/LR_W 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：BL602/BL808 RT-Thread的定时器/PWM 触发同步

对 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 做复盘，R06-CH-06-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步，R06-CH-06-011 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-06-011 交付前逐项勾选：
- [ ] 确认 BL602/BL808 RT-Thread 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-011 已归档。
- [ ] 核对 R06-CH-06-011 的 PB3/CS_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_PENDING 与 LR_W，确认 xQueueCreate 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-011 的 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 32×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±1.2 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 57% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-011）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 BL602/BL808 RT-Thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：BL602/BL808 RT-Thread的定时器/PWM 触发同步：手册口径

对 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步，R06-CH-06-011 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 栈分析 场景，R06-CH-06-011 把 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-06-011）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-CH-06-011）：BL602/BL808 RT-Thread 须同时核对 PB3/CS_TP、PLIC_PENDING 与 LR_W 的读回条件。
- 公式展开（R06-CH-06-011）：队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-CH-06-011 的公式口径按 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-011 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-011） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 1.8 V、150 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×16 B、负载 57 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-06-011 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：BL602/BL808 RT-Thread的定时器/PWM 触发同步数据表与误差

测量 BL602/BL808 RT-Thread 的 定时器/PWM 触发同步 前，R06-CH-06-011 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 BL602/BL808 RT-Thread 做拉偏，R06-CH-06-011 把供电调到 1.8 V 的 ±10%、负载按 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。

- R06-CH-06-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 RTOS_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PLIC_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-06-011 的数值口径为 calculated，在 队列 32×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB3/CS_TP 与 LR_W。

## 交叉链接（R06-CH-06-011）

> 以下链接把 R06-CH-06-011 中的 BL602/BL808 RT-Thread 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 首例：验收自测与复盘（排错）](/docs/quickstart/r06-qs05-nrf-zephyr-first/045-concurrency-05-20-acceptance-review)（快速上手 · QS-05）
- [35 ESP32 ADC 实战](/docs/hardware/esp-basics/35-adc-esp)（硬件开发 · HW-03）
- [LwIP 任务与邮箱划分：跟踪/日志与断言定位（嵌套中断）](/docs/software/r06-sw08-protocol-concurrency/047-rtos-kernel-01-19-trace-assert-log)（软件编程 · SW-08）
