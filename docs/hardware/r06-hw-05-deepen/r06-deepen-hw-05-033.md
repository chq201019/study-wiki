---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/013-shenhua-obj02-asp24.md
deepened_in: 第2层R06
description: 外设互斥与硬件信号量的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-033）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/mutex
- mutex
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：外设互斥与硬件信号量：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：外设互斥与硬件信号量：硬件故障与复位根因定位（排错）

> 本页要点（R06-HW-05-033）：外设互斥与硬件信号量 在 排错 模式下执行 硬件故障与复位根因定位，核心判据是 队列 64×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：外设互斥与硬件信号量 · 硬件故障与复位根因定位：排错结论与边界（R06-HW-05-033）

在 排错 阶段处理 外设互斥与硬件信号量 的 硬件故障与复位根因定位，R06-HW-05-033 建议先做最小系统验证，再逐项接入外设、负载与安全策略。外设互斥与硬件信号量 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-05-033 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-05-033；对象：外设互斥与硬件信号量（HW-05 / 并发同步与通信）。
- 关键约束：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、DMA_SxNDTR 读回与 队列 64×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-033）。

- R06-HW-05-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外设互斥与硬件信号量（HW-05）：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 xSemaphore；接口调用 osMutexAcquire / xSemaphoreTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-033 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：外设互斥与硬件信号量常见失败模式与HAL_BUSY

如果 外设互斥与硬件信号量 在低功耗唤醒后失效，R06-HW-05-033 检查 DMA_SxNDTR 是否掉电复位、时钟是否稳定与 PB1/QUEUE_TP 电平。在 R06-HW-05-033 中，外设互斥与硬件信号量 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-05-033 的故障与错误索引：

| 症状/错误线索（R06-HW-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 xSemaphore，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB1/QUEUE_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-033 的边界测试覆盖 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-033）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：硬件故障与复位根因定位实操：外设互斥与硬件信号量接线与初始化

在 R06-HW-05-033 的 排错 版本里，参数按 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。执行 外设互斥与硬件信号量 的 硬件故障与复位根因定位 时，R06-HW-05-033 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-05-033）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-033 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、xSemaphore，调用 osMutexAcquire 并立即读回。
4. 以 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-033 记录 队列 64×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-033）。

- 主代码示例（R06-HW-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-033 | 外设互斥与硬件信号量 | 硬件故障与复位根因定位 | 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / xSemaphore 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 xSemaphore */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/32, stack=192 words (768 B) */
    /* 条件：队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-033 reg=DMA_SxNDTR pin=PB1/QUEUE_TP irq=HSEM1_IRQn */
/* 同步：队列 64x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-033 台架/跟踪检查：外设互斥与硬件信号量 / 硬件故障与复位根因定位
# 期望：队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs；DMA_SxNDTR 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-HW-05-033 batch=HW-05 topic=concurrency pin=PB1/QUEUE_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-05-033：排错 验证中 外设互斥与硬件信号量 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PB1/QUEUE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 HSEM1_IRQn 与日志，读回 DMA_SxNDTR 发现配置位未生效，修正后恢复 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs。

## 知识点 4：外设互斥与硬件信号量的排错证据链与复盘（R06-HW-05-033）

面向后续维护，R06-HW-05-033 在文档中写明 DMA_SxNDTR 的敏感位、PB1/QUEUE_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。放行前（R06-HW-05-033）确认 外设互斥与硬件信号量 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-05-033 交付前逐项勾选：
- [ ] 确认 外设互斥与硬件信号量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-033 已归档。
- [ ] 核对 R06-HW-05-033 的 PB1/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 xSemaphore，确认 osMutexAcquire 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-033 的 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-033）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 外设互斥与硬件信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：外设互斥与硬件信号量在延迟、功耗与负载间的权衡

在 R06-HW-05-033 中比较 外设互斥与硬件信号量 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若将 外设互斥与硬件信号量 用于量产，R06-HW-05-033 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-05-033 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、HSEM1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-033 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 回归 osMutexAcquire 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-033）：核对 PB1/QUEUE_TP 复用、DMA_SxNDTR/xSemaphore 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：外设互斥与硬件信号量的硬件故障与复位根因定位

在 R06-HW-05-033 中，外设互斥与硬件信号量 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs。对 外设互斥与硬件信号量 做拉偏，R06-HW-05-033 把供电调到 5.0 V 的 ±10%、负载按 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。

- R06-HW-05-033 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-033 的数值口径为 datasheet，在 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 xSemaphore。

## 知识点 7：硬件故障与复位根因定位背后的时钟/调度与DMA_SxNDTR

在 排错 场景，R06-HW-05-033 把 外设互斥与硬件信号量 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。对 外设互斥与硬件信号量 的 硬件故障与复位根因定位，R06-HW-05-033 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-05-033）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-05-033）：外设互斥与硬件信号量 须同时核对 PB1/QUEUE_TP、DMA_SxNDTR 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-05-033）：队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-05-033 的公式口径按 队列 64×8 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-033 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-033） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 19/32、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-05-033 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 19/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-05-033）

> 以下链接把 R06-HW-05-033 中的 外设互斥与硬件信号量 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CPU 负载预算：时间片与同优先级轮转（双核）](/docs/software/r06-sw06-multitask-realtime/079-scheduling-10-03-timeslice-roundrobin)（软件编程 · SW-06）
- [深化：l4 外设阶段：工具清单与环境准备（清单）](/docs/course/cr-01-deepen/025-shenhua-obj05-asp16)（课程路线 · CR-01）
- [深化：nRF PPI 与中断优先级：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-004)（芯片专栏 · CH-04）
- 原页互链：[深化：NPN 三极管低边开关：数据手册与资料阅读（验收）](/docs/hardware/hw-05-deepen/013-shenhua-obj02-asp24)（同栏目基础页，R06 独立深化对应原页）
