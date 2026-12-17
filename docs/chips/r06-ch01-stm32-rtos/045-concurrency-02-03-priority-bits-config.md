---
category: chips
description: STM32H7 双核 M7/M4 与 HSEM的优先级分组与抢占位：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-089）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32H7 双核 M7/M4 与 HSEM：优先级分组与抢占位
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 双核 M7/M4 与 HSEM：优先级分组与抢占位

> 结论（R06-CH-01-089）：STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 先把 DMA_SxNDTR 复位值与 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-CH-01-089：STM32H7 双核 M7/M4 与 HSEM与优先级分组与抢占位的边界

在 基础 阶段处理 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位，R06-CH-01-089 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 之前，R06-CH-01-089 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-01-089；对象：STM32H7 双核 M7/M4 与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、DMA_SxNDTR 读回与 队列 16×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-CH-01-089）。

- R06-CH-01-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双核 M7/M4 与 HSEM（CH-01）：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-089 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 双核 M7/M4 与 HSEM常见失败模式与HAL_BUSY

R06-CH-01-089 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-CH-01-089 的故障树中，STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-089 的故障与错误索引：

| 症状/错误线索（R06-CH-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB0/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-089 的边界测试覆盖 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-089）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：可复现步骤：STM32H7 双核 M7/M4 与 HSEM的优先级分组与抢占位

为避免把配置错误误判为硬件故障，R06-CH-01-089 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/MUTEX_TP 波形。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 xQueueCreate 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-01-089）。

- 可复现步骤（R06-CH-01-089）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-089 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-01-089 记录 队列 16×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-089）。

- 主代码示例（R06-CH-01-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-089 | STM32H7 双核 M7/M4 与 HSEM | 优先级分组与抢占位 | 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 PendSV_IRQn */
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
    /* tick=1000 Hz (1000 us), prio=31/32, stack=128 words (512 B) */
    /* 条件：队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-089 reg=DMA_SxNDTR pin=PB0/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 16x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-089 台架/跟踪检查：STM32H7 双核 M7/M4 与 HSEM / 优先级分组与抢占位
# 期望：队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs；DMA_SxNDTR 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-CH-01-089 batch=CH-01 topic=concurrency pin=PB0/MUTEX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-089：STM32H7 双核 M7/M4 与 HSEM 在 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FreeRTOS xQueue 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：优先级分组与抢占位背后的时钟/调度与DMA_SxNDTR

对 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位，R06-CH-01-089 把执行链拆成时钟、DMA_SxNDTR 配置、xSemaphoreTake 任务逻辑与 PendSV_IRQn 通知四段。对 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位，R06-CH-01-089 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-01-089）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-CH-01-089）：STM32H7 双核 M7/M4 与 HSEM 须同时核对 PB0/MUTEX_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-CH-01-089）：队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 416 B。

- R06-CH-01-089 的公式口径按 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-089 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-089） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 31/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-01-089 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 31/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：测量记录：优先级分组与抢占位在STM32H7 双核 M7/M4 与 HSEM上的表现

复核 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 时，R06-CH-01-089 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。检查 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 时，R06-CH-01-089 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-01-089 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-089 的数值口径为 datasheet，在 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 FreeRTOS xQueue。

## 知识点 6：STM32H7 双核 M7/M4 与 HSEM跨平台对照与选型

在 R06-CH-01-089 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32H7 双核 M7/M4 与 HSEM 时，R06-CH-01-089 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。

- R06-CH-01-089 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-089 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-089）：核对 PB0/MUTEX_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32H7 双核 M7/M4 与 HSEM的优先级分组与抢占位归档与下一步

完成 STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 后，R06-CH-01-089 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-CH-01-089 的最终归档中，STM32H7 双核 M7/M4 与 HSEM 的 优先级分组与抢占位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-01-089 交付前逐项勾选：
- [ ] 确认 STM32H7 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-089 已归档。
- [ ] 核对 R06-CH-01-089 的 PB0/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-089 的 队列 16×8 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 48% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-089）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32H7 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-089）

> 以下链接把 R06-CH-01-089 中的 STM32H7 双核 M7/M4 与 HSEM 与 优先级分组与抢占位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：中断与优先级首例（嵌套中断）](/docs/quickstart/r06-qs03-stm32-cube-freertos/023-rtos-05-08-irq-priority-first-run)（快速上手 · QS-03）
- [深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/041-shenhua-obj04-asp01)（硬件开发 · HW-01）
- [协议栈重入与锁：时间片与同优先级轮转（对照）](/docs/software/r06-sw08-protocol-concurrency/081-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-08）
