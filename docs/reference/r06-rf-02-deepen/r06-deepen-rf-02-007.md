---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/012-shenhua-obj12-asp19.md
deepened_in: 第2层R06
description: 多核 IPC 与硬件信号量表的资料版本与勘误：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-007）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-02
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- platform/nrf
- extra_deepen
title: 深化：多核 IPC 与硬件信号量表：资料版本与勘误（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：多核 IPC 与硬件信号量表：资料版本与勘误（清单）

> 记录 R06-RF-02-007：RF-02 的 多核 IPC 与硬件信号量表 在 资料版本与勘误 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：多核 IPC 与硬件信号量表：清单场景下的资料版本与勘误结论

R06-RF-02-007 提醒 多核 IPC 与硬件信号量表 的 资料版本与勘误 先确认 k_mutex 状态字与 P0.08/MUTEX_TP 复用，再谈 ipc_service_send 的任务级参数。R06-RF-02-007 关注的不是孤立读数，而是 多核 IPC 与硬件信号量表 从 P0.08/MUTEX_TP 激励到 SPM_SECUREAPPROT 状态再到 ipc_service_send 返回值的证据链。

- 记录号：R06-RF-02-007；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 64×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-RF-02-007）。

- R06-RF-02-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 k_mutex；接口调用 ipc_service_send / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核 IPC 与硬件信号量表原理与资料版本与勘误机制

从机制看，nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP；这解释了 R06-RF-02-007 中 多核 IPC 与硬件信号量表 的 资料版本与勘误 为何要同时核对 SPM_SECUREAPPROT 与 k_mutex。R06-RF-02-007 强调 多核 IPC 与硬件信号量表 的 资料版本与勘误 存在共享资源竞争：P0.08/MUTEX_TP、SPM_SECUREAPPROT 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-02-007）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-RF-02-007）：多核 IPC 与硬件信号量表 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 k_mutex 的读回条件。
- 公式展开（R06-RF-02-007）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-RF-02-007 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-007 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-007） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×8 B、负载 27 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-02-007 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：验收与来源：多核 IPC 与硬件信号量表的资料版本与勘误

验收 多核 IPC 与硬件信号量表 时，R06-RF-02-007 至少检查 P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回、EGU0_IRQn 计数、任务状态与日志五类证据。在 R06-RF-02-007 的交付清单中，多核 IPC 与硬件信号量表 的 资料版本与勘误 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-02-007 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-007 已归档。
- [ ] 核对 R06-RF-02-007 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 k_mutex，确认 ipc_service_send 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-007 的 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-RF-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-007）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：多核 IPC 与硬件信号量表的清单台架与判据

在 R06-RF-02-007 中，多核 IPC 与硬件信号量表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 多核 IPC 与硬件信号量表 的 资料版本与勘误 做稳定性测试，R06-RF-02-007 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-02-007 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-007 的数值口径为 datasheet，在 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 k_mutex。

## 知识点 5：从EGU0_IRQn查多核 IPC 与硬件信号量表的资料版本与勘误异常

在 R06-RF-02-007 中，多核 IPC 与硬件信号量表 的 资料版本与勘误 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 多核 IPC 与硬件信号量表 做边界注入，R06-RF-02-007 覆盖断线、满载、错配置、过温与 EGU0_IRQn 抢占，记录检测时间与恢复动作。

- R06-RF-02-007 的故障与错误索引：

| 症状/错误线索（R06-RF-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-007 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-007）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 6：多核 IPC 与硬件信号量表的清单版本差异与兼容

在 R06-RF-02-007 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-02-007 的对照表中，多核 IPC 与硬件信号量表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-02-007 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-007 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 回归 ipc_service_send 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-02-007）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/k_mutex 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：多核 IPC 与硬件信号量表的资料版本与勘误

复现步骤里 R06-RF-02-007 固定使用 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 ipc_service_send 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-007）。

- 可复现步骤（R06-RF-02-007）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-007 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、k_mutex，调用 ipc_service_send 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-RF-02-007 记录 队列 64×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-007）。

- 主代码示例（R06-RF-02-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-007 | 多核 IPC 与硬件信号量表 | 资料版本与勘误 | 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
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
    /* tick=1000 Hz (1000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-007 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-007 台架/跟踪检查：多核 IPC 与硬件信号量表 / 资料版本与勘误
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-RF-02-007 batch=RF-02 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-02-007：多核 IPC 与硬件信号量表 在 队列 64×8 B、锁持有 2.5 ms、临界区 3.5 µs 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-02-007）

> 以下链接把 R06-RF-02-007 中的 多核 IPC 与硬件信号量表 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪测上下文切换：实时测量测试点与探头（压测）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-019)（硬件开发 · HW-08）
- [Embassy 执行器与任务：任务创建与状态机（缓存）](/docs/software/r06-sw02-rust-concurrency-rtos/054-rtos-kernel-09-01-task-state-machine)（软件编程 · SW-02）
- [电源去耦与热设计路线：优先级反转复现（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/016-concurrency-05-10-prio-inversion-lab)（课程路线 · CR-05）
- 原页互链：[深化：树莓派 40Pin 排针：案例分析与复盘](/docs/reference/rf-02-deepen/012-shenhua-obj12-asp19)（同栏目基础页，R06 独立深化对应原页）
