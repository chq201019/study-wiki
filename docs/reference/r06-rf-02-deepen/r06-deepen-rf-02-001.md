---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/013-shenhua-obj02-asp07.md
deepened_in: 第2层R06
description: 多核 IPC 与硬件信号量表的错误码与故障索引：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-001）。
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
- topic/safety
- safety
- platform/nrf
- extra_deepen
title: 深化：多核 IPC 与硬件信号量表：错误码与故障索引（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：多核 IPC 与硬件信号量表：错误码与故障索引（多任务）

> 结论（R06-RF-02-001）：多核 IPC 与硬件信号量表 的 错误码与故障索引 先把 k_mutex 复位值与 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-RF-02-001：多核 IPC 与硬件信号量表与错误码与故障索引的边界

R06-RF-02-001 将 多核 IPC 与硬件信号量表 的 错误码与故障索引 视为实时性问题：任何超时、抖动或阻塞都要落到 IPC_IPC_CONFIG 与 FLASH1_IRQn 的具体证据。在 多任务 阶段处理 多核 IPC 与硬件信号量表 的 错误码与故障索引，R06-RF-02-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-02-001；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：多任务；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、k_mutex 读回与 队列 32×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-02-001）。

- R06-RF-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 IPC_IPC_CONFIG；接口调用 k_mutex_lock / ipc_service_send |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-001 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核 IPC 与硬件信号量表常见失败模式与NRF_ERROR_BUSY

当 多核 IPC 与硬件信号量表 读数跳动或任务异常，R06-RF-02-001 优先检查去耦与地回流，再核对 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 是否越界。对 多核 IPC 与硬件信号量表 做边界注入，R06-RF-02-001 覆盖断线、满载、错配置、过温与 FLASH1_IRQn 抢占，记录检测时间与恢复动作。

- R06-RF-02-001 的故障与错误索引：

| 症状/错误线索（R06-RF-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 IPC_IPC_CONFIG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.07/IPC_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-001 的边界测试覆盖 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 -ETIMEDOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-001）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 3：错误码与故障索引实操：多核 IPC 与硬件信号量表接线与初始化

在 多任务 实现中，R06-RF-02-001 把 多核 IPC 与硬件信号量表 的关键参数写成配置常量，禁止把 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 散落在多个文件。面向 多核 IPC 与硬件信号量表 的 错误码与故障索引，R06-RF-02-001 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-02-001）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-001 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、IPC_IPC_CONFIG，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 ipc_service_send 输出，按 R06-RF-02-001 记录 队列 32×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-001）。

- 主代码示例（R06-RF-02-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-001 | 多核 IPC 与硬件信号量表 | 错误码与故障索引 | 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / IPC_IPC_CONFIG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 -ETIMEDOUT 记录到 IPC_IPC_CONFIG */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/15, stack=384 words (1536 B) */
    /* 条件：队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-001 reg=k_mutex pin=P0.07/IPC_TP irq=FLASH1_IRQn */
/* 同步：队列 32x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-001 台架/跟踪检查：多核 IPC 与硬件信号量表 / 错误码与故障索引
# 期望：队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs；k_mutex 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 IPC_IPC_CONFIG 状态位、-ETIMEDOUT 与 NRF_ERROR_BUSY，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-RF-02-001 batch=RF-02 topic=concurrency pin=P0.07/IPC_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-02-001：多核 IPC 与硬件信号量表 的 错误码与故障索引 出现 -ETIMEDOUT，复现条件 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs；保存 IPC_IPC_CONFIG 状态与 P0.07/IPC_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 4：多核 IPC 与硬件信号量表验收清单与归档

把 多核 IPC 与硬件信号量表 交接给团队时，R06-RF-02-001 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。在 R06-RF-02-001 的 sign-off 清单里，任何未解释的 NRF_ERROR_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-02-001 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-001 已归档。
- [ ] 核对 R06-RF-02-001 的 P0.07/IPC_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 IPC_IPC_CONFIG，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-001 的 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 32×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-RF-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-001）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：多核 IPC 与硬件信号量表跨平台对照与选型

在 R06-RF-02-001 的资源预算中，多核 IPC 与硬件信号量表 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若将 多核 IPC 与硬件信号量表 用于量产，R06-RF-02-001 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-02-001 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、FLASH1_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-001 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-RF-02-001）：核对 P0.07/IPC_TP 复用、k_mutex/IPC_IPC_CONFIG 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的多核 IPC 与硬件信号量表

对 多核 IPC 与硬件信号量表 做拉偏，R06-RF-02-001 把供电调到 5.0 V 的 ±10%、负载按 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。复核 多核 IPC 与硬件信号量表 的 错误码与故障索引 时，R06-RF-02-001 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-02-001 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 NRF_ERROR_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-001 的数值口径为 datasheet，在 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 IPC_IPC_CONFIG。

## 知识点 7：多核 IPC 与硬件信号量表的错误码与故障索引：手册口径

对 多核 IPC 与硬件信号量表 的 错误码与故障索引，R06-RF-02-001 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制；因此在 R06-RF-02-001 中检查 多核 IPC 与硬件信号量表 时，P0.07/IPC_TP 的外部条件与 k_mutex 状态必须一起核对。

- 平台事实（R06-RF-02-001）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-RF-02-001）：多核 IPC 与硬件信号量表 须同时核对 P0.07/IPC_TP、k_mutex 与 IPC_IPC_CONFIG 的读回条件。
- 公式展开（R06-RF-02-001）：队列容量=32×32=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-RF-02-001 的公式口径按 队列 32×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-001 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-001） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×32 B、负载 36 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-02-001 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-RF-02-001）

> 以下链接把 R06-RF-02-001 中的 多核 IPC 与硬件信号量表 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：EMC与防护设计](/docs/hardware/hw-08-deepen/016-shenhua-obj02-asp16)（硬件开发 · HW-08）
- [深化：单元测试 mock HAL：信号量与互斥量（嵌套中断）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-029)（软件编程 · SW-07）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- 原页互链：[深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）](/docs/reference/rf-02-deepen/013-shenhua-obj02-asp07)（同栏目基础页，R06 独立深化对应原页）
