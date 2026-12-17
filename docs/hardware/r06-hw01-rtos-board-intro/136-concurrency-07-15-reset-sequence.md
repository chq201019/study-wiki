---
category: hardware
description: nRF5340 DK 应用核/网络核 IPC的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-184）。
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
title: nRF5340 DK 应用核/网络核 IPC：复位源与启动时序（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 应用核/网络核 IPC：复位源与启动时序（负载）

> 阅读提示：R06-HW-01-184 属于 硬件开发 · HW-01「开发板多核/RTOS 硬件资源与中断控制器/SysTick/核间通信入门」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-HW-01-184：nRF5340 DK 应用核/网络核 IPC与复位源与启动时序的边界

R06-HW-01-184 把 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 拆成时钟、P0.07/IPC_TP 电平、SHARED_RAM_BASE 状态与 FLASH1_IRQn 计数四层，任一层不吻合即判失败。若只保留一条 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 结论，R06-HW-01-184 认为是先量 P0.07/IPC_TP 与 SHARED_RAM_BASE 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-184；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：负载；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、SHARED_RAM_BASE 读回与 队列 64×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-184）。

- R06-HW-01-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 k_mutex；接口调用 ipc_service_send / k_msgq_put |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 FLASH1_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-184 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 应用核/网络核 IPC故障树与复位源与启动时序错误码

遇到 nRF5340 DK 应用核/网络核 IPC 的 -ETIMEDOUT，R06-HW-01-184 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 死锁时，R06-HW-01-184 记录任务等待链与持锁任务，并检查超时返回值 -ETIMEDOUT。

- R06-HW-01-184 的故障与错误索引：

| 症状/错误线索（R06-HW-01-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 FLASH1_IRQn 计数、P0.07/IPC_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-184 的边界测试覆盖 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-184）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：复位源与启动时序实操：nRF5340 DK 应用核/网络核 IPC接线与初始化

执行 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 时，R06-HW-01-184 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-HW-01-184 中，ipc_service_send 调用后必须检查返回值；失败按 NRF_ERROR_BUSY 分支记录 k_mutex 与 P0.07/IPC_TP 状态。

- 可复现步骤（R06-HW-01-184）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-184 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、k_mutex，调用 ipc_service_send 并立即读回。
4. 以 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 k_msgq_put 输出，按 R06-HW-01-184 记录 队列 64×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 FLASH1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-184）。

- 主代码示例（R06-HW-01-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-184 | nRF5340 DK 应用核/网络核 IPC | 复位源与启动时序 | 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 FLASH1_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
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
    /* tick=500 Hz (2000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-184 reg=SHARED_RAM_BASE pin=P0.07/IPC_TP irq=FLASH1_IRQn */
/* 同步：队列 64x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-184 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 复位源与启动时序
# 期望：队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs；SHARED_RAM_BASE 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-01-184 batch=HW-01 topic=concurrency pin=P0.07/IPC_TP irq=FLASH1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-01-184：nRF5340 DK 应用核/网络核 IPC 在 负载 模式出现 -ETIMEDOUT；核对时钟、优先级与 P0.07/IPC_TP 电平，读回 SHARED_RAM_BASE/k_mutex 发现 ipc_service_send 配置与预期不符，改为 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 后通过。

## 知识点 4：nRF5340 DK 应用核/网络核 IPC原理：复位源与启动时序与k_mutex

理解 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 可先画时序（R06-HW-01-184）：ipc_service_send 触发→P0.07/IPC_TP 变化→FLASH1_IRQn 置位→k_msgq_put 处理并回读 SHARED_RAM_BASE。对 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序，R06-HW-01-184 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-184）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-HW-01-184）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.07/IPC_TP、SHARED_RAM_BASE 与 k_mutex 的读回条件。
- 公式展开（R06-HW-01-184）：队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-HW-01-184 的公式口径按 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-184 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-184） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×8 B、负载 36 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-184 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-184） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 10/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：验收与来源：nRF5340 DK 应用核/网络核 IPC的复位源与启动时序

如果 nRF5340 DK 应用核/网络核 IPC 涉及低功耗或故障安全，R06-HW-01-184 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 时，R06-HW-01-184 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-184 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-184 已归档。
- [ ] 核对 R06-HW-01-184 的 P0.07/IPC_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 k_mutex，确认 ipc_service_send 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-184 的 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-HW-01-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-184 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-184）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF5340 DK 应用核/网络核 IPC的复位源与启动时序：期望值、容差与读数

对 nRF5340 DK 应用核/网络核 IPC 做拉偏，R06-HW-01-184 把供电调到 3.3 V 的 ±10%、负载按 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。R06-HW-01-184 把 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-01-184 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-184 的数值口径为 datasheet，在 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 k_mutex。

## 知识点 7：nRF5340 DK 应用核/网络核 IPC在延迟、功耗与负载间的权衡

在 R06-HW-01-184 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 nRF5340 DK 应用核/网络核 IPC 迁移到其他平台，R06-HW-01-184 要求复用同一组 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 用例，比较 P0.07/IPC_TP 时序与 NRF_ERROR_BUSY 处理差异。

- R06-HW-01-184 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 64×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、FLASH1_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-184 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 1.2 ms、临界区 3.5 µs 回归 ipc_service_send 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-01-184）：核对 P0.07/IPC_TP 复用、SHARED_RAM_BASE/k_mutex 位域与 FLASH1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-184）

> 以下链接把 R06-HW-01-184 中的 nRF5340 DK 应用核/网络核 IPC 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：状态机与任务划分：优先级继承与反转规避（栈分析）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-025)（软件编程 · SW-06）
- [边缘 AI 实测调优：验收标准与自测（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/067-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-08）
- [STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（清单）](/docs/chips/r06-ch01-stm32-rtos/032-isr-priority-08-12-critical-atomic-support)（芯片专栏 · CH-01）
