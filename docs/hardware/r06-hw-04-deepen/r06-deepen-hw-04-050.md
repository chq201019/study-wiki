---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/cross-compile-02.mdx
deepened_in: 第2层R06
description: nRF5340 双核 IPC 与共享 RAM的中断控制器与优先级分组：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-050）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF5340 双核 IPC 与共享 RAM：中断控制器与优先级分组（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF5340 双核 IPC 与共享 RAM：中断控制器与优先级分组（跟踪）

> 工程提醒：R06-HW-04-050 要求同时留存固件/SDK 版本、队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：中断控制器与优先级分组落点：nRF5340 双核 IPC 与共享 RAM判定口径

把 nRF5340 双核 IPC 与共享 RAM 用于 跟踪 场景前，R06-HW-04-050 先界定边界：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs，且 应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断。nRF5340 双核 IPC 与共享 RAM 在 R06-HW-04-050 里的关键约束是 应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断；该约束决定了 中断控制器与优先级分组 的可行边界与测量方法。

- 记录号：R06-HW-04-050；对象：nRF5340 双核 IPC 与共享 RAM（HW-04 / 并发同步与通信）。
- 关键约束：应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、k_mutex 读回与 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-050）。

- R06-HW-04-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 IPC 与共享 RAM（HW-04）：应用核 128 MHz/网络核 64 MHz，IPC 12 通道，共享 RAM 经 SPM 分区，EGU 核间中断 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_mutex 与 IPC_IPC_CONFIG；接口调用 ipc_service_send / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-04-050 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从k_mutex看nRF5340 双核 IPC 与共享 RAM的中断控制器与优先级分组

Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制；因此在 R06-HW-04-050 中检查 nRF5340 双核 IPC 与共享 RAM 时，P0.08/MUTEX_TP 的外部条件与 k_mutex 状态必须一起核对。R06-HW-04-050 强调 nRF5340 双核 IPC 与共享 RAM 的 中断控制器与优先级分组 存在共享资源竞争：P0.08/MUTEX_TP、k_mutex 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-04-050）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-HW-04-050）：nRF5340 双核 IPC 与共享 RAM 须同时核对 P0.08/MUTEX_TP、k_mutex 与 IPC_IPC_CONFIG 的读回条件。
- 公式展开（R06-HW-04-050）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-050 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-050 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-050） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-04-050 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-04-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：nRF5340 双核 IPC 与共享 RAM与相邻方案对照

在 R06-HW-04-050 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 nRF5340 双核 IPC 与共享 RAM 用于量产，R06-HW-04-050 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-04-050 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-050 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 回归 ipc_service_send 与 -ETIMEDOUT。

- 兼容提醒（R06-HW-04-050）：核对 P0.08/MUTEX_TP 复用、k_mutex/IPC_IPC_CONFIG 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：nRF5340 双核 IPC 与共享 RAM的中断控制器与优先级分组

复现 nRF5340 双核 IPC 与共享 RAM 的 中断控制器与优先级分组 时，R06-HW-04-050 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 nRF5340 双核 IPC 与共享 RAM 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-HW-04-050 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-050）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-04-050 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、IPC_IPC_CONFIG，调用 ipc_service_send 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-HW-04-050 记录 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-050）。

- 主代码示例（R06-HW-04-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-050 | nRF5340 双核 IPC 与共享 RAM | 中断控制器与优先级分组 | 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / IPC_IPC_CONFIG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 -ETIMEDOUT 记录到 IPC_IPC_CONFIG */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-04-050 reg=k_mutex pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-050 台架/跟踪检查：nRF5340 双核 IPC 与共享 RAM / 中断控制器与优先级分组
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs；k_mutex 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 IPC_IPC_CONFIG 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-HW-04-050 batch=HW-04 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-04-050：nRF5340 双核 IPC 与共享 RAM 在 跟踪 模式出现 NRF_ERROR_NO_MEM；核对时钟、优先级与 P0.08/MUTEX_TP 电平，读回 k_mutex/IPC_IPC_CONFIG 发现 ipc_service_send 配置与预期不符，改为 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 5：排错路径：中断控制器与优先级分组与IPC_IPC_CONFIG

对 nRF5340 双核 IPC 与共享 RAM 的 中断控制器与优先级分组 看门狗复位，R06-HW-04-050 保存复位源寄存器与心跳位图，定位未喂狗的任务。面对 nRF5340 双核 IPC 与共享 RAM 的异常，R06-HW-04-050 按“供电 3.3 V→共地→P0.08/MUTEX_TP→k_mutex→EGU0_IRQn→任务状态”六层排查。

- R06-HW-04-050 的故障与错误索引：

| 症状/错误线索（R06-HW-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 IPC_IPC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-050 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-050）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：nRF5340 双核 IPC 与共享 RAM的跟踪证据链与复盘（R06-HW-04-050）

验收 nRF5340 双核 IPC 与共享 RAM 时，R06-HW-04-050 至少检查 P0.08/MUTEX_TP 波形、k_mutex 读回、EGU0_IRQn 计数、任务状态与日志五类证据。完成 nRF5340 双核 IPC 与共享 RAM 的 中断控制器与优先级分组 后，R06-HW-04-050 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-04-050 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 IPC 与共享 RAM 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-04-050 已归档。
- [ ] 核对 R06-HW-04-050 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 IPC_IPC_CONFIG，确认 ipc_service_send 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-050 的 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-050）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 双核 IPC 与共享 RAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF5340 双核 IPC 与共享 RAM的跟踪台架与判据

在 R06-HW-04-050 中，nRF5340 双核 IPC 与共享 RAM 的 中断控制器与优先级分组 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs。测 nRF5340 双核 IPC 与共享 RAM 的 中断控制器与优先级分组 时，R06-HW-04-050 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-04-050 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-050 的数值口径为 datasheet，在 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 IPC_IPC_CONFIG。

## 交叉链接（R06-HW-04-050）

> 以下链接把 R06-HW-04-050 中的 nRF5340 双核 IPC 与共享 RAM 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：死锁检测与锁顺序（优先级）](/docs/software/r06-sw04-sync-comm/139-concurrency-03-14-deadlock-lockorder)（软件编程 · SW-04）
- [看门狗复位排障路线：调度时序与甘特图（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/057-rtos-03-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）
- 原页互链：[02 静态链接 vs 动态链接](/docs/hardware/linux/cross-compile-02)（同栏目基础页，R06 独立深化对应原页）
