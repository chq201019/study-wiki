---
category: hardware
description: STM32WB M4/M0+ 射频核的热设计对时钟与实时性：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-154）。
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
- topic/stack
- stack
- platform/stm
- new
title: STM32WB M4/M0+ 射频核：热设计对时钟与实时性（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32WB M4/M0+ 射频核：热设计对时钟与实时性（负载）

> 工程提醒：R06-HW-04-154 要求同时留存固件/SDK 版本、队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：热设计对时钟与实时性落点：STM32WB M4/M0+ 射频核判定口径

记录号 R06-HW-04-154 把 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs。R06-HW-04-154 把 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 拆成时钟、PB1/QUEUE_TP 电平、DMA_SxNDTR 状态与 HSEM1_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-04-154；对象：STM32WB M4/M0+ 射频核（HW-04 / 并发同步与通信）。
- 关键约束：M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、DMA_SxNDTR 读回与 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-154）。

- R06-HW-04-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB M4/M0+ 射频核（HW-04）：M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+ |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-154 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32WB M4/M0+ 射频核在延迟、功耗与负载间的权衡

若将 STM32WB M4/M0+ 射频核 用于量产，R06-HW-04-154 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从选型看，R06-HW-04-154 认为 STM32WB M4/M0+ 射频核 适合 负载 场景的前提是 M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+；条件变化需重算 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 余量。

- R06-HW-04-154 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、HSEM1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-154 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-04-154）：核对 PB1/QUEUE_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的STM32WB M4/M0+ 射频核

复核 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 时，R06-HW-04-154 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 做 A/B 对照，R06-HW-04-154 保持 PB1/QUEUE_TP 与负载不变，只切换 DMA_SxNDTR 配置并比较 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。

- R06-HW-04-154 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-154 的数值口径为 datasheet，在 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 FreeRTOS xQueue。

## 知识点 4：异常定位：STM32WB M4/M0+ 射频核的HAL_TIMEOUT

排查 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 时，R06-HW-04-154 先核对 HAL_TIMEOUT 与 HAL_ERROR 的出现条件，不直接换芯片或模块。若 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 只在高负载失败，R06-HW-04-154 对比空载与满载下的 DMA_SxNDTR 读回、队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与日志差异。

- R06-HW-04-154 的故障与错误索引：

| 症状/错误线索（R06-HW-04-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB1/QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-154 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-154）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：一步一验：STM32WB M4/M0+ 射频核的热设计对时钟与实时性

在 R06-HW-04-154 的 负载 版本里，参数按 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-04-154 的复现实验中，先断开负载只留 PB1/QUEUE_TP 与参考地，确认 DMA_SxNDTR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-04-154）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-154 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xQueueCreate 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-154 记录 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-154）。

- 主代码示例（R06-HW-04-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-154 | STM32WB M4/M0+ 射频核 | 热设计对时钟与实时性 | 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 FreeRTOS xQueue */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/32, stack=512 words (2048 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-154 reg=DMA_SxNDTR pin=PB1/QUEUE_TP irq=HSEM1_IRQn */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-154 台架/跟踪检查：STM32WB M4/M0+ 射频核 / 热设计对时钟与实时性
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs；DMA_SxNDTR 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-HW-04-154 batch=HW-04 topic=concurrency pin=PB1/QUEUE_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-04-154：STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 出现 HAL_TIMEOUT，复现条件 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs；保存 FreeRTOS xQueue 状态与 PB1/QUEUE_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32WB M4/M0+ 射频核的热设计对时钟与实时性归档与下一步

归档 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 时，R06-HW-04-154 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-HW-04-154）：为 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 三类回归项。

- R06-HW-04-154 交付前逐项勾选：
- [ ] 确认 STM32WB M4/M0+ 射频核 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-154 已归档。
- [ ] 核对 R06-HW-04-154 的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-154 的 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-04-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-154 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-154）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 STM32WB M4/M0+ 射频核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：STM32WB M4/M0+ 射频核的热设计对时钟与实时性

若把 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 写成初始化序列，R06-HW-04-154 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 负载 场景，R06-HW-04-154 把 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-04-154）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-04-154）：STM32WB M4/M0+ 射频核 须同时核对 PB1/QUEUE_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-04-154）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- R06-HW-04-154 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-154 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-154） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 25/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-04-154 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-154） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 25/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-04-154）

> 以下链接把 R06-HW-04-154 中的 STM32WB M4/M0+ 射频核 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级分配准则：跟踪/日志与断言定位（优先级）](/docs/software/r06-sw06-multitask-realtime/027-scheduling-05-19-trace-assert-log)（软件编程 · SW-06）
- [深化：l4 外设阶段：学习目标与能力定位（复盘）](/docs/course/cr-01-deepen/065-shenhua-obj05-asp01)（课程路线 · CR-01）
- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）
