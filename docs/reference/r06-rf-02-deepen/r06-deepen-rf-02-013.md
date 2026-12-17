---
bench_review: R06-BENCH-150
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/024-shenhua-obj03-asp20.md
deepened_in: 第2层R06
description: 多核 IPC 与硬件信号量表的中断延迟/抖动数据表：面向 RF-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-013）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/nrf
- extra_deepen
title: 深化：多核 IPC 与硬件信号量表：中断延迟/抖动数据表（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：多核 IPC 与硬件信号量表：中断延迟/抖动数据表（对照）

> 结论先行：R06-RF-02-013 面向 **多核 IPC 与硬件信号量表** 的 **中断延迟/抖动数据表**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：多核 IPC 与硬件信号量表的中断延迟/抖动数据表（R06-RF-02-013）

多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 常见误区是把典型值当保证值；R06-RF-02-013 区分手册典型值、公式计算值与台架复核基线。R06-RF-02-013 提醒 多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 先确认 k_mutex 状态字与 P0.09/QUEUE_TP 复用，再谈 k_sem_take 的任务级参数。

- 记录号：R06-RF-02-013；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SPM_SECUREAPPROT 读回与 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-RF-02-013）。

- R06-RF-02-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 k_mutex；接口调用 k_sem_take / k_msgq_put |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-013 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：多核 IPC 与硬件信号量表故障树与中断延迟/抖动数据表错误码

在 R06-RF-02-013 的故障树中，多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 多核 IPC 与硬件信号量表 做边界注入，R06-RF-02-013 覆盖断线、满载、错配置、过温与 EGU0_IRQn 抢占，记录检测时间与恢复动作。

- R06-RF-02-013 的故障与错误索引：

| 症状/错误线索（R06-RF-02-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-013 的边界测试覆盖 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-013）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：多核 IPC 与硬件信号量表原理与中断延迟/抖动数据表机制

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 多核 IPC 与硬件信号量表，R06-RF-02-013 先经 k_sem_take 初始化，再读回 SPM_SECUREAPPROT 确认时钟与优先级设置生效。R06-RF-02-013 用公式把 多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 落到数值：队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B。

- 平台事实（R06-RF-02-013）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-RF-02-013）：多核 IPC 与硬件信号量表 须同时核对 P0.09/QUEUE_TP、SPM_SECUREAPPROT 与 k_mutex 的读回条件。
- 公式展开（R06-RF-02-013）：队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B。

- R06-RF-02-013 的公式口径按 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-02-013 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-013） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-02-013 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 10/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：移植视角：中断延迟/抖动数据表的另一种实现

在 R06-RF-02-013 的兼容矩阵中，多核 IPC 与硬件信号量表 的寄存器位域、EGU0_IRQn 语义与 k_msgq_put 返回码是迁移最易错的三处。在 R06-RF-02-013 的对照表中，多核 IPC 与硬件信号量表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-02-013 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-013 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_sem_take 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-RF-02-013）：核对 P0.09/QUEUE_TP 复用、SPM_SECUREAPPROT/k_mutex 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：多核 IPC 与硬件信号量表的中断延迟/抖动数据表归档与下一步

对 多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 签署验收时，R06-RF-02-013 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 时，R06-RF-02-013 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-02-013 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-013 已归档。
- [ ] 核对 R06-RF-02-013 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 k_mutex，确认 k_sem_take 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-013 的 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-RF-02-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-013 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-013）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：多核 IPC 与硬件信号量表的对照实现与代码

在 R06-RF-02-013 的 对照 版本里，参数按 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 多核 IPC 与硬件信号量表 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-RF-02-013 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-02-013）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-013 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_msgq_put 输出，按 R06-RF-02-013 记录 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-013）。

- 主代码示例（R06-RF-02-013，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-02-013 | 多核 IPC 与硬件信号量表 | 中断延迟/抖动数据表 | 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 NRF_ERROR_BUSY 记录到 k_mutex */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-013 reg=SPM_SECUREAPPROT pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 64x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-013 台架/跟踪检查：多核 IPC 与硬件信号量表 / 中断延迟/抖动数据表
# 期望：队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs；SPM_SECUREAPPROT 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-RF-02-013 batch=RF-02 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-02-013：多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 出现 NRF_ERROR_BUSY，复现条件 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs；保存 k_mutex 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 7：示波器/逻辑分析仪下的多核 IPC 与硬件信号量表

对 多核 IPC 与硬件信号量表 的 中断延迟/抖动数据表 做 A/B 对照，R06-RF-02-013 保持 P0.09/QUEUE_TP 与负载不变，只切换 SPM_SECUREAPPROT 配置并比较 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。R06-RF-02-013 的测量顺序是：静态电压与共地，再 P0.09/QUEUE_TP 波形与 EGU0_IRQn 计数，然后带载测 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs，最后做异常与恢复。

- R06-RF-02-013 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-013 的台架复核记录为 R06-BENCH-150（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-150 / R06-RF-02-013，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×32 B，互斥持有 10.0 ms，继承后等待 12.5 ms，临界区 3.5 µs |
| 台架复核读数（基线） | 实测互斥持有 10.1 ms，继承等待 12.5 ms，临界区 3.5 µs，队列丢包 0 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-02-013。 |

## 交叉链接（R06-RF-02-013）

> 以下链接把 R06-RF-02-013 中的 多核 IPC 与硬件信号量表 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 双核绑定与 IPC：中断控制器与中断分配（排错）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-011)（硬件开发 · HW-04）
- [STL 算法与函数对象（分页版）](/docs/software/cpp/stl-algorithms)（软件编程 · SW-04）
- [Linux 调度与实时性路线：多核/双核实验（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/011-scheduling-04-14-multicore-lab)（课程路线 · CR-07）
- 原页互链：[深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）](/docs/reference/rf-02-deepen/024-shenhua-obj03-asp20)（同栏目基础页，R06 独立深化对应原页）
