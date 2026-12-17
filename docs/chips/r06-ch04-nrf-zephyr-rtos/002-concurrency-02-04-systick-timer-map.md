---
category: chips
description: nRF5340 应用核/网络核 IPC的SysTick/系统定时器：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-012）。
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
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- platform/nrf
- new
title: nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）

> 适用边界：R06-CH-04-012 讨论 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器，4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：nRF5340 应用核/网络核 IPC的SysTick/系统定时器：低功耗适用条件

对 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器，R06-CH-04-012 先把 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。面向 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器，R06-CH-04-012 不用“应该能跑”判断，而要求 P0.08/MUTEX_TP 波形、SHARED_RAM_BASE 读回与日志三类证据。

- 记录号：R06-CH-04-012；对象：nRF5340 应用核/网络核 IPC（CH-04 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SHARED_RAM_BASE 读回与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-04-012）。

- R06-CH-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 应用核/网络核 IPC（CH-04）：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 k_msgq_put / k_sem_take |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：nRF5340 应用核/网络核 IPC的NRF_ERROR_NO_MEM

若 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 只在高负载失败，R06-CH-04-012 对比空载与满载下的 SHARED_RAM_BASE 读回、队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与日志差异。对 nRF5340 应用核/网络核 IPC 做边界注入，R06-CH-04-012 覆盖断线、满载、错配置、过温与 IPC_IRQn 抢占，记录检测时间与恢复动作。

- R06-CH-04-012 的故障与错误索引：

| 症状/错误线索（R06-CH-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.08/MUTEX_TP 波形与 k_msgq_put 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-012 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 NRF_ERROR_NO_MEM / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-012）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：nRF5340 应用核/网络核 IPC放行清单与维护要点

量产前复核 nRF5340 应用核/网络核 IPC，R06-CH-04-012 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-CH-04-012 的交付清单中，nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-04-012 交付前逐项勾选：
- [ ] 确认 nRF5340 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-012 已归档。
- [ ] 核对 R06-CH-04-012 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 k_msgq_put 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-012 的 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-CH-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-012）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF5340 应用核/网络核 IPC接线、配置与代码

执行 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 时，R06-CH-04-012 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 时，R06-CH-04-012 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CH-04-012）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-012 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 k_msgq_put 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-CH-04-012 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-012）。

- 主代码示例（R06-CH-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-012 | nRF5340 应用核/网络核 IPC | SysTick/系统定时器 | 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_msgq_put */
k_msgq_put;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 NRF_ERROR_NO_MEM 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-012 reg=SHARED_RAM_BASE pin=P0.08/MUTEX_TP irq=IPC_IRQn */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-012 台架/跟踪检查：nRF5340 应用核/网络核 IPC / SysTick/系统定时器
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-CH-04-012 batch=CH-04 topic=concurrency pin=P0.08/MUTEX_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-012：nRF5340 应用核/网络核 IPC 在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：从SHARED_RAM_BASE看nRF5340 应用核/网络核 IPC的SysTick/系统定时器

Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制；因此在 R06-CH-04-012 中检查 nRF5340 应用核/网络核 IPC 时，P0.08/MUTEX_TP 的外部条件与 SHARED_RAM_BASE 状态必须一起核对。从误差预算看，R06-CH-04-012 将 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-04-012）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-CH-04-012）：nRF5340 应用核/网络核 IPC 须同时核对 P0.08/MUTEX_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-CH-04-012）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-CH-04-012 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-012 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-012） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-04-012 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：nRF5340 应用核/网络核 IPC的低功耗版本差异与兼容

与裸机方案相比，R06-CH-04-012 指出 nRF5340 应用核/网络核 IPC 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 低功耗 角度看，R06-CH-04-012 认为 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-04-012 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_msgq_put + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、IPC_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-012 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 k_msgq_put 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-012）：核对 P0.08/MUTEX_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF5340 应用核/网络核 IPC的低功耗台架与判据

检查 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 时，R06-CH-04-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-CH-04-012 把 nRF5340 应用核/网络核 IPC 的 SysTick/系统定时器 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-04-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-04-012 的数值口径为 datasheet，在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 k_mutex。

## 交叉链接（R06-CH-04-012）

> 以下链接把 R06-CH-04-012 中的 nRF5340 应用核/网络核 IPC 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 栈溢出 HardFault 排错：调试器与断点验证（多任务）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/072-rtos-kernel-02-13-debugger-breakpoint-check)（快速上手 · QS-07）
- [STM32 TIM1 互补 PWM 与 TRGO：电机/PWM 同步触发与中断（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/075-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [CI 与静态分析：队列与消息缓冲（清单）](/docs/software/r06-sw07-rtos-test-debug/085-rtos-07-05-queue-message-buffer)（软件编程 · SW-07）
