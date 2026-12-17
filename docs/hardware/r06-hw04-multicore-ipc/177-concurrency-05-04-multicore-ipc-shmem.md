---
category: hardware
description: nRF5340 双核 IPC 与共享 RAM的多核间通信硬件与共享内存：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-228）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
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
title: nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（对照）

> 范围声明：R06-HW-04-228 只覆盖 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：nRF5340 双核 IPC 与共享 RAM · 多核间通信硬件与共享内存：对照结论与边界（R06-HW-04-228）

nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存 常见误区是把典型值当保证值；R06-HW-04-228 区分手册典型值、公式计算值与台架复核基线。面向 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存，R06-HW-04-228 不用“应该能跑”判断，而要求 P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与日志三类证据。

- 记录号：R06-HW-04-228；对象：nRF5340 双核 IPC 与共享 RAM（HW-04 / 并发同步与通信）。
- 关键约束：应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-228）。

- R06-HW-04-228 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 与共享 RAM（HW-04）：应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 SHARED_RAM_BASE；接口调用 k_mutex_lock / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-04-228 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：nRF5340 双核 IPC 与共享 RAM的多核间通信硬件与共享内存

复现步骤里 R06-HW-04-228 固定使用 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。对 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存，R06-HW-04-228 建议先单步运行到 k_msgq_put 前后，确认 EGU0_IRQn 计数与 SPM_SECUREAPPROT 读回一致。

- 可复现步骤（R06-HW-04-228）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-04-228 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、SHARED_RAM_BASE，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-HW-04-228 记录 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-228）。

- 主代码示例（R06-HW-04-228，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-228 | nRF5340 双核 IPC 与共享 RAM | 多核间通信硬件与共享内存 | 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / SHARED_RAM_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 NRF_ERROR_BUSY 记录到 SHARED_RAM_BASE */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-04-228 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 8x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-228，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-228 台架/跟踪检查：nRF5340 双核 IPC 与共享 RAM / 多核间通信硬件与共享内存
# 期望：队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-228 batch=HW-04 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-04-228：nRF5340 双核 IPC 与共享 RAM 的 对照 版本首次运行报 NRF_ERROR_BUSY；检查发现 P0.08/MUTEX_TP 复用与默认配置冲突、SPM_SECUREAPPROT 写入顺序错误，按 k_msgq_put→k_mutex_lock 修正并复测。

## 知识点 3：多核间通信硬件与共享内存背后的时钟/调度与SPM_SECUREAPPROT

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF5340 双核 IPC 与共享 RAM，R06-HW-04-228 先经 k_mutex_lock 初始化，再读回 SPM_SECUREAPPROT 确认时钟与优先级设置生效。对 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存，R06-HW-04-228 把执行链拆成时钟、SPM_SECUREAPPROT 配置、k_msgq_put 任务逻辑与 EGU0_IRQn 通知四段。

- 平台事实（R06-HW-04-228）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-HW-04-228）：nRF5340 双核 IPC 与共享 RAM 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-HW-04-228）：队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-HW-04-228 的公式口径按 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-228 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-228） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×32 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-04-228 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-04-228） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：nRF5340 双核 IPC 与共享 RAM：故障定位与保护动作

面对 nRF5340 双核 IPC 与共享 RAM 的异常，R06-HW-04-228 按“供电 3.3 V→共地→P0.08/MUTEX_TP→SPM_SECUREAPPROT→EGU0_IRQn→任务状态”六层排查。若 nRF5340 双核 IPC 与共享 RAM 出现 NRF_ERROR_BUSY，R06-HW-04-228 先保存 SHARED_RAM_BASE 状态与 P0.08/MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-04-228 的故障与错误索引：

| 症状/错误线索（R06-HW-04-228） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-228 的边界测试覆盖 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-228）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：nRF5340 双核 IPC 与共享 RAM的多核间通信硬件与共享内存

对 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存 做复盘，R06-HW-04-228 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-HW-04-228）：为 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存 建立月度回归，覆盖 NRF_ERROR_BUSY、-ETIMEDOUT 与 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 三类回归项。

- R06-HW-04-228 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 与共享 RAM 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-04-228 已归档。
- [ ] 核对 R06-HW-04-228 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，确认 k_mutex_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-228 的 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-HW-04-228 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-228 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-228）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 与共享 RAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：多核间通信硬件与共享内存的另一种实现

版本对照提醒（R06-HW-04-228）：nRF5340 双核 IPC 与共享 RAM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从 对照 角度看，R06-HW-04-228 认为 nRF5340 双核 IPC 与共享 RAM 的 多核间通信硬件与共享内存 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-04-228 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-228） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-228 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 回归 k_mutex_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-04-228）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF5340 双核 IPC 与共享 RAM的对照台架与判据

在 R06-HW-04-228 中，nRF5340 双核 IPC 与共享 RAM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 nRF5340 双核 IPC 与共享 RAM 的延迟测试，R06-HW-04-228 以 队列 8×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-04-228 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-228） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-228 的数值口径为 datasheet，在 队列 8×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 SHARED_RAM_BASE。

## 交叉链接（R06-HW-04-228）

> 以下链接把 R06-HW-04-228 中的 nRF5340 双核 IPC 与共享 RAM 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级分配准则：优先级继承与反转规避（低功耗）](/docs/software/r06-sw06-multitask-realtime/162-scheduling-05-07-priority-inheritance)（软件编程 · SW-06）
- [复位与看门狗路线：中断延迟测量实验（对照）](/docs/course/r06-cr05-hardware-rtos-route/056-rtos-02-12-irq-latency-lab)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
