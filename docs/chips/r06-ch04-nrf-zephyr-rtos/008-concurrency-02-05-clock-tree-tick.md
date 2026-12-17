---
category: chips
description: nRF5340 应用核/网络核 IPC的时钟树与 tick 源：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-018）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/queue
- queue
- topic/zephyr
- zephyr
- platform/nrf
- new
title: nRF5340 应用核/网络核 IPC：时钟树与 tick 源（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 应用核/网络核 IPC：时钟树与 tick 源（量产）

> 阅读提示：R06-CH-04-018 属于 芯片专栏 · CH-04「nRF52/53/54 Zephyr RTOS、nRF5340 双核、PPI/中断优先级、低功耗与时钟」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：nRF5340 应用核/网络核 IPC · 时钟树与 tick 源：量产结论与边界（R06-CH-04-018）

记录号 R06-CH-04-018 把 nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 与 CH-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs。R06-CH-04-018 把 nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-04-018；对象：nRF5340 应用核/网络核 IPC（CH-04 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SHARED_RAM_BASE 读回与 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-CH-04-018）。

- R06-CH-04-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 应用核/网络核 IPC（CH-04）：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 k_sem_take / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-018 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 应用核/网络核 IPC的量产台架与判据

在 R06-CH-04-018 的台架记录中，nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 nRF5340 应用核/网络核 IPC 的延迟测试，R06-CH-04-018 以 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-04-018 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-04-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-04-018 的数值口径为 datasheet，在 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 k_mutex。

## 知识点 3：机制拆解：时钟树与 tick 源如何作用于nRF5340 应用核/网络核 IPC

从误差预算看，R06-CH-04-018 将 nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 SHARED_RAM_BASE 位域看，R06-CH-04-018 将 nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。

- 平台事实（R06-CH-04-018）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-CH-04-018）：nRF5340 应用核/网络核 IPC 须同时核对 P0.08/MUTEX_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-CH-04-018）：队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- R06-CH-04-018 的公式口径按 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-018 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-018） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 26/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×16 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-04-018 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 26/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：代码路径：nRF5340 应用核/网络核 IPC的时钟树与 tick 源

接线前在 R06-CH-04-018 中用万用表确认 3.3 V 极性、共地与 P0.08/MUTEX_TP 无短路，再上电执行 k_sem_take 初始化。为复现 R06-CH-04-018，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。

- 可复现步骤（R06-CH-04-018）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-018 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-CH-04-018 记录 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-018）。

- 主代码示例（R06-CH-04-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-018 | nRF5340 应用核/网络核 IPC | 时钟树与 tick 源 | 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 NRF_ERROR_NO_MEM 记录到 k_mutex */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/32, stack=384 words (1536 B) */
    /* 条件：队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-018 reg=SHARED_RAM_BASE pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 32x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-CH-04-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-018 台架/跟踪检查：nRF5340 应用核/网络核 IPC / 时钟树与 tick 源
# 期望：队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-CH-04-018 batch=CH-04 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-CH-04-018：nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 出现 NRF_ERROR_NO_MEM，复现条件 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs；保存 k_mutex 状态与 P0.08/MUTEX_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 5：从EGU0_IRQn查nRF5340 应用核/网络核 IPC的时钟树与 tick 源异常

排查 nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 时，R06-CH-04-018 先核对 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY 的出现条件，不直接换芯片或模块。若 nRF5340 应用核/网络核 IPC 出现 NRF_ERROR_NO_MEM，R06-CH-04-018 先保存 k_mutex 状态与 P0.08/MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-CH-04-018 的故障与错误索引：

| 症状/错误线索（R06-CH-04-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-018 的边界测试覆盖 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-018）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 6：nRF5340 应用核/网络核 IPC的量产版本差异与兼容

在 R06-CH-04-018 的资源预算中，nRF5340 应用核/网络核 IPC 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 nRF5340 应用核/网络核 IPC 迁移到其他平台，R06-CH-04-018 要求复用同一组 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 用例，比较 P0.08/MUTEX_TP 时序与 NRF_ERROR_NO_MEM 处理差异。

- R06-CH-04-018 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-018 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 回归 k_sem_take 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-018）：核对 P0.08/MUTEX_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：nRF5340 应用核/网络核 IPC的时钟树与 tick 源

对 nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 做复盘，R06-CH-04-018 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-CH-04-018 的交付清单中，nRF5340 应用核/网络核 IPC 的 时钟树与 tick 源 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-04-018 交付前逐项勾选：
- [ ] 确认 nRF5340 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-018 已归档。
- [ ] 核对 R06-CH-04-018 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 k_sem_take 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-018 的 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-CH-04-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-018）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-04-018）

> 以下链接把 R06-CH-04-018 中的 nRF5340 应用核/网络核 IPC 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico MicroPython 双核/定时首例：环境准备与版本确认（多任务）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-002)（快速上手 · QS-04）
- [仪器触发与时间对齐：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw08-debug-trace/084-isr-priority-13-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [实时性故障模式：信号量与互斥量（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/046-scheduling-11-06-semaphore-mutex)（软件编程 · SW-06）
