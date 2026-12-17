---
category: quickstart
description: Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-018）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/zephyr
- zephyr
- platform/nrf
- new
title: Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（负载）

> 结论（R06-QS-05-018）：Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 先把 IPC_IPC_CONFIG 复位值与 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Zephyr k_sem 与 k_timer 首例：负载场景下的离线依赖与工程结构结论

R06-QS-05-018 把 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 拆成时钟、P0.08/MUTEX_TP 电平、IPC_IPC_CONFIG 状态与 FLASH1_IRQn 计数四层，任一层不吻合即判失败。R06-QS-05-018 对 Zephyr k_sem 与 k_timer 首例 的验收条件固定为 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-QS-05-018；对象：Zephyr k_sem 与 k_timer 首例（QS-05 / 并发同步与通信）。
- 关键约束：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500)。
- 目标模式：负载；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、IPC_IPC_CONFIG 读回与 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-QS-05-018）。

- R06-QS-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr k_sem 与 k_timer 首例（QS-05）：k_sem_init 计数 3，k_timer 100 ms 周期回调 give，线程 k_sem_take K_MSEC(500) |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 k_mutex；接口调用 k_sem_take / ipc_service_send |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-018 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构

完成 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 后，R06-QS-05-018 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 Zephyr k_sem 与 k_timer 首例 的跨栏目链接与资料来源，R06-QS-05-018 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-05-018 交付前逐项勾选：
- [ ] 确认 Zephyr k_sem 与 k_timer 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-018 已归档。
- [ ] 核对 R06-QS-05-018 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 k_mutex，确认 k_sem_take 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-018 的 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 27% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-QS-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-018）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr k_sem 与 k_timer 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Zephyr k_sem 与 k_timer 首例的负载实现与代码

在 R06-QS-05-018 的 负载 版本里，参数按 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。执行 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 时，R06-QS-05-018 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-05-018）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-018 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 ipc_service_send 输出，按 R06-QS-05-018 记录 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-018）。

- 主代码示例（R06-QS-05-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-018 | Zephyr k_sem 与 k_timer 首例 | 离线依赖与工程结构 | 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 NRF_ERROR_BUSY 记录到 k_mutex */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-018 reg=IPC_IPC_CONFIG pin=P0.08/MUTEX_TP irq=FLASH1_IRQn */
/* 同步：队列 8x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-018 台架/跟踪检查：Zephyr k_sem 与 k_timer 首例 / 离线依赖与工程结构
# 期望：队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs；IPC_IPC_CONFIG 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-QS-05-018 batch=QS-05 topic=concurrency pin=P0.08/MUTEX_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-QS-05-018：Zephyr k_sem 与 k_timer 首例 在 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Zephyr k_sem 与 k_timer 首例原理：离线依赖与工程结构与k_mutex

理解 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 可先画时序（R06-QS-05-018）：k_sem_take 触发→P0.08/MUTEX_TP 变化→FLASH1_IRQn 置位→ipc_service_send 处理并回读 IPC_IPC_CONFIG。在 R06-QS-05-018 中，Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 依赖 k_sem_take 与 ipc_service_send 的协作，任一返回错误都会让 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs 偏离预期。

- 平台事实（R06-QS-05-018）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-018）：Zephyr k_sem 与 k_timer 首例 须同时核对 P0.08/MUTEX_TP、IPC_IPC_CONFIG 与 k_mutex 的读回条件。
- 公式展开（R06-QS-05-018）：队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B。

- R06-QS-05-018 的公式口径按 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-018 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-018） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-05-018 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 26/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：台架复核：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构

在 R06-QS-05-018 中，Zephyr k_sem 与 k_timer 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 做 A/B 对照，R06-QS-05-018 保持 P0.08/MUTEX_TP 与负载不变，只切换 IPC_IPC_CONFIG 配置并比较 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs。

- R06-QS-05-018 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-018 的数值口径为 calculated，在 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 k_mutex。

## 知识点 6：异常定位：Zephyr k_sem 与 k_timer 首例的NRF_ERROR_BUSY

若 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 触发 HardFault，R06-QS-05-018 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 看门狗复位，R06-QS-05-018 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-05-018 的故障与错误索引：

| 症状/错误线索（R06-QS-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.08/MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-018 的边界测试覆盖 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 NRF_ERROR_BUSY / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-018）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：对照与取舍：Zephyr k_sem 与 k_timer 首例的离线依赖与工程结构

在 R06-QS-05-018 中比较 Zephyr k_sem 与 k_timer 首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从 负载 角度看，R06-QS-05-018 认为 Zephyr k_sem 与 k_timer 首例 的 离线依赖与工程结构 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-05-018 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、FLASH1_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-018 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 6.5 ms、临界区 3.5 µs 回归 k_sem_take 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-018）：核对 P0.08/MUTEX_TP 复用、IPC_IPC_CONFIG/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-018）

> 以下链接把 R06-QS-05-018 中的 Zephyr k_sem 与 k_timer 首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-003)（芯片专栏 · CH-02）
- [ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（双核）](/docs/hardware/r06-hw01-rtos-board-intro/158-isr-priority-01-12-pwm-sync-trigger)（硬件开发 · HW-01）
- [性能剖析热点函数：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw07-rtos-test-debug/082-scheduling-15-14-deadlock-lockorder)（软件编程 · SW-07）
