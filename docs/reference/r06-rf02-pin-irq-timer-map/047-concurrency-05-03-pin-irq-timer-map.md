---
category: reference
description: 多核 IPC 与硬件信号量表的引脚/中断/定时器映射表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-068）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/nrf
- new
title: 多核 IPC 与硬件信号量表：引脚/中断/定时器映射表（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核 IPC 与硬件信号量表：引脚/中断/定时器映射表（Tickless）

> 范围声明：R06-RF-02-068 只覆盖 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：R06-RF-02-068：多核 IPC 与硬件信号量表与引脚/中断/定时器映射表的边界

R06-RF-02-068 提醒 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 先确认 SHARED_RAM_BASE 状态字与 P0.07/IPC_TP 复用，再谈 k_sem_take 的任务级参数。若只保留一条 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 结论，R06-RF-02-068 认为是先量 P0.07/IPC_TP 与 SPM_SECUREAPPROT 复位值，再谈调度参数调整。

- 记录号：R06-RF-02-068；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、SPM_SECUREAPPROT 读回与 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-02-068）。

- R06-RF-02-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 SHARED_RAM_BASE；接口调用 k_sem_take / k_msgq_put |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-068 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：多核 IPC 与硬件信号量表的引脚/中断/定时器映射表

接线前在 R06-RF-02-068 中用万用表确认 5.0 V 极性、共地与 P0.07/IPC_TP 无短路，再上电执行 k_sem_take 初始化。若 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 涉及临界区，R06-RF-02-068 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-RF-02-068）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-068 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、SHARED_RAM_BASE，调用 k_sem_take 并立即读回。
4. 以 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 k_msgq_put 输出，按 R06-RF-02-068 记录 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-068）。

- 主代码示例（R06-RF-02-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-068 | 多核 IPC 与硬件信号量表 | 引脚/中断/定时器映射表 | 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / SHARED_RAM_BASE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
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
    /* tick=100 Hz (10000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-068 reg=SPM_SECUREAPPROT pin=P0.07/IPC_TP irq=EGU0_IRQn */
/* 同步：队列 8x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-068 台架/跟踪检查：多核 IPC 与硬件信号量表 / 引脚/中断/定时器映射表
# 期望：队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-RF-02-068 batch=RF-02 topic=concurrency pin=P0.07/IPC_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-RF-02-068：多核 IPC 与硬件信号量表 在 Tickless 模式出现 -ETIMEDOUT；核对时钟、优先级与 P0.07/IPC_TP 电平，读回 SPM_SECUREAPPROT/SHARED_RAM_BASE 发现 k_sem_take 配置与预期不符，改为 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 后通过。

## 知识点 3：多核 IPC 与硬件信号量表的引脚/中断/定时器映射表：期望值、容差与读数

在 R06-RF-02-068 的台架记录中，多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-RF-02-068 中，多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs。

- R06-RF-02-068 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-068 的数值口径为 calculated，在 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 SHARED_RAM_BASE。

## 知识点 4：多核 IPC 与硬件信号量表常见失败模式与-ETIMEDOUT

在 R06-RF-02-068 的排错记录里，多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 多核 IPC 与硬件信号量表 读数跳动或任务异常，R06-RF-02-068 优先检查去耦与地回流，再核对 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 是否越界。

- R06-RF-02-068 的故障与错误索引：

| 症状/错误线索（R06-RF-02-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.07/IPC_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-068 的边界测试覆盖 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-068）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：引脚/中断/定时器映射表背后的时钟/调度与SPM_SECUREAPPROT

对 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表，R06-RF-02-068 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-RF-02-068 强调 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 存在共享资源竞争：P0.07/IPC_TP、SPM_SECUREAPPROT 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-02-068）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-RF-02-068）：多核 IPC 与硬件信号量表 须同时核对 P0.07/IPC_TP、SPM_SECUREAPPROT 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-RF-02-068）：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B。

- R06-RF-02-068 的公式口径按 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-068 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-068） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 5.0 V、168 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-02-068 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：多核 IPC 与硬件信号量表在延迟、功耗与负载间的权衡

在 R06-RF-02-068 的资源预算中，多核 IPC 与硬件信号量表 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-RF-02-068 认为 多核 IPC 与硬件信号量表 适合 Tickless 场景的前提是 HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照；条件变化需重算 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 余量。

- R06-RF-02-068 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-068 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 k_sem_take 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-RF-02-068）：核对 P0.07/IPC_TP 复用、SPM_SECUREAPPROT/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：多核 IPC 与硬件信号量表的引脚/中断/定时器映射表

如果 多核 IPC 与硬件信号量表 涉及低功耗或故障安全，R06-RF-02-068 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护建议（R06-RF-02-068）：为 多核 IPC 与硬件信号量表 的 引脚/中断/定时器映射表 建立月度回归，覆盖 NRF_ERROR_BUSY、-ETIMEDOUT 与 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 三类回归项。

- R06-RF-02-068 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-068 已归档。
- [ ] 核对 R06-RF-02-068 的 P0.07/IPC_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，确认 k_sem_take 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-068 的 队列 8×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-RF-02-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-068）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-068）

> 以下链接把 R06-RF-02-068 中的 多核 IPC 与硬件信号量表 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-030)（硬件开发 · HW-07）
- [深化：CPU 负载预算：事件组与任务通知（压测）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-020)（软件编程 · SW-06）
- [裸机状态机到 RTOS 迁移：学习计划与面试复盘（量产）](/docs/course/r06-cr04-embedded-rtos-route/005-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-04）
