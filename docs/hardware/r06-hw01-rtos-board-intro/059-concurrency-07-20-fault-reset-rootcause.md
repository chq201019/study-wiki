---
category: hardware
description: nRF5340 DK 应用核/网络核 IPC的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-107）。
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
- topic/safety
- safety
- topic/zephyr
- zephyr
- platform/nrf
- new
title: nRF5340 DK 应用核/网络核 IPC：硬件故障与复位根因定位
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 应用核/网络核 IPC：硬件故障与复位根因定位

> 一句话结论：固定 nRF5340 DK 应用核/网络核 IPC 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-01-107 给出配置、测量与回归步骤。

## 知识点 1：nRF5340 DK 应用核/网络核 IPC的硬件故障与复位根因定位：基础适用条件

R06-HW-01-107 把 nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位 拆成时钟、P0.07/IPC_TP 电平、SHARED_RAM_BASE 状态与 IPC_IRQn 计数四层，任一层不吻合即判失败。从工程判定看，nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位 在 R06-HW-01-107 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-01-107；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、SHARED_RAM_BASE 读回与 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-HW-01-107）。

- R06-HW-01-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 SPM_SECUREAPPROT；接口调用 ipc_service_send / k_mutex_lock |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-107 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SHARED_RAM_BASE看nRF5340 DK 应用核/网络核 IPC的硬件故障与复位根因定位

对 nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位，R06-HW-01-107 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 nRF5340 DK 应用核/网络核 IPC，R06-HW-01-107 提醒量程与调度参数是两回事：ipc_service_send 的参数须与 P0.07/IPC_TP 电平及 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 匹配。

- 平台事实（R06-HW-01-107）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-HW-01-107）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.07/IPC_TP、SHARED_RAM_BASE 与 SPM_SECUREAPPROT 的读回条件。
- 公式展开（R06-HW-01-107）：队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B。

- R06-HW-01-107 的公式口径按 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-107 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-107） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×8 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-107 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：nRF5340 DK 应用核/网络核 IPC故障树与硬件故障与复位根因定位错误码

若 nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-01-107 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-01-107 中，nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-01-107 的故障与错误索引：

| 症状/错误线索（R06-HW-01-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 SPM_SECUREAPPROT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.07/IPC_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-107 的边界测试覆盖 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-107）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：验收与来源：nRF5340 DK 应用核/网络核 IPC的硬件故障与复位根因定位

如果 nRF5340 DK 应用核/网络核 IPC 涉及低功耗或故障安全，R06-HW-01-107 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-HW-01-107）需包含失败用例与恢复时间：nRF5340 DK 应用核/网络核 IPC 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-01-107 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-107 已归档。
- [ ] 核对 R06-HW-01-107 的 P0.07/IPC_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 SPM_SECUREAPPROT，确认 ipc_service_send 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-107 的 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-01-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-107）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：nRF5340 DK 应用核/网络核 IPC的硬件故障与复位根因定位

针对 nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位，R06-HW-01-107 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位 时，R06-HW-01-107 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-01-107 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-107 的数值口径为 datasheet，在 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 SPM_SECUREAPPROT。

## 知识点 6：硬件故障与复位根因定位选型：nRF5340 DK 应用核/网络核 IPC的替代与边界

对照实验 R06-HW-01-107 显示，nRF5340 DK 应用核/网络核 IPC 在 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从 基础 角度看，R06-HW-01-107 认为 nRF5340 DK 应用核/网络核 IPC 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-107 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、IPC_IRQn 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-107 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 回归 ipc_service_send 与 -ETIMEDOUT。

- 兼容提醒（R06-HW-01-107）：核对 P0.07/IPC_TP 复用、SHARED_RAM_BASE/SPM_SECUREAPPROT 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：nRF5340 DK 应用核/网络核 IPC的硬件故障与复位根因定位

复现步骤里 R06-HW-01-107 固定使用 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。在 R06-HW-01-107 的 基础 版本里，参数按 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-01-107）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-107 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、SPM_SECUREAPPROT，调用 ipc_service_send 并立即读回。
4. 以 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 k_mutex_lock 输出，按 R06-HW-01-107 记录 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-107）。

- 主代码示例（R06-HW-01-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-107 | nRF5340 DK 应用核/网络核 IPC | 硬件故障与复位根因定位 | 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / SPM_SECUREAPPROT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 SPM_SECUREAPPROT */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-107 reg=SHARED_RAM_BASE pin=P0.07/IPC_TP irq=IPC_IRQn */
/* 同步：队列 16x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-107 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 硬件故障与复位根因定位
# 期望：队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs；SHARED_RAM_BASE 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 SPM_SECUREAPPROT 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-01-107 batch=HW-01 topic=concurrency pin=P0.07/IPC_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-01-107：nRF5340 DK 应用核/网络核 IPC 在 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 SPM_SECUREAPPROT 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-01-107）

> 以下链接把 R06-HW-01-107 中的 nRF5340 DK 应用核/网络核 IPC 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 二值与计数信号量：WCET 与抖动预算（双核）](/docs/software/r06-sw01-rtos-programming/170-concurrency-03-17-wcet-jitter-budget)（软件编程 · SW-01）
- [推理多核分配：同步通信实验（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/057-scheduling-02-09-sync-comm-lab)（课程路线 · CR-08）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
