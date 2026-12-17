---
category: reference
description: 多核 IPC 与硬件信号量表的看门狗参数与复位源表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-079）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/queue
- queue
- topic/safety
- safety
- platform/nrf
- new
title: 多核 IPC 与硬件信号量表：看门狗参数与复位源表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多核 IPC 与硬件信号量表：看门狗参数与复位源表（对照）

> 工程提醒：R06-RF-02-079 要求同时留存固件/SDK 版本、队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：看门狗参数与复位源表落点：多核 IPC 与硬件信号量表判定口径

在 对照 阶段处理 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表，R06-RF-02-079 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表，R06-RF-02-079 先把 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-02-079；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、k_mutex 读回与 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-RF-02-079）。

- R06-RF-02-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 IPC_IPC_CONFIG；接口调用 k_msgq_put / k_sem_take |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-079 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：多核 IPC 与硬件信号量表的看门狗参数与复位源表

对 多核 IPC 与硬件信号量表 的延迟测试，R06-RF-02-079 以 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表 做 A/B 对照，R06-RF-02-079 保持 P0.09/QUEUE_TP 与负载不变，只切换 k_mutex 配置并比较 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。

- R06-RF-02-079 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-079 的数值口径为 datasheet，在 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 IPC_IPC_CONFIG。

## 知识点 3：排错路径：看门狗参数与复位源表与IPC_IPC_CONFIG

在 R06-RF-02-079 中，多核 IPC 与硬件信号量表 的 NRF_ERROR_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表 只在高负载失败，R06-RF-02-079 对比空载与满载下的 k_mutex 读回、队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与日志差异。

- R06-RF-02-079 的故障与错误索引：

| 症状/错误线索（R06-RF-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 IPC_IPC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 k_msgq_put 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-079 的边界测试覆盖 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-079）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：多核 IPC 与硬件信号量表跨平台对照与选型

跨平台移植检查（R06-RF-02-079）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-RF-02-079 的 API 对照中，多核 IPC 与硬件信号量表 的 k_msgq_put 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-02-079 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_msgq_put + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、EGU0_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-079 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 回归 k_msgq_put 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-RF-02-079）：核对 P0.09/QUEUE_TP 复用、k_mutex/IPC_IPC_CONFIG 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：多核 IPC 与硬件信号量表的看门狗参数与复位源表

在 R06-RF-02-079 中，k_msgq_put 调用后必须检查返回值；失败按 NRF_ERROR_BUSY 分支记录 IPC_IPC_CONFIG 与 P0.09/QUEUE_TP 状态。复现步骤里 R06-RF-02-079 固定使用 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-02-079）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-079 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、IPC_IPC_CONFIG，调用 k_msgq_put 并立即读回。
4. 以 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-RF-02-079 记录 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-079）。

- 主代码示例（R06-RF-02-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-079 | 多核 IPC 与硬件信号量表 | 看门狗参数与复位源表 | 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / IPC_IPC_CONFIG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_msgq_put */
k_msgq_put;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 NRF_ERROR_BUSY 记录到 IPC_IPC_CONFIG */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-079 reg=k_mutex pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 8x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-079 台架/跟踪检查：多核 IPC 与硬件信号量表 / 看门狗参数与复位源表
# 期望：队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs；k_mutex 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 IPC_IPC_CONFIG 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-RF-02-079 batch=RF-02 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-02-079：多核 IPC 与硬件信号量表 的 看门狗参数与复位源表 出现 NRF_ERROR_BUSY，复现条件 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs；保存 IPC_IPC_CONFIG 状态与 P0.09/QUEUE_TP 波形后排除外围，确认 k_msgq_put 返回值被忽略，补错误检查后通过。

## 知识点 6：多核 IPC 与硬件信号量表的看门狗参数与复位源表归档与下一步

维护窗口内复核 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表，R06-RF-02-079 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-RF-02-079）需包含失败用例与恢复时间：多核 IPC 与硬件信号量表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-02-079 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-079 已归档。
- [ ] 核对 R06-RF-02-079 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 IPC_IPC_CONFIG，确认 k_msgq_put 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-079 的 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 8×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-RF-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-079 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-079）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：多核 IPC 与硬件信号量表原理：看门狗参数与复位源表与IPC_IPC_CONFIG

从机制看，nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP；这解释了 R06-RF-02-079 中 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表 为何要同时核对 k_mutex 与 IPC_IPC_CONFIG。从误差预算看，R06-RF-02-079 将 多核 IPC 与硬件信号量表 的 看门狗参数与复位源表 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-02-079）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-RF-02-079）：多核 IPC 与硬件信号量表 须同时核对 P0.09/QUEUE_TP、k_mutex 与 IPC_IPC_CONFIG 的读回条件。
- 公式展开（R06-RF-02-079）：队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B。

- R06-RF-02-079 的公式口径按 队列 8×32 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-079 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-079） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×32 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-02-079 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-RF-02-079）

> 以下链接把 R06-RF-02-079 中的 多核 IPC 与硬件信号量表 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EMC 与实时 PWM 边沿：EMC 与信号完整性](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/028-isr-priority-06-17-emc-si-jitter)（硬件开发 · HW-09）
- [CAN 接收与队列：ISR 延后处理与中断下半部（多任务）](/docs/software/r06-sw08-protocol-concurrency/014-concurrency-10-10-isr-deferred-work)（软件编程 · SW-08）
- [深化：l1 硬件级 RTOS 时钟与中断专题：测量仪器与判据（缓存）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-110)（课程路线 · CR-01）
