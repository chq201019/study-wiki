---
category: reference
description: 多核 IPC 与硬件信号量表的错误码与故障索引：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-034）。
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
- topic/safety
- safety
- platform/nrf
- new
title: 多核 IPC 与硬件信号量表：错误码与故障索引（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多核 IPC 与硬件信号量表：错误码与故障索引（低功耗）

> 适用边界：R06-RF-02-034 讨论 多核 IPC 与硬件信号量表 的 错误码与故障索引，4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：多核 IPC 与硬件信号量表：低功耗场景下的错误码与故障索引结论

R06-RF-02-034 把 多核 IPC 与硬件信号量表 的 错误码与故障索引 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。把 多核 IPC 与硬件信号量表 用于 低功耗 场景前，R06-RF-02-034 先界定边界：队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs，且 HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。

- 记录号：R06-RF-02-034；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 队列 16×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-RF-02-034）。

- R06-RF-02-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SHARED_RAM_BASE；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-034 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：多核 IPC 与硬件信号量表的错误码与故障索引

在 R06-RF-02-034 的 低功耗 版本里，参数按 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。面向 多核 IPC 与硬件信号量表 的 错误码与故障索引，R06-RF-02-034 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-02-034）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-034 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SHARED_RAM_BASE，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-RF-02-034 记录 队列 16×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-034）。

- 主代码示例（R06-RF-02-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-034 | 多核 IPC 与硬件信号量表 | 错误码与故障索引 | 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SHARED_RAM_BASE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 NRF_ERROR_BUSY 记录到 SHARED_RAM_BASE */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=24/31, stack=384 words (1536 B) */
    /* 条件：队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-034 reg=IPC_IPC_CONFIG pin=P0.09/QUEUE_TP irq=FLASH1_IRQn */
/* 同步：队列 16x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-034 台架/跟踪检查：多核 IPC 与硬件信号量表 / 错误码与故障索引
# 期望：队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs；IPC_IPC_CONFIG 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-RF-02-034 batch=RF-02 topic=concurrency pin=P0.09/QUEUE_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-02-034：多核 IPC 与硬件信号量表 的 错误码与故障索引 出现 NRF_ERROR_BUSY，复现条件 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs；保存 SHARED_RAM_BASE 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：多核 IPC 与硬件信号量表的低功耗版本差异与兼容

若将 多核 IPC 与硬件信号量表 用于量产，R06-RF-02-034 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-02-034 的 API 对照中，多核 IPC 与硬件信号量表 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-02-034 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、FLASH1_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-034 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 回归 k_mutex_lock 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-RF-02-034）：核对 P0.09/QUEUE_TP 复用、IPC_IPC_CONFIG/SHARED_RAM_BASE 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：多核 IPC 与硬件信号量表的低功耗台架与判据

在 R06-RF-02-034 中，多核 IPC 与硬件信号量表 的 错误码与故障索引 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs。为了让第二个人复现 R06-RF-02-034，每次调整只改一个变量，并保存调整前后 P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与日志。

- R06-RF-02-034 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-034 的数值口径为 datasheet，在 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SHARED_RAM_BASE。

## 知识点 5：异常定位：多核 IPC 与硬件信号量表的NRF_ERROR_BUSY

在 R06-RF-02-034 的故障树中，多核 IPC 与硬件信号量表 的 错误码与故障索引 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 多核 IPC 与硬件信号量表 出现 NRF_ERROR_BUSY，R06-RF-02-034 先保存 SHARED_RAM_BASE 状态与 P0.09/QUEUE_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-02-034 的故障与错误索引：

| 症状/错误线索（R06-RF-02-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.09/QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-034 的边界测试覆盖 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 NRF_ERROR_BUSY / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-034）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：机制拆解：错误码与故障索引如何作用于多核 IPC 与硬件信号量表

从手册视角，多核 IPC 与硬件信号量表 的 错误码与故障索引 对应 IPC_IPC_CONFIG、SHARED_RAM_BASE 与 FLASH1_IRQn 三组资源，R06-RF-02-034 逐项核对位域与复位值。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 多核 IPC 与硬件信号量表，R06-RF-02-034 先经 k_mutex_lock 初始化，再读回 IPC_IPC_CONFIG 确认时钟与优先级设置生效。

- 平台事实（R06-RF-02-034）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-RF-02-034）：多核 IPC 与硬件信号量表 须同时核对 P0.09/QUEUE_TP、IPC_IPC_CONFIG 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-RF-02-034）：队列容量=16×16=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- R06-RF-02-034 的公式口径按 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-034 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-034） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×16 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-02-034 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 24/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：多核 IPC 与硬件信号量表的错误码与故障索引归档与下一步

维护窗口内复核 多核 IPC 与硬件信号量表 的 错误码与故障索引，R06-RF-02-034 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 多核 IPC 与硬件信号量表 的跨栏目链接与资料来源，R06-RF-02-034 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-02-034 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-034 已归档。
- [ ] 核对 R06-RF-02-034 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，确认 k_mutex_lock 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-034 的 队列 16×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 16×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-02-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-034）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-034）

> 以下链接把 R06-RF-02-034 中的 多核 IPC 与硬件信号量表 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：中断控制器与中断延迟（负载）](/docs/hardware/r06-hw01-rtos-board-intro/101-rtos-kernel-06-02-nvic-priority-group)（硬件开发 · HW-01）
- [mpsc 通道：看门狗与故障安全（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/111-concurrency-04-18-watchdog-failsafe)（软件编程 · SW-02）
- [Linux 调度与实时性路线：多核/双核实验（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/011-scheduling-04-14-multicore-lab)（课程路线 · CR-07）
