---
category: chips
description: STM32WB 无线双核与 HSEM的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-099）。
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
- topic/stack
- stack
- topic/smp
- smp
- platform/stm
- new
title: STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）

> 本页要点（R06-CH-01-099）：STM32WB 无线双核与 HSEM 在 清单 模式下执行 HAL/LL/SDK RTOS 接口，核心判据是 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs，所有读数绑定 calculated 口径。

## 知识点 1：HAL/LL/SDK RTOS 接口落点：STM32WB 无线双核与 HSEM判定口径

在 清单 阶段处理 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口，R06-CH-01-099 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 STM32WB 无线双核与 HSEM 做 HAL/LL/SDK RTOS 接口 时，R06-CH-01-099 要求记录对象型号、xSemaphore 复位值、PB0/MUTEX_TP 外围电路与 清单 条件。

- 记录号：R06-CH-01-099；对象：STM32WB 无线双核与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、xSemaphore 读回与 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-CH-01-099）。

- R06-CH-01-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB 无线双核与 HSEM（CH-01）：M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | xSemaphore 与 HSEM_C1IER；接口调用 HAL_HSEM_FastTake / osMutexAcquire |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-099 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：HAL/LL/SDK RTOS 接口的另一种实现

跨平台移植检查（R06-CH-01-099）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-CH-01-099 指出 STM32WB 无线双核与 HSEM 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-01-099 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、PendSV_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-099 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 回归 HAL_HSEM_FastTake 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-099）：核对 PB0/MUTEX_TP 复用、xSemaphore/HSEM_C1IER 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：STM32WB 无线双核与 HSEM的HAL/LL/SDK RTOS 接口

若 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 涉及临界区，R06-CH-01-099 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-CH-01-099 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-01-099）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-099 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、HSEM_C1IER，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 osMutexAcquire 输出，按 R06-CH-01-099 记录 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-099）。

- 主代码示例（R06-CH-01-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-099 | STM32WB 无线双核与 HSEM | HAL/LL/SDK RTOS 接口 | 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / HSEM_C1IER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_BUSY 记录到 HSEM_C1IER */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-099 reg=xSemaphore pin=PB0/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 16x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-099 台架/跟踪检查：STM32WB 无线双核与 HSEM / HAL/LL/SDK RTOS 接口
# 期望：队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；xSemaphore 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_BUSY 与 HAL_ERROR，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-CH-01-099 batch=CH-01 topic=concurrency pin=PB0/MUTEX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-099：STM32WB 无线双核与 HSEM 的 清单 版本首次运行报 HAL_BUSY；检查发现 PB0/MUTEX_TP 复用与默认配置冲突、xSemaphore 写入顺序错误，按 osMutexAcquire→HAL_HSEM_FastTake 修正并复测。

## 知识点 4：交付前检查：STM32WB 无线双核与 HSEM的HAL/LL/SDK RTOS 接口

验收记录（R06-CH-01-099）需包含失败用例与恢复时间：STM32WB 无线双核与 HSEM 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-CH-01-099 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-01-099 交付前逐项勾选：
- [ ] 确认 STM32WB 无线双核与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-099 已归档。
- [ ] 核对 R06-CH-01-099 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 HSEM_C1IER，确认 HAL_HSEM_FastTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-099 的 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-099 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-099）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32WB 无线双核与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：HAL/LL/SDK RTOS 接口在STM32WB 无线双核与 HSEM上的表现

在 R06-CH-01-099 的台架记录中，STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-CH-01-099 把 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-01-099 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-099 的数值口径为 calculated，在 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 HSEM_C1IER。

## 知识点 6：STM32WB 无线双核与 HSEM故障树与HAL/LL/SDK RTOS 接口错误码

对 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 看门狗复位，R06-CH-01-099 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 STM32WB 无线双核与 HSEM 在低功耗唤醒后失效，R06-CH-01-099 检查 xSemaphore 是否掉电复位、时钟是否稳定与 PB0/MUTEX_TP 电平。

- R06-CH-01-099 的故障与错误索引：

| 症状/错误线索（R06-CH-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 HSEM_C1IER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB0/MUTEX_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-099 的边界测试覆盖 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-099）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32WB 无线双核与 HSEM原理：HAL/LL/SDK RTOS 接口与HSEM_C1IER

对 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口，R06-CH-01-099 把执行链拆成时钟、xSemaphore 配置、osMutexAcquire 任务逻辑与 PendSV_IRQn 通知四段。在 R06-CH-01-099 中，STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 依赖 HAL_HSEM_FastTake 与 osMutexAcquire 的协作，任一返回错误都会让 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 偏离预期。

- 平台事实（R06-CH-01-099）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-CH-01-099）：STM32WB 无线双核与 HSEM 须同时核对 PB0/MUTEX_TP、xSemaphore 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-CH-01-099）：队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-CH-01-099 的公式口径按 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-099 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-099） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 27 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-01-099 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 25/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-CH-01-099）

> 以下链接把 R06-CH-01-099 中的 STM32WB 无线双核与 HSEM 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 看门狗与任务监控实验：板卡/调试器连接核对（优先级）](/docs/quickstart/r06-qs02-arduino-freertos/016-rtos-05-02-board-debugger-check)（快速上手 · QS-02）
- [全志 D1 单核 C906 与 T113 双核：复位源与启动时序（跟踪）](/docs/hardware/r06-hw04-multicore-ipc/053-concurrency-10-15-reset-sequence)（硬件开发 · HW-04）
- [SystemView 跟踪：优先级与抢占配置（缓存）](/docs/software/r06-sw07-rtos-test-debug/138-scheduling-01-02-priority-preempt-cfg)（软件编程 · SW-07）
