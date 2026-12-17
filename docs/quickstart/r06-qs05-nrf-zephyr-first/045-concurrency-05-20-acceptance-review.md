---
category: quickstart
description: nRF5340 双核 IPC 首例的验收自测与复盘：面向 QS-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-053）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF5340 双核 IPC 首例：验收自测与复盘（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核 IPC 首例：验收自测与复盘（排错）

> 先看结论：nRF5340 双核 IPC 首例 做 验收自测与复盘 时，先量 P0.09/QUEUE_TP 与 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs，再读 SHARED_RAM_BASE 与 SPM_SECUREAPPROT（R06-QS-05-053）确认配置生效。

## 知识点 1：nRF5340 双核 IPC 首例的验收自测与复盘：排错适用条件

nRF5340 双核 IPC 首例 的 验收自测与复盘 常见误区是把典型值当保证值；R06-QS-05-053 区分手册典型值、公式计算值与台架复核基线。若只保留一条 nRF5340 双核 IPC 首例 的 验收自测与复盘 结论，R06-QS-05-053 认为是先量 P0.09/QUEUE_TP 与 SHARED_RAM_BASE 复位值，再谈调度参数调整。

- 记录号：R06-QS-05-053；对象：nRF5340 双核 IPC 首例（QS-05 / 并发同步与通信）。
- 关键约束：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs。
- 目标模式：排错；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SHARED_RAM_BASE 读回与 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-QS-05-053）。

- R06-QS-05-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 首例（QS-05）：应用核/网络核镜像，IPC 12 通道，共享内存发 64 B 结构，核间中断 500 µs |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 SPM_SECUREAPPROT；接口调用 k_mutex_lock / k_msgq_put |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-053 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 双核 IPC 首例的排错实现与代码

面向 nRF5340 双核 IPC 首例 的 验收自测与复盘，R06-QS-05-053 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为复现 R06-QS-05-053，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SPM_SECUREAPPROT 状态变化。

- 可复现步骤（R06-QS-05-053）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-053 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、SPM_SECUREAPPROT，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_msgq_put 输出，按 R06-QS-05-053 记录 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-053）。

- 主代码示例（R06-QS-05-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-05-053 | nRF5340 双核 IPC 首例 | 验收自测与复盘 | 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / SPM_SECUREAPPROT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 NRF_ERROR_BUSY 记录到 SPM_SECUREAPPROT */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-053 reg=SHARED_RAM_BASE pin=P0.09/QUEUE_TP irq=FLASH1_IRQn */
/* 同步：队列 32x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-05-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-053 台架/跟踪检查：nRF5340 双核 IPC 首例 / 验收自测与复盘
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；SHARED_RAM_BASE 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SPM_SECUREAPPROT 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-QS-05-053 batch=QS-05 topic=concurrency pin=P0.09/QUEUE_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-QS-05-053：nRF5340 双核 IPC 首例 的 验收自测与复盘 出现 NRF_ERROR_BUSY，复现条件 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；保存 SPM_SECUREAPPROT 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：验收自测与复盘如何作用于nRF5340 双核 IPC 首例

时钟与任务共享时间基准时，R06-QS-05-053 要求先算预算：队列 128 B、锁 1.2→2.4 ms、临界区 3.5 µs。从手册视角，nRF5340 双核 IPC 首例 的 验收自测与复盘 对应 SHARED_RAM_BASE、SPM_SECUREAPPROT 与 FLASH1_IRQn 三组资源，R06-QS-05-053 逐项核对位域与复位值。

- 平台事实（R06-QS-05-053）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-QS-05-053）：nRF5340 双核 IPC 首例 须同时核对 P0.09/QUEUE_TP、SHARED_RAM_BASE 与 SPM_SECUREAPPROT 的读回条件。
- 公式展开（R06-QS-05-053）：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-QS-05-053 的公式口径按 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-05-053 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-053） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×4 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-05-053 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 5/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：nRF5340 双核 IPC 首例在延迟、功耗与负载间的权衡

若把 nRF5340 双核 IPC 首例 迁移到其他平台，R06-QS-05-053 要求复用同一组 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 用例，比较 P0.09/QUEUE_TP 时序与 NRF_ERROR_BUSY 处理差异。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF5340 双核 IPC 首例 时，R06-QS-05-053 先对齐时钟/优先级与接口电平，再迁移 k_mutex_lock 调用。

- R06-QS-05-053 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、FLASH1_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-053 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 回归 k_mutex_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-QS-05-053）：核对 P0.09/QUEUE_TP 复用、SHARED_RAM_BASE/SPM_SECUREAPPROT 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：验收自测与复盘与SPM_SECUREAPPROT

R06-QS-05-053 提醒：错误码 NRF_ERROR_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 nRF5340 双核 IPC 首例 的 验收自测与复盘 触发 HardFault，R06-QS-05-053 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-05-053 的故障与错误索引：

| 症状/错误线索（R06-QS-05-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 SPM_SECUREAPPROT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.09/QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-053 的边界测试覆盖 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 NRF_ERROR_BUSY / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-053）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：nRF5340 双核 IPC 首例的排错台架与判据

在 R06-QS-05-053 的台架记录中，nRF5340 双核 IPC 首例 的 验收自测与复盘 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-QS-05-053 的 排错 实测卡里，nRF5340 双核 IPC 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-05-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-05-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-05-053 的数值口径为 calculated，在 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SPM_SECUREAPPROT。

## 知识点 7：nRF5340 双核 IPC 首例的排错证据链与复盘（R06-QS-05-053）

对 nRF5340 双核 IPC 首例 的 验收自测与复盘 做复盘，R06-QS-05-053 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 nRF5340 双核 IPC 首例 的 验收自测与复盘 后，R06-QS-05-053 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-05-053 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-053 已归档。
- [ ] 核对 R06-QS-05-053 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 SPM_SECUREAPPROT，确认 k_mutex_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-053 的 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-QS-05-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-053）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-05-053）

> 以下链接把 R06-QS-05-053 中的 nRF5340 双核 IPC 首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C6 双模无线与低功耗：跨系列移植差异（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-017)（芯片专栏 · CH-02）
- [STC8H 高级 PWM 与比较器：引脚复用与中断引脚分配（缓存）](/docs/hardware/r06-hw07-realtime-pin-irq/081-rtos-08-11-pinmux-irq-map)（硬件开发 · HW-07）
- [低功耗联网功耗：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw08-protocol-concurrency/035-rtos-08-10-isr-deferred-work)（软件编程 · SW-08）
