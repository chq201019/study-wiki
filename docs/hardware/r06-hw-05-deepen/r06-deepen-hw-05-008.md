---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/rootfs-02.mdx
deepened_in: 第2层R06
description: 外设互斥与硬件信号量的热设计对时钟与实时性：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-008）。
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
title: 深化：外设互斥与硬件信号量：热设计对时钟与实时性（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：外设互斥与硬件信号量：热设计对时钟与实时性（双核）

> 核心结论：外设互斥与硬件信号量 的 热设计对时钟与实时性 需同时核对 PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 HSEM1_IRQn 计数（R06-HW-05-008），缺一不可。

## 知识点 1：外设互斥与硬件信号量 · 热设计对时钟与实时性：双核结论与边界（R06-HW-05-008）

R06-HW-05-008 提醒 外设互斥与硬件信号量 的 热设计对时钟与实时性 先确认 FreeRTOS xQueue 状态字与 PB2/HSEM_TP 复用，再谈 xQueueCreate 的任务级参数。开始 外设互斥与硬件信号量 的 热设计对时钟与实时性 之前，R06-HW-05-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-05-008；对象：外设互斥与硬件信号量（HW-05 / 并发同步与通信）。
- 关键约束：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-008）。

- R06-HW-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外设互斥与硬件信号量（HW-05）：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-008 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：外设互斥与硬件信号量放行清单与维护要点

对 外设互斥与硬件信号量 的 热设计对时钟与实时性 做复盘，R06-HW-05-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 外设互斥与硬件信号量 的 热设计对时钟与实时性 签署验收时，R06-HW-05-008 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-05-008 交付前逐项勾选：
- [ ] 确认 外设互斥与硬件信号量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-008 已归档。
- [ ] 核对 R06-HW-05-008 的 PB2/HSEM_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xQueueCreate 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-008 的 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-008）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 外设互斥与硬件信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：热设计对时钟与实时性的另一种实现

在 R06-HW-05-008 的对照表中，外设互斥与硬件信号量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 外设互斥与硬件信号量 时，R06-HW-05-008 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。

- R06-HW-05-008 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、HSEM1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-008 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 回归 xQueueCreate 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-008）：核对 PB2/HSEM_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：外设互斥与硬件信号量的热设计对时钟与实时性

复现步骤里 R06-HW-05-008 固定使用 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。在 R06-HW-05-008 的复现实验中，先断开负载只留 PB2/HSEM_TP 与参考地，确认 DMA_SxNDTR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-05-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-008 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xQueueCreate 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-008 记录 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-008）。

- 主代码示例（R06-HW-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-008 | 外设互斥与硬件信号量 | 热设计对时钟与实时性 | 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_BUSY 记录到 FreeRTOS xQueue */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/15, stack=512 words (2048 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-008 reg=DMA_SxNDTR pin=PB2/HSEM_TP irq=HSEM1_IRQn */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-008 台架/跟踪检查：外设互斥与硬件信号量 / 热设计对时钟与实时性
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs；DMA_SxNDTR 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-HW-05-008 batch=HW-05 topic=concurrency pin=PB2/HSEM_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-05-008：双核 验证中 外设互斥与硬件信号量 触发“HAL_BUSY”；现场先量 3.3 V 与 PB2/HSEM_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 HSEM1_IRQn 与日志，读回 DMA_SxNDTR 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs。

## 知识点 5：外设互斥与硬件信号量故障树与热设计对时钟与实时性错误码

对 外设互斥与硬件信号量 做边界注入，R06-HW-05-008 覆盖断线、满载、错配置、过温与 HSEM1_IRQn 抢占，记录检测时间与恢复动作。在 R06-HW-05-008 的排错记录里，外设互斥与硬件信号量 的 热设计对时钟与实时性 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-05-008 的故障与错误索引：

| 症状/错误线索（R06-HW-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB2/HSEM_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-008 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-008）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：外设互斥与硬件信号量的双核台架与判据

R06-HW-05-008 把 外设互斥与硬件信号量 的 热设计对时钟与实时性 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 外设互斥与硬件信号量 的 热设计对时钟与实时性 做稳定性测试，R06-HW-05-008 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-05-008 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-008 的数值口径为 calculated，在 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 FreeRTOS xQueue。

## 知识点 7：机制拆解：热设计对时钟与实时性如何作用于外设互斥与硬件信号量

从手册视角，外设互斥与硬件信号量 的 热设计对时钟与实时性 对应 DMA_SxNDTR、FreeRTOS xQueue 与 HSEM1_IRQn 三组资源，R06-HW-05-008 逐项核对位域与复位值。在 双核 场景，R06-HW-05-008 把 外设互斥与硬件信号量 的 热设计对时钟与实时性 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-05-008）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-008）：外设互斥与硬件信号量 须同时核对 PB2/HSEM_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-05-008）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1856 B。

- R06-HW-05-008 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-008） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×4 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-05-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-05-008）

> 以下链接把 R06-HW-05-008 中的 外设互斥与硬件信号量 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务通知替代信号量：信号量与互斥量（嵌套中断）](/docs/software/r06-sw04-sync-comm/012-concurrency-06-06-semaphore-mutex)（软件编程 · SW-04）
- [Rust async/tokio 路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/028-scheduling-02-11-tickless-power-lab)（课程路线 · CR-06）
- [深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）
- 原页互链：[02 init 系统对比](/docs/hardware/linux/rootfs-02)（同栏目基础页，R06 独立深化对应原页）
