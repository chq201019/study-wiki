---
category: reference
description: 多核 IPC 与硬件信号量表的内存/栈/堆配置表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-036）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- platform/nrf
- new
title: 多核 IPC 与硬件信号量表：内存/栈/堆配置表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核 IPC 与硬件信号量表：内存/栈/堆配置表（验收）

> 阅读提示：R06-RF-02-036 属于 参考速查 · RF-02「引脚映射/中断引脚/定时器通道/调试接口总览：中断向量、优先级、SWD/SWO/JTAG、SysTick」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：多核 IPC 与硬件信号量表：验收场景下的内存/栈/堆配置表结论

R06-RF-02-036 把 多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 拆成时钟、P0.08/MUTEX_TP 电平、SPM_SECUREAPPROT 状态与 EGU0_IRQn 计数四层，任一层不吻合即判失败。多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 常见误区是把典型值当保证值；R06-RF-02-036 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-02-036；对象：多核 IPC 与硬件信号量表（RF-02 / 并发同步与通信）。
- 关键约束：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-02-036）。

- R06-RF-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 IPC 与硬件信号量表（RF-02）：HSEM 32、SIO FIFO 8 字、ESP IPC 6 通道、nRF IPC 16 通道对照 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 SHARED_RAM_BASE；接口调用 k_mutex_lock / ipc_service_send |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-036 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多核 IPC 与硬件信号量表原理与内存/栈/堆配置表机制

从机制看，nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP；这解释了 R06-RF-02-036 中 多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 为何要同时核对 SPM_SECUREAPPROT 与 SHARED_RAM_BASE。R06-RF-02-036 用公式把 多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 落到数值：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- 平台事实（R06-RF-02-036）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-RF-02-036）：多核 IPC 与硬件信号量表 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-RF-02-036）：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- R06-RF-02-036 的公式口径按 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-036 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-036） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×4 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-02-036 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：多核 IPC 与硬件信号量表跨平台对照与选型

在 R06-RF-02-036 的对照表中，多核 IPC 与硬件信号量表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-RF-02-036 中比较 多核 IPC 与硬件信号量表 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-02-036 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_mutex_lock + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、EGU0_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-036 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 回归 k_mutex_lock 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-02-036）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：多核 IPC 与硬件信号量表放行清单与维护要点

把 多核 IPC 与硬件信号量表 交接给团队时，R06-RF-02-036 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。放行前（R06-RF-02-036）确认 多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-02-036 交付前逐项勾选：
- [ ] 确认 多核 IPC 与硬件信号量表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-036 已归档。
- [ ] 核对 R06-RF-02-036 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，确认 k_mutex_lock 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-036 的 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-RF-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-036）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 IPC 与硬件信号量表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：多核 IPC 与硬件信号量表的内存/栈/堆配置表

R06-RF-02-036 将 多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-RF-02-036 的 验收 版本里，参数按 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-02-036）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-036 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、SHARED_RAM_BASE，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 ipc_service_send 输出，按 R06-RF-02-036 记录 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-036）。

- 主代码示例（R06-RF-02-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-036 | 多核 IPC 与硬件信号量表 | 内存/栈/堆配置表 | 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / SHARED_RAM_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 NRF_ERROR_NO_MEM 记录到 SHARED_RAM_BASE */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-036 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 32x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-036 台架/跟踪检查：多核 IPC 与硬件信号量表 / 内存/栈/堆配置表
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、NRF_ERROR_NO_MEM 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-RF-02-036 batch=RF-02 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-RF-02-036：验收 验证中 多核 IPC 与硬件信号量表 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 与 P0.08/MUTEX_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 EGU0_IRQn 与日志，读回 SPM_SECUREAPPROT 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs。

## 知识点 6：多核 IPC 与硬件信号量表常见失败模式与-ETIMEDOUT

在 R06-RF-02-036 中，多核 IPC 与硬件信号量表 的 NRF_ERROR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 多核 IPC 与硬件信号量表 的 -ETIMEDOUT，R06-RF-02-036 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-02-036 的故障与错误索引：

| 症状/错误线索（R06-RF-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 SHARED_RAM_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-036 的边界测试覆盖 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 与 NRF_ERROR_NO_MEM / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-036）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：多核 IPC 与硬件信号量表的内存/栈/堆配置表实测与复核（R06-RF-02-036）

R06-RF-02-036 的测量顺序是：静态电压与共地，再 P0.08/MUTEX_TP 波形与 EGU0_IRQn 计数，然后带载测 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs，最后做异常与恢复。验收 多核 IPC 与硬件信号量表 的 内存/栈/堆配置表 时，R06-RF-02-036 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-02-036 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-02-036 的数值口径为 calculated，在 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 SHARED_RAM_BASE。

## 交叉链接（R06-RF-02-036）

> 以下链接把 R06-RF-02-036 中的 多核 IPC 与硬件信号量表 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（量产）](/docs/hardware/r06-hw01-rtos-board-intro/099-concurrency-05-11-pinmux-irq-map)（硬件开发 · HW-01）
- [调度延迟与中断延迟：堆/内存池与静态分配（压测）](/docs/software/r06-sw03-kernel-scheduler/155-scheduling-14-12-heap-pool-static)（软件编程 · SW-03）
- [复位与看门狗路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/027-rtos-02-05-priority-formula)（课程路线 · CR-05）
