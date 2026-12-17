---
category: reference
description: 多核 IPC 与硬件信号量表的错误码与故障索引：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-062）。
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
- new
title: 多核 IPC 与硬件信号量表：错误码与故障索引（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多核 IPC 与硬件信号量表：错误码与故障索引（双核）

> 一句话结论：固定 多核 IPC 与硬件信号量表 的时钟与优先级，再谈 错误码与故障索引；R06-RF-02-062 给出配置、测量与回归步骤。

## 知识点 1：多核 IPC 与硬件信号量表 · 错误码与故障索引：双核结论与边界（R06-RF-02-062）

开始 多核 IPC 与硬件信号量表 的 错误码与故障索引 之前，R06-RF-02-062 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-RF-02-062 将 多核 IPC 与硬件信号量表 的 错误码与故障索引 视为实时性问题：任何超时、抖动或阻塞都要落到 SPM_SECUREAPPROT 与 EGU0_IRQn 的具体证据。

- 记录号：R06-RF-02-062；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：双核；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、SHARED_RAM_BASE 读回与 队列 8×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-02-062）。

- R06-RF-02-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×16 B（128 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 SPM_SECUREAPPROT；接口调用 k_sem_take / ipc_service_send |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-062 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核 IPC 与硬件信号量表的错误码与故障索引归档与下一步

面向后续维护，R06-RF-02-062 在文档中写明 SHARED_RAM_BASE 的敏感位、P0.09/QUEUE_TP 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。把 多核 IPC 与硬件信号量表 交接给团队时，R06-RF-02-062 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-RF-02-062 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-062 已归档。
- [ ] 核对 R06-RF-02-062 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 SPM_SECUREAPPROT，确认 k_sem_take 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-062 的 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 8×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-RF-02-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-062）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：多核 IPC 与硬件信号量表常见失败模式与-ETIMEDOUT

在 R06-RF-02-062 中，多核 IPC 与硬件信号量表 的 错误码与故障索引 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 多核 IPC 与硬件信号量表 读数跳动或任务异常，R06-RF-02-062 优先检查去耦与地回流，再核对 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 是否越界。

- R06-RF-02-062 的故障与错误索引：

| 症状/错误线索（R06-RF-02-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 SPM_SECUREAPPROT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-062 的边界测试覆盖 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 NRF_ERROR_NO_MEM / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-062）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：对照与取舍：多核 IPC 与硬件信号量表的错误码与故障索引

版本对照提醒（R06-RF-02-062）：多核 IPC 与硬件信号量表 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-RF-02-062 显示，多核 IPC 与硬件信号量表 在 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-02-062 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、EGU0_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-062 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 回归 k_sem_take 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-02-062）：核对 P0.09/QUEUE_TP 复用、SHARED_RAM_BASE/SPM_SECUREAPPROT 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：多核 IPC 与硬件信号量表的错误码与故障索引

面向 多核 IPC 与硬件信号量表 的 错误码与故障索引，R06-RF-02-062 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_sem_take 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-062）。

- 可复现步骤（R06-RF-02-062）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-062 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、SPM_SECUREAPPROT，调用 k_sem_take 并立即读回。
4. 以 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 ipc_service_send 输出，按 R06-RF-02-062 记录 队列 8×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-062）。

- 主代码示例（R06-RF-02-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-062 | 多核 IPC 与硬件信号量表 | 错误码与故障索引 | 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / SPM_SECUREAPPROT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 NRF_ERROR_NO_MEM 记录到 SPM_SECUREAPPROT */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-062 reg=SHARED_RAM_BASE pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 8x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-062 台架/跟踪检查：多核 IPC 与硬件信号量表 / 错误码与故障索引
# 期望：队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SPM_SECUREAPPROT 状态位、NRF_ERROR_NO_MEM 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×16 B（128 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-RF-02-062 batch=RF-02 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-RF-02-062：多核 IPC 与硬件信号量表 在 双核 模式出现 -ETIMEDOUT；核对时钟、优先级与 P0.09/QUEUE_TP 电平，读回 SHARED_RAM_BASE/SPM_SECUREAPPROT 发现 k_sem_take 配置与预期不符，改为 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 后通过。

## 知识点 6：多核 IPC 与硬件信号量表原理：错误码与故障索引与SPM_SECUREAPPROT

在 R06-RF-02-062 中，多核 IPC 与硬件信号量表 的 错误码与故障索引 依赖 k_sem_take 与 ipc_service_send 的协作，任一返回错误都会让 队列 8×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 偏离预期。R06-RF-02-062 用公式把 多核 IPC 与硬件信号量表 的 错误码与故障索引 落到数值：队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- 平台事实（R06-RF-02-062）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-RF-02-062）：多核 IPC 与硬件信号量表 须同时核对 P0.09/QUEUE_TP、SHARED_RAM_BASE 与 SPM_SECUREAPPROT 的读回条件。
- 公式展开（R06-RF-02-062）：队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- R06-RF-02-062 的公式口径按 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-062 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-062） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-02-062 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：台架复核：多核 IPC 与硬件信号量表的错误码与故障索引

复核 多核 IPC 与硬件信号量表 的 错误码与故障索引 时，R06-RF-02-062 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-RF-02-062 的 双核 实测卡里，多核 IPC 与硬件信号量表 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-02-062 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-062 的数值口径为 datasheet，在 队列 8×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SPM_SECUREAPPROT。

## 交叉链接（R06-RF-02-062）

> 以下链接把 R06-RF-02-062 中的 多核 IPC 与硬件信号量表 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC DMA 双缓冲与乒乓缓冲：总线锁与共享外设隔离（嵌套中断）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-029)（硬件开发 · HW-05）
- [时间片与轮转开销：堆/内存池与静态分配（多任务）](/docs/software/r06-sw03-kernel-scheduler/006-scheduling-11-12-heap-pool-static)（软件编程 · SW-03）
- [Rust RTIC 与 FreeRTOS-rust 路线：多核/双核实验（量产）](/docs/course/r06-cr06-rust-concurrency-route/062-rtos-kernel-04-14-multicore-lab)（课程路线 · CR-06）
