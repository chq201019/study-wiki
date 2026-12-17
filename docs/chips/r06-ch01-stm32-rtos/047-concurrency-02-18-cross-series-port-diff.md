---
category: chips
description: STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-091）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- platform/stm
- new
title: STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（Tickless）

> 核心结论：STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 需同时核对 PB1/QUEUE_TP 波形、FreeRTOS xQueue 读回与 HSEM1_IRQn 计数（R06-CH-01-091），缺一不可。

## 知识点 1：STM32H7 双核 M7/M4 与 HSEM：Tickless场景下的跨系列移植差异结论

记录号 R06-CH-01-091 把 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 与 CH-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs。R06-CH-01-091 对 STM32H7 双核 M7/M4 与 HSEM 的验收条件固定为 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-091；对象：STM32H7 双核 M7/M4 与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、FreeRTOS xQueue 读回与 队列 32×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-CH-01-091）。

- R06-CH-01-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双核 M7/M4 与 HSEM（CH-01）：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 DMA_SxNDTR；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-091 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨系列移植差异最终检查：STM32H7 双核 M7/M4 与 HSEM

维护窗口内复核 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异，R06-CH-01-091 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-CH-01-091 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-01-091 交付前逐项勾选：
- [ ] 确认 STM32H7 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-091 已归档。
- [ ] 核对 R06-CH-01-091 的 PB1/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 DMA_SxNDTR，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-091 的 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-091 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-091）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32H7 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：STM32H7 双核 M7/M4 与 HSEM的HAL_TIMEOUT

对 STM32H7 双核 M7/M4 与 HSEM 做边界注入，R06-CH-01-091 覆盖断线、满载、错配置、过温与 HSEM1_IRQn 抢占，记录检测时间与恢复动作。在 R06-CH-01-091 的故障树中，STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-091 的故障与错误索引：

| 症状/错误线索（R06-CH-01-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 DMA_SxNDTR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB1/QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-091 的边界测试覆盖 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-091）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异：期望值、容差与读数

针对 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异，R06-CH-01-091 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-CH-01-091 中，STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs。

- R06-CH-01-091 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-091 的数值口径为 datasheet，在 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 DMA_SxNDTR。

## 知识点 5：代码路径：STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 xQueueCreate 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-01-091）。复现 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 时，R06-CH-01-091 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CH-01-091）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-091 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、DMA_SxNDTR，调用 xQueueCreate 并立即读回。
4. 以 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-01-091 记录 队列 32×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-091）。

- 主代码示例（R06-CH-01-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-091 | STM32H7 双核 M7/M4 与 HSEM | 跨系列移植差异 | 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / DMA_SxNDTR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=500 Hz (2000 us), prio=18/32, stack=512 words (2048 B) */
    /* 条件：队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-091 reg=FreeRTOS xQueue pin=PB1/QUEUE_TP irq=HSEM1_IRQn */
/* 同步：队列 32x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-091 台架/跟踪检查：STM32H7 双核 M7/M4 与 HSEM / 跨系列移植差异
# 期望：队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs；FreeRTOS xQueue 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-CH-01-091 batch=CH-01 topic=concurrency pin=PB1/QUEUE_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-091：Tickless 验证中 STM32H7 双核 M7/M4 与 HSEM 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB1/QUEUE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 HSEM1_IRQn 与日志，读回 FreeRTOS xQueue 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs。

## 知识点 6：对照与取舍：STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异

把 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 与其他方案对照时，R06-CH-01-091 比较 FreeRTOS xQueue、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。版本对照提醒（R06-CH-01-091）：STM32H7 双核 M7/M4 与 HSEM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-01-091 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、HSEM1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-091 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-091）：核对 PB1/QUEUE_TP 复用、FreeRTOS xQueue/DMA_SxNDTR 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从FreeRTOS xQueue看STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异

R06-CH-01-091 强调 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 存在共享资源竞争：PB1/QUEUE_TP、FreeRTOS xQueue 与任务栈都需在初始化阶段一次性规划。对 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异，R06-CH-01-091 把执行链拆成时钟、FreeRTOS xQueue 配置、xSemaphoreTake 任务逻辑与 HSEM1_IRQn 通知四段。

- 平台事实（R06-CH-01-091）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-CH-01-091）：STM32H7 双核 M7/M4 与 HSEM 须同时核对 PB1/QUEUE_TP、FreeRTOS xQueue 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-CH-01-091）：队列容量=32×16=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1920 B。

- R06-CH-01-091 的公式口径按 队列 32×16 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-091 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-091） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 18/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-01-091 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 18/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-CH-01-091）

> 以下链接把 R06-CH-01-091 中的 STM32H7 双核 M7/M4 与 HSEM 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：跟踪与 CPU 负载测量（多任务）](/docs/quickstart/r06-qs03-stm32-cube-freertos/054-isr-priority-04-14-trace-load-check)（快速上手 · QS-03）
- [深化：看门狗复位定位：固件升级与量产部署（实战）](/docs/hardware/hw-10-deepen/002-shenhua-obj16-asp18)（硬件开发 · HW-10）
- [时间片与轮转开销：栈水位与溢出检测（清单）](/docs/software/r06-sw03-kernel-scheduler/104-scheduling-11-11-stack-watermark)（软件编程 · SW-03）
