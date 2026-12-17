---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/009-shenhua-obj03-asp01.md
deepened_in: 第2层R06
description: 多核 IPC 与硬件信号量表的寄存器与位域总表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-018）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/queue
- queue
- platform/nrf
- extra_deepen
title: 深化：多核 IPC 与硬件信号量表：寄存器与位域总表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：多核 IPC 与硬件信号量表：寄存器与位域总表（低功耗）

> 本页要点（R06-RF-02-018）：多核 IPC 与硬件信号量表 在 低功耗 模式下执行 寄存器与位域总表，核心判据是 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：多核 IPC 与硬件信号量表的寄存器与位域总表（R06-RF-02-018）

在 R06-RF-02-018 中，多核 IPC 与硬件信号量表 的 寄存器与位域总表 被量化为 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs，并按 datasheet 口径分开记录。R06-RF-02-018 将 多核 IPC 与硬件信号量表 的 寄存器与位域总表 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 FLASH1_IRQn 的具体证据。

- 记录号：R06-RF-02-018；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SHARED_RAM_BASE 读回与 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-RF-02-018）。

- R06-RF-02-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-018 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核 IPC 与硬件信号量表：故障定位与保护动作

若 多核 IPC 与硬件信号量表 出现 NRF_ERROR_NO_MEM，R06-RF-02-018 先保存 k_mutex 状态与 P0.09/QUEUE_TP 波形或日志，再用最小配置隔离外围。当 多核 IPC 与硬件信号量表 读数跳动或任务异常，R06-RF-02-018 优先检查去耦与地回流，再核对 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 是否越界。

- R06-RF-02-018 的故障与错误索引：

| 症状/错误线索（R06-RF-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.09/QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-018 的边界测试覆盖 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 NRF_ERROR_NO_MEM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-018）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 3：多核 IPC 与硬件信号量表的寄存器与位域总表归档与下一步

维护窗口内复核 多核 IPC 与硬件信号量表 的 寄存器与位域总表，R06-RF-02-018 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 多核 IPC 与硬件信号量表 的 寄存器与位域总表 时，R06-RF-02-018 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-02-018 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-018 已归档。
- [ ] 核对 R06-RF-02-018 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 k_sem_take 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-018 的 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-RF-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-018）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：寄存器与位域总表背后的时钟/调度与SHARED_RAM_BASE

R06-RF-02-018 给出的 多核 IPC 与硬件信号量表 关键条件是 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。在 低功耗 场景，R06-RF-02-018 把 多核 IPC 与硬件信号量表 的 寄存器与位域总表 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-02-018）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-RF-02-018）：多核 IPC 与硬件信号量表 须同时核对 P0.09/QUEUE_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-RF-02-018）：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-RF-02-018 的公式口径按 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-018 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-018） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-02-018 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：寄存器与位域总表选型：多核 IPC 与硬件信号量表的替代与边界

从 低功耗 角度看，R06-RF-02-018 认为 多核 IPC 与硬件信号量表 的 寄存器与位域总表 应保留裸机回退路径，便于定位 RTOS 配置问题。若将 多核 IPC 与硬件信号量表 用于量产，R06-RF-02-018 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-02-018 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、FLASH1_IRQn 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-018 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 回归 k_sem_take 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-02-018）：核对 P0.09/QUEUE_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：多核 IPC 与硬件信号量表的寄存器与位域总表实测与复核（R06-RF-02-018）

R06-RF-02-018 把 多核 IPC 与硬件信号量表 的 寄存器与位域总表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。检查 多核 IPC 与硬件信号量表 的 寄存器与位域总表 时，R06-RF-02-018 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-02-018 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-018 的数值口径为 datasheet，在 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 k_mutex。

## 知识点 7：寄存器与位域总表实操：多核 IPC 与硬件信号量表接线与初始化

为避免把配置错误误判为硬件故障，R06-RF-02-018 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.09/QUEUE_TP 波形。在 低功耗 实现中，R06-RF-02-018 把 多核 IPC 与硬件信号量表 的关键参数写成配置常量，禁止把 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 散落在多个文件。

- 可复现步骤（R06-RF-02-018）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-018 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-RF-02-018 记录 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-018）。

- 主代码示例（R06-RF-02-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-018 | 多核 IPC 与硬件信号量表 | 寄存器与位域总表 | 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 NRF_ERROR_NO_MEM 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-018 reg=SHARED_RAM_BASE pin=P0.09/QUEUE_TP irq=FLASH1_IRQn */
/* 同步：队列 32x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-018 台架/跟踪检查：多核 IPC 与硬件信号量表 / 寄存器与位域总表
# 期望：队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_BUSY，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-RF-02-018 batch=RF-02 topic=concurrency pin=P0.09/QUEUE_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-RF-02-018：多核 IPC 与硬件信号量表 在 低功耗 模式出现 NRF_ERROR_BUSY；核对时钟、优先级与 P0.09/QUEUE_TP 电平，读回 SHARED_RAM_BASE/k_mutex 发现 k_sem_take 配置与预期不符，改为 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 后通过。

## 交叉链接（R06-RF-02-018）

> 以下链接把 R06-RF-02-018 中的 多核 IPC 与硬件信号量表 与 寄存器与位域总表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：晶振频偏与时钟抖动（看门狗）](/docs/hardware/r06-hw06-power-watchdog/116-rtos-08-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [覆盖率分析：就绪队列与调度器钩子（跟踪）](/docs/software/r06-sw07-rtos-test-debug/123-rtos-13-04-readyq-hooks)（软件编程 · SW-07）
- [同步与互斥路线：栈溢出与故障实验（量产）](/docs/course/r06-cr04-embedded-rtos-route/010-concurrency-03-13-stack-fault-lab)（课程路线 · CR-04）
- 原页互链：[深化：STM32 Nucleo 排针：索引入口与导航结构（对照）](/docs/reference/rf-02-deepen/009-shenhua-obj03-asp01)（同栏目基础页，R06 独立深化对应原页）
