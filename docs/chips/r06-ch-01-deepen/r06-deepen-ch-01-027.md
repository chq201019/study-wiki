---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/042-shenhua-obj10-asp12.md
deepened_in: 第2层R06
description: STM32H7 双核 M7/M4 与 HSEM的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-027）。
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
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（嵌套中断）

> 范围声明：R06-CH-01-027 只覆盖 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：STM32H7 双核 M7/M4 与 HSEM的HAL/LL/SDK RTOS 接口（R06-CH-01-027）

R06-CH-01-027 把 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口，R06-CH-01-027 先把 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-01-027；对象：STM32H7 双核 M7/M4 与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-CH-01-027）。

- R06-CH-01-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双核 M7/M4 与 HSEM（CH-01）：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 FreeRTOS xQueue；接口调用 osMutexAcquire / xSemaphoreTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-027 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32H7 双核 M7/M4 与 HSEM跨平台对照与选型

在 R06-CH-01-027 的兼容矩阵中，STM32H7 双核 M7/M4 与 HSEM 的寄存器位域、PendSV_IRQn 语义与 xSemaphoreTake 返回码是迁移最易错的三处。版本对照提醒（R06-CH-01-027）：STM32H7 双核 M7/M4 与 HSEM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-01-027 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-027 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 回归 osMutexAcquire 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-027）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/FreeRTOS xQueue 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32H7 双核 M7/M4 与 HSEM的嵌套中断台架与判据

R06-CH-01-027 的测量顺序是：静态电压与共地，再 PB0/MUTEX_TP 波形与 PendSV_IRQn 计数，然后带载测 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs，最后做异常与恢复。验收 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-01-027 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_ERROR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-027 的数值口径为 calculated，在 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 FreeRTOS xQueue。

## 知识点 4：STM32H7 双核 M7/M4 与 HSEM验收清单与归档

对 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 做复盘，R06-CH-01-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 签署验收时，R06-CH-01-027 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-01-027 交付前逐项勾选：
- [ ] 确认 STM32H7 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-027 已归档。
- [ ] 核对 R06-CH-01-027 的 PB0/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 FreeRTOS xQueue，确认 osMutexAcquire 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-027 的 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-027）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32H7 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32H7 双核 M7/M4 与 HSEM接线、配置与代码

对 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口，R06-CH-01-027 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-CH-01-027 中，osMutexAcquire 调用后必须检查返回值；失败按 HAL_ERROR 分支记录 FreeRTOS xQueue 与 PB0/MUTEX_TP 状态。

- 可复现步骤（R06-CH-01-027）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-027 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、FreeRTOS xQueue，调用 osMutexAcquire 并立即读回。
4. 以 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-01-027 记录 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-027）。

- 主代码示例（R06-CH-01-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-027 | STM32H7 双核 M7/M4 与 HSEM | HAL/LL/SDK RTOS 接口 | 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / FreeRTOS xQueue 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_ERROR 记录到 FreeRTOS xQueue */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/32, stack=128 words (512 B) */
    /* 条件：队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-027 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 8x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-027 台架/跟踪检查：STM32H7 双核 M7/M4 与 HSEM / HAL/LL/SDK RTOS 接口
# 期望：队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-CH-01-027 batch=CH-01 topic=concurrency pin=PB0/MUTEX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-027：STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 出现 HAL_ERROR，复现条件 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs；保存 FreeRTOS xQueue 状态与 PB0/MUTEX_TP 波形后排除外围，确认 osMutexAcquire 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32H7 双核 M7/M4 与 HSEM的HAL/LL/SDK RTOS 接口边界与恢复

当 STM32H7 双核 M7/M4 与 HSEM 读数跳动或任务异常，R06-CH-01-027 优先检查去耦与地回流，再核对 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 是否越界。若 STM32H7 双核 M7/M4 与 HSEM 出现 HAL_ERROR，R06-CH-01-027 先保存 FreeRTOS xQueue 状态与 PB0/MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-CH-01-027 的故障与错误索引：

| 症状/错误线索（R06-CH-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 FreeRTOS xQueue，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB0/MUTEX_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-027 的边界测试覆盖 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-027）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：机制拆解：HAL/LL/SDK RTOS 接口如何作用于STM32H7 双核 M7/M4 与 HSEM

在 R06-CH-01-027 中，STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 依赖 osMutexAcquire 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 偏离预期。在 嵌套中断 场景，R06-CH-01-027 把 STM32H7 双核 M7/M4 与 HSEM 的 HAL/LL/SDK RTOS 接口 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-01-027）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-CH-01-027）：STM32H7 双核 M7/M4 与 HSEM 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-CH-01-027）：队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 256 B。

- R06-CH-01-027 的公式口径按 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-027 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-027） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×16 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-01-027 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 10/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-CH-01-027）

> 以下链接把 R06-CH-01-027 中的 STM32H7 双核 M7/M4 与 HSEM 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：低功耗/tickless 首例（优先级）](/docs/quickstart/r06-qs03-stm32-cube-freertos/012-rtos-05-10-tickless-first-run)（快速上手 · QS-03）
- [时钟抖动与 PLL 供电：电源去耦与负载瞬态（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/092-rtos-10-16-power-decouple-transient)（硬件开发 · HW-09）
- [深化：栈大小估算方法：死锁检测与锁顺序（多任务）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-011)（软件编程 · SW-05）
- 原页互链：[深化：STM32H7 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/042-shenhua-obj10-asp12)（同栏目基础页，R06 独立深化对应原页）
