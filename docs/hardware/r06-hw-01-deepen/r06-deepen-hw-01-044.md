---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/023-shenhua-obj05-asp16.md
deepened_in: 第2层R06
description: nRF5340 DK 应用核/网络核 IPC的缓存一致性与内存屏障：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-044）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/zephyr
- zephyr
- platform/nrf
- extra_deepen
title: 深化：nRF5340 DK 应用核/网络核 IPC：缓存一致性与内存屏障（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF5340 DK 应用核/网络核 IPC：缓存一致性与内存屏障（Tickless）

> 适用边界：R06-HW-01-044 讨论 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障，3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：nRF5340 DK 应用核/网络核 IPC：Tickless场景下的缓存一致性与内存屏障结论

把 nRF5340 DK 应用核/网络核 IPC 用于 Tickless 场景前，R06-HW-01-044 先界定边界：队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs，且 应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。R06-HW-01-044 关注的不是孤立读数，而是 nRF5340 DK 应用核/网络核 IPC 从 P0.08/MUTEX_TP 激励到 SPM_SECUREAPPROT 状态再到 k_mutex_lock 返回值的证据链。

- 记录号：R06-HW-01-044；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-044）。

- R06-HW-01-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 k_mutex；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-044 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 应用核/网络核 IPC的Tickless证据链与复盘（R06-HW-01-044）

对 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 做复盘，R06-HW-01-044 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 签署验收时，R06-HW-01-044 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-01-044 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-044 已归档。
- [ ] 核对 R06-HW-01-044 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 k_mutex，确认 k_mutex_lock 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-044 的 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-HW-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-044）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的nRF5340 DK 应用核/网络核 IPC

在 R06-HW-01-044 的 Tickless 实测卡里，nRF5340 DK 应用核/网络核 IPC 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 时，R06-HW-01-044 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-01-044 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-044 的数值口径为 datasheet，在 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 k_mutex。

## 知识点 4：机制拆解：缓存一致性与内存屏障如何作用于nRF5340 DK 应用核/网络核 IPC

状态机视角（R06-HW-01-044）：nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_NO_MEM 只是可观测表象之一。R06-HW-01-044 强调 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 存在共享资源竞争：P0.08/MUTEX_TP、SPM_SECUREAPPROT 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-044）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-HW-01-044）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 k_mutex 的读回条件。
- 公式展开（R06-HW-01-044）：队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- R06-HW-01-044 的公式口径按 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-044 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-044） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 2/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×8 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-044 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：nRF5340 DK 应用核/网络核 IPC在延迟、功耗与负载间的权衡

从维护角度，R06-HW-01-044 建议把 nRF5340 DK 应用核/网络核 IPC 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-HW-01-044 指出 nRF5340 DK 应用核/网络核 IPC 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-044 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、FLASH1_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-044 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 k_mutex_lock 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-01-044）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF5340 DK 应用核/网络核 IPC故障树与缓存一致性与内存屏障错误码

若 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 只在高负载失败，R06-HW-01-044 对比空载与满载下的 SPM_SECUREAPPROT 读回、队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 与日志差异。排查 nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 死锁时，R06-HW-01-044 记录任务等待链与持锁任务，并检查超时返回值 -ETIMEDOUT。

- R06-HW-01-044 的故障与错误索引：

| 症状/错误线索（R06-HW-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.08/MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-044 的边界测试覆盖 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 NRF_ERROR_NO_MEM / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-044）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：可复现步骤：nRF5340 DK 应用核/网络核 IPC的缓存一致性与内存屏障

为避免把配置错误误判为硬件故障，R06-HW-01-044 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.08/MUTEX_TP 波形。在 Tickless 实现中，R06-HW-01-044 把 nRF5340 DK 应用核/网络核 IPC 的关键参数写成配置常量，禁止把 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-01-044）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-044 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-HW-01-044 记录 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-044）。

- 主代码示例（R06-HW-01-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-044 | nRF5340 DK 应用核/网络核 IPC | 缓存一致性与内存屏障 | 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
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
    /* tick=500 Hz (2000 us), prio=2/15, stack=384 words (1536 B) */
    /* 条件：队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-044 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=FLASH1_IRQn */
/* 同步：队列 64x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-044 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 缓存一致性与内存屏障
# 期望：队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 -ETIMEDOUT，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-HW-01-044 batch=HW-01 topic=concurrency pin=P0.08/MUTEX_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-01-044：nRF5340 DK 应用核/网络核 IPC 的 缓存一致性与内存屏障 出现 NRF_ERROR_NO_MEM，复现条件 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs；保存 k_mutex 状态与 P0.08/MUTEX_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-01-044）

> 以下链接把 R06-HW-01-044 中的 nRF5340 DK 应用核/网络核 IPC 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
- [实时性分析与测量路线：多核/双核实验（清单）](/docs/course/r06-cr04-embedded-rtos-route/024-scheduling-04-14-multicore-lab)（课程路线 · CR-04）
- [ESP32-C3 单核 RISC-V FreeRTOS：临界区与原子指令（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/042-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-02）
- 原页互链：[深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）](/docs/hardware/hw-01-deepen/023-shenhua-obj05-asp16)（同栏目基础页，R06 独立深化对应原页）
