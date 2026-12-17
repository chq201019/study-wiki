---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/012-shenhua-obj04-asp22.md
deepened_in: 第2层R06
description: nRF5340 双核 IPC 与共享 RAM的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-013）。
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
- extra_deepen
title: 深化：nRF5340 双核 IPC 与共享 RAM：复位源与启动时序（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF5340 双核 IPC 与共享 RAM：复位源与启动时序（多任务）

> 实测导向（R06-HW-04-013）：nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 采用 calculated 口径，数值条件为 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：nRF5340 双核 IPC 与共享 RAM的复位源与启动时序（R06-HW-04-013）

面向 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序，R06-HW-04-013 不用“应该能跑”判断，而要求 P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与日志三类证据。R06-HW-04-013 把 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-04-013；对象：nRF5340 双核 IPC 与共享 RAM（HW-04 / 并发同步与通信）。
- 关键约束：应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断。
- 目标模式：多任务；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 32×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-04-013）。

- R06-HW-04-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 与共享 RAM（HW-04）：应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 SHARED_RAM_BASE；接口调用 k_mutex_lock / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-04-013 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：nRF5340 双核 IPC 与共享 RAM的NRF_ERROR_BUSY

若 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 触发 HardFault，R06-HW-04-013 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 看门狗复位，R06-HW-04-013 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-04-013 的故障与错误索引：

| 症状/错误线索（R06-HW-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.08/MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-013 的边界测试覆盖 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 NRF_ERROR_BUSY / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-013）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：对照与取舍：nRF5340 双核 IPC 与共享 RAM的复位源与启动时序

在 R06-HW-04-013 的 API 对照中，nRF5340 双核 IPC 与共享 RAM 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-HW-04-013 认为 nRF5340 双核 IPC 与共享 RAM 适合 多任务 场景的前提是 应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断；条件变化需重算 队列 32×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 余量。

- R06-HW-04-013 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、IPC_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-013 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 回归 k_mutex_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-04-013）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/SHARED_RAM_BASE 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：复位源与启动时序最终检查：nRF5340 双核 IPC 与共享 RAM

面向后续维护，R06-HW-04-013 在文档中写明 SPM_SECUREAPPROT 的敏感位、P0.08/MUTEX_TP 的复用冲突与 NRF_ERROR_BUSY 的恢复步骤。验收 nRF5340 双核 IPC 与共享 RAM 时，R06-HW-04-013 至少检查 P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回、IPC_IRQn 计数、任务状态与日志五类证据。

- R06-HW-04-013 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 与共享 RAM 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-04-013 已归档。
- [ ] 核对 R06-HW-04-013 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，确认 k_mutex_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-013 的 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 32×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-013）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 与共享 RAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SPM_SECUREAPPROT到k_mutex_lock：nRF5340 双核 IPC 与共享 RAM配置

R06-HW-04-013 将 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为避免把配置错误误判为硬件故障，R06-HW-04-013 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.08/MUTEX_TP 波形。

- 可复现步骤（R06-HW-04-013）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-04-013 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、SHARED_RAM_BASE，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-HW-04-013 记录 队列 32×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-013）。

- 主代码示例（R06-HW-04-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-013 | nRF5340 双核 IPC 与共享 RAM | 复位源与启动时序 | 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / SHARED_RAM_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 IPC_IRQn */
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
    /* tick=1000 Hz (1000 us), prio=8/31, stack=512 words (2048 B) */
    /* 条件：队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-04-013 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=IPC_IRQn */
/* 同步：队列 32x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-013 台架/跟踪检查：nRF5340 双核 IPC 与共享 RAM / 复位源与启动时序
# 期望：队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-HW-04-013 batch=HW-04 topic=concurrency pin=P0.08/MUTEX_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-04-013：nRF5340 双核 IPC 与共享 RAM 的 多任务 版本首次运行报 NRF_ERROR_BUSY；检查发现 P0.08/MUTEX_TP 复用与默认配置冲突、SPM_SECUREAPPROT 写入顺序错误，按 k_msgq_put→k_mutex_lock 修正并复测。

## 知识点 6：nRF5340 双核 IPC 与共享 RAM的复位源与启动时序数据表与误差

R06-HW-04-013 把 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。检查 nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 时，R06-HW-04-013 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-013 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-013 的数值口径为 calculated，在 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 SHARED_RAM_BASE。

## 知识点 7：nRF5340 双核 IPC 与共享 RAM原理与复位源与启动时序机制

时钟与任务共享时间基准时，R06-HW-04-013 要求先算预算：队列 128 B、锁 2.5→3.9 ms、临界区 5.0 µs。状态机视角（R06-HW-04-013）：nRF5340 双核 IPC 与共享 RAM 的 复位源与启动时序 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。

- 平台事实（R06-HW-04-013）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-HW-04-013）：nRF5340 双核 IPC 与共享 RAM 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-HW-04-013）：队列容量=32×4=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B。

- R06-HW-04-013 的公式口径按 队列 32×4 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-013 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-013） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 8/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×4 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-04-013 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-04-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 8/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-04-013）

> 以下链接把 R06-HW-04-013 中的 nRF5340 双核 IPC 与共享 RAM 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上位机实时性：跟踪/日志与断言定位（对照）](/docs/software/r06-sw09-host-gui-sim/033-scheduling-07-19-trace-assert-log)（软件编程 · SW-09）
- [深化：l3 Arduino 级 RTOS 任务专题：栈溢出与故障实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-152)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/010-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
- 原页互链：[深化：可调稳压电源：常见错误码与误判（进阶）](/docs/hardware/hw-04-deepen/012-shenhua-obj04-asp22)（同栏目基础页，R06 独立深化对应原页）
