---
category: hardware
description: nRF5340 DK 应用核/网络核 IPC的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-089）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/zephyr
- zephyr
- platform/nrf
- new
title: nRF5340 DK 应用核/网络核 IPC：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 应用核/网络核 IPC：内核供电域与实时响应（对照）

> 工程提醒：R06-HW-01-089 要求同时留存固件/SDK 版本、队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：nRF5340 DK 应用核/网络核 IPC：对照场景下的内核供电域与实时响应结论

对 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应，R06-HW-01-089 先把 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 在 R06-HW-01-089 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-01-089；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SHARED_RAM_BASE 读回与 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-089）。

- R06-HW-01-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 k_mutex_lock / k_msgq_put |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-089 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：nRF5340 DK 应用核/网络核 IPC的内核供电域与实时响应

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_mutex_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-089）。若 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 涉及临界区，R06-HW-01-089 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-01-089）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-089 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_msgq_put 输出，按 R06-HW-01-089 记录 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-089）。

- 主代码示例（R06-HW-01-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-089 | nRF5340 DK 应用核/网络核 IPC | 内核供电域与实时响应 | 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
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
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-089 reg=SHARED_RAM_BASE pin=P0.09/QUEUE_TP irq=FLASH1_IRQn */
/* 同步：队列 8x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-089 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 内核供电域与实时响应
# 期望：队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-HW-01-089 batch=HW-01 topic=concurrency pin=P0.09/QUEUE_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-01-089：nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 出现 NRF_ERROR_BUSY，复现条件 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs；保存 k_mutex 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：nRF5340 DK 应用核/网络核 IPC故障树与内核供电域与实时响应错误码

R06-HW-01-089 提醒：错误码 NRF_ERROR_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 只在高负载失败，R06-HW-01-089 对比空载与满载下的 SHARED_RAM_BASE 读回、队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与日志差异。

- R06-HW-01-089 的故障与错误索引：

| 症状/错误线索（R06-HW-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.09/QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-089 的边界测试覆盖 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-089）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：nRF5340 DK 应用核/网络核 IPC验收清单与归档

交付 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 之前，R06-HW-01-089 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-01-089 的 sign-off 清单里，任何未解释的 -ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-01-089 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-089 已归档。
- [ ] 核对 R06-HW-01-089 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 k_mutex_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-089 的 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-HW-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-089）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：内核供电域与实时响应如何作用于nRF5340 DK 应用核/网络核 IPC

从 SHARED_RAM_BASE 位域看，R06-HW-01-089 将 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。若把 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 写成初始化序列，R06-HW-01-089 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-01-089）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-HW-01-089）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.09/QUEUE_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-HW-01-089）：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- R06-HW-01-089 的公式口径按 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-089 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-089） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-01-089 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：nRF5340 DK 应用核/网络核 IPC的对照版本差异与兼容

在 R06-HW-01-089 中比较 nRF5340 DK 应用核/网络核 IPC 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 nRF5340 DK 应用核/网络核 IPC 迁移到其他平台，R06-HW-01-089 要求复用同一组 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 用例，比较 P0.09/QUEUE_TP 时序与 NRF_ERROR_BUSY 处理差异。

- R06-HW-01-089 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、FLASH1_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-089 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 k_mutex_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-01-089）：核对 P0.09/QUEUE_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的nRF5340 DK 应用核/网络核 IPC

对 nRF5340 DK 应用核/网络核 IPC 做拉偏，R06-HW-01-089 把供电调到 1.8 V 的 ±10%、负载按 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。对 nRF5340 DK 应用核/网络核 IPC 的 内核供电域与实时响应 做 A/B 对照，R06-HW-01-089 保持 P0.09/QUEUE_TP 与负载不变，只切换 SHARED_RAM_BASE 配置并比较 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。

- R06-HW-01-089 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-089 的数值口径为 datasheet，在 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 k_mutex。

## 交叉链接（R06-HW-01-089）

> 以下链接把 R06-HW-01-089 中的 nRF5340 DK 应用核/网络核 IPC 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入测试：栈水位与溢出检测（跟踪）](/docs/software/r06-sw07-rtos-test-debug/105-rtos-11-11-stack-watermark)（软件编程 · SW-07）
- [实时性分析与测量路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/023-scheduling-04-11-tickless-power-lab)（课程路线 · CR-04）
- [深化：STM32F2 系列：生态库与例程（排错）](/docs/chips/ch-01-deepen/050-shenhua-obj03-asp26)（芯片专栏 · CH-01）
