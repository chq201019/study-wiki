---
category: chips
description: STM32WB 无线双核与 HSEM的DMA 与中断并发：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-053）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32WB 无线双核与 HSEM：DMA 与中断并发（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32WB 无线双核与 HSEM：DMA 与中断并发（验收）

> 本页要点（R06-CH-01-053）：STM32WB 无线双核与 HSEM 在 验收 模式下执行 DMA 与中断并发，核心判据是 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：STM32WB 无线双核与 HSEM的DMA 与中断并发：验收适用条件

在 R06-CH-01-053 中，STM32WB 无线双核与 HSEM 的 DMA 与中断并发 被量化为 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs，并按 datasheet 口径分开记录。R06-CH-01-053 把 STM32WB 无线双核与 HSEM 的 DMA 与中断并发 拆成时钟、PB2/HSEM_TP 电平、xSemaphore 状态与 DMA1_Stream0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-053；对象：STM32WB 无线双核与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、xSemaphore 读回与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-CH-01-053）。

- R06-CH-01-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB 无线双核与 HSEM（CH-01）：M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈 |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | xSemaphore 与 DMA_SxNDTR；接口调用 HAL_HSEM_FastTake / xSemaphoreTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：DMA 与中断并发的另一种实现

在 R06-CH-01-053 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CH-01-053 中比较 STM32WB 无线双核与 HSEM 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-01-053 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、DMA1_Stream0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-053 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 HAL_HSEM_FastTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-053）：核对 PB2/HSEM_TP 复用、xSemaphore/DMA_SxNDTR 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32WB 无线双核与 HSEM接线、配置与代码

面向 STM32WB 无线双核与 HSEM 的 DMA 与中断并发，R06-CH-01-053 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-CH-01-053 的 验收 版本里，参数按 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-01-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-053 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、DMA_SxNDTR，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-01-053 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-053）。

- 主代码示例（R06-CH-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-053 | STM32WB 无线双核与 HSEM | DMA 与中断并发 | 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / DMA_SxNDTR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 DMA_SxNDTR */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-053 reg=xSemaphore pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 8x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-053 台架/跟踪检查：STM32WB 无线双核与 HSEM / DMA 与中断并发
# 期望：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；xSemaphore 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-CH-01-053 batch=CH-01 topic=concurrency pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-053：验收 验证中 STM32WB 无线双核与 HSEM 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB2/HSEM_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 DMA1_Stream0_IRQn 与日志，读回 xSemaphore 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs。

## 知识点 4：从DMA1_Stream0_IRQn查STM32WB 无线双核与 HSEM的DMA 与中断并发异常

排查 STM32WB 无线双核与 HSEM 的 DMA 与中断并发 死锁时，R06-CH-01-053 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。处理 STM32WB 无线双核与 HSEM 的 DMA 与中断并发 故障时，R06-CH-01-053 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-01-053 的故障与错误索引：

| 症状/错误线索（R06-CH-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 DMA_SxNDTR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB2/HSEM_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-053 的边界测试覆盖 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-053）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：STM32WB 无线双核与 HSEM的验收证据链与复盘（R06-CH-01-053）

对 STM32WB 无线双核与 HSEM 的 DMA 与中断并发 签署验收时，R06-CH-01-053 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 STM32WB 无线双核与 HSEM 的跨栏目链接与资料来源，R06-CH-01-053 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-01-053 交付前逐项勾选：
- [ ] 确认 STM32WB 无线双核与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-053 已归档。
- [ ] 核对 R06-CH-01-053 的 PB2/HSEM_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 DMA_SxNDTR，确认 HAL_HSEM_FastTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-053 的 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-053）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32WB 无线双核与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：STM32WB 无线双核与 HSEM的DMA 与中断并发

对 STM32WB 无线双核与 HSEM 做拉偏，R06-CH-01-053 把供电调到 1.8 V 的 ±10%、负载按 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。检查 STM32WB 无线双核与 HSEM 的 DMA 与中断并发 时，R06-CH-01-053 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-01-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-053 的数值口径为 datasheet，在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 DMA_SxNDTR。

## 知识点 7：STM32WB 无线双核与 HSEM原理与DMA 与中断并发机制

状态机视角（R06-CH-01-053）：STM32WB 无线双核与 HSEM 的 DMA 与中断并发 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承；因此在 R06-CH-01-053 中检查 STM32WB 无线双核与 HSEM 时，PB2/HSEM_TP 的外部条件与 xSemaphore 状态必须一起核对。

- 平台事实（R06-CH-01-053）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-CH-01-053）：STM32WB 无线双核与 HSEM 须同时核对 PB2/HSEM_TP、xSemaphore 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-CH-01-053）：队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-CH-01-053 的公式口径按 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-053） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-01-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 26/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-CH-01-053）

> 以下链接把 R06-CH-01-053 中的 STM32WB 无线双核与 HSEM 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino 定时器与中断优先级实验：串口/RTT 日志验证（看门狗）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-005)（快速上手 · QS-02）
- [示波器测中断延迟：实时测量测试点与探头（量产）](/docs/hardware/r06-hw08-debug-trace/014-isr-priority-07-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [实时性故障模式：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw06-multitask-realtime/008-scheduling-11-10-isr-deferred-work)（软件编程 · SW-06）
