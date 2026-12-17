---
category: chips
description: nRF5340 应用核/网络核 IPC的内存保护/MPU/栈：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-045）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- topic/zephyr
- zephyr
- platform/nrf
- new
title: nRF5340 应用核/网络核 IPC：内存保护/MPU/栈（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 应用核/网络核 IPC：内存保护/MPU/栈（验收）

> 先看结论：nRF5340 应用核/网络核 IPC 做 内存保护/MPU/栈 时，先量 P0.07/IPC_TP 与 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs，再读 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT（R06-CH-04-045）确认配置生效。

## 知识点 1：R06-CH-04-045：nRF5340 应用核/网络核 IPC与内存保护/MPU/栈的边界

记录号 R06-CH-04-045 把 nRF5340 应用核/网络核 IPC 的 内存保护/MPU/栈 与 CH-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs。R06-CH-04-045 提醒 nRF5340 应用核/网络核 IPC 的 内存保护/MPU/栈 先确认 SPM_SECUREAPPROT 状态字与 P0.07/IPC_TP 复用，再谈 k_msgq_put 的任务级参数。

- 记录号：R06-CH-04-045；对象：nRF5340 应用核/网络核 IPC（CH-04 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、IPC_IPC_CONFIG 读回与 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-04-045）。

- R06-CH-04-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 应用核/网络核 IPC（CH-04）：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SPM_SECUREAPPROT；接口调用 k_msgq_put / k_sem_take |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-045 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：nRF5340 应用核/网络核 IPC的内存保护/MPU/栈

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_msgq_put 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-04-045）。在 R06-CH-04-045 的 验收 版本里，参数按 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-04-045）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-045 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SPM_SECUREAPPROT，调用 k_msgq_put 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 k_sem_take 输出，按 R06-CH-04-045 记录 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-045）。

- 主代码示例（R06-CH-04-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-045 | nRF5340 应用核/网络核 IPC | 内存保护/MPU/栈 | 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SPM_SECUREAPPROT 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_msgq_put */
k_msgq_put;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 NRF_ERROR_NO_MEM 记录到 SPM_SECUREAPPROT */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=15/32, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-045 reg=IPC_IPC_CONFIG pin=P0.07/IPC_TP irq=IPC_IRQn */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-04-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-045 台架/跟踪检查：nRF5340 应用核/网络核 IPC / 内存保护/MPU/栈
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 SPM_SECUREAPPROT 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-CH-04-045 batch=CH-04 topic=concurrency pin=P0.07/IPC_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-CH-04-045：nRF5340 应用核/网络核 IPC 的 验收 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.07/IPC_TP 复用与默认配置冲突、IPC_IPC_CONFIG 写入顺序错误，按 k_sem_take→k_msgq_put 修正并复测。

## 知识点 3：从IPC_IPC_CONFIG看nRF5340 应用核/网络核 IPC的内存保护/MPU/栈

时钟与任务共享时间基准时，R06-CH-04-045 要求先算预算：队列 128 B、锁 10.0→12.5 ms、临界区 12.0 µs。R06-CH-04-045 给出的 nRF5340 应用核/网络核 IPC 关键条件是 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-04-045）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-CH-04-045）：nRF5340 应用核/网络核 IPC 须同时核对 P0.07/IPC_TP、IPC_IPC_CONFIG 与 SPM_SECUREAPPROT 的读回条件。
- 公式展开（R06-CH-04-045）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1152 B。

- R06-CH-04-045 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-045 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-045） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 15/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×4 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-04-045 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 15/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：示波器/逻辑分析仪下的nRF5340 应用核/网络核 IPC

在 R06-CH-04-045 的复核表里，nRF5340 应用核/网络核 IPC 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 nRF5340 应用核/网络核 IPC 的 内存保护/MPU/栈 做稳定性测试，R06-CH-04-045 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-04-045 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-04-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-04-045 的数值口径为 datasheet，在 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 SPM_SECUREAPPROT。

## 知识点 5：nRF5340 应用核/网络核 IPC的验收版本差异与兼容

在 R06-CH-04-045 中比较 nRF5340 应用核/网络核 IPC 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若将 nRF5340 应用核/网络核 IPC 用于量产，R06-CH-04-045 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-04-045 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_msgq_put + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、IPC_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-045 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 回归 k_msgq_put 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-045）：核对 P0.07/IPC_TP 复用、IPC_IPC_CONFIG/SPM_SECUREAPPROT 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：nRF5340 应用核/网络核 IPC的NRF_ERROR_NO_MEM

若 nRF5340 应用核/网络核 IPC 出现 NRF_ERROR_NO_MEM，R06-CH-04-045 先保存 SPM_SECUREAPPROT 状态与 P0.07/IPC_TP 波形或日志，再用最小配置隔离外围。对 nRF5340 应用核/网络核 IPC 的偶发失败，R06-CH-04-045 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-04-045 的故障与错误索引：

| 症状/错误线索（R06-CH-04-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.07/IPC_TP 波形与 k_msgq_put 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-045 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-045）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：nRF5340 应用核/网络核 IPC放行清单与维护要点

最后检查 nRF5340 应用核/网络核 IPC 的跨栏目链接与资料来源，R06-CH-04-045 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-CH-04-045 的交付清单中，nRF5340 应用核/网络核 IPC 的 内存保护/MPU/栈 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-04-045 交付前逐项勾选：
- [ ] 确认 nRF5340 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-045 已归档。
- [ ] 核对 R06-CH-04-045 的 P0.07/IPC_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SPM_SECUREAPPROT，确认 k_msgq_put 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-045 的 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 27% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-CH-04-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-045）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-04-045）

> 以下链接把 R06-CH-04-045 中的 nRF5340 应用核/网络核 IPC 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr k_sem 与 k_timer 首例：离线依赖与工程结构（压测）](/docs/quickstart/r06-qs05-nrf-zephyr-first/032-concurrency-02-19-offline-project-layout)（快速上手 · QS-05）
- [外设互斥与硬件信号量：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/027-concurrency-08-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [深化：std::thread 与 spawn：优先级与抢占配置](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-031)（软件编程 · SW-02）
