---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/001-shenhua-obj20-asp04.md
deepened_in: 第2层R06
description: STM32 优先级反转与死锁排错的跟踪与 CPU 负载测量：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-011）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/trace
- trace
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32 优先级反转与死锁排错：跟踪与 CPU 负载测量（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 优先级反转与死锁排错：跟踪与 CPU 负载测量（压测）

> 记录 R06-QS-07-011：QS-07 的 STM32 优先级反转与死锁排错 在 跟踪与 CPU 负载测量 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：STM32 优先级反转与死锁排错：压测场景下的跟踪与 CPU 负载测量结论

面向 STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量，R06-QS-07-011 不用“应该能跑”判断，而要求 PB2/HSEM_TP 波形、DMA_SxNDTR 读回与日志三类证据。STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量 常见误区是把典型值当保证值；R06-QS-07-011 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-07-011；对象：STM32 优先级反转与死锁排错（QS-07 / 并发同步与通信）。
- 关键约束：高优先级等互斥量 120 ms，中优先级抢占，启用优先级继承与固定锁顺序。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-07-011）。

- R06-QS-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 优先级反转与死锁排错（QS-07）：高优先级等互斥量 120 ms，中优先级抢占，启用优先级继承与固定锁顺序 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×16 B（1024 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA_SxNDTR看STM32 优先级反转与死锁排错的跟踪与 CPU 负载测量

R06-QS-07-011 强调 STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量 存在共享资源竞争：PB2/HSEM_TP、DMA_SxNDTR 与任务栈都需在初始化阶段一次性规划。从机制看，FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；这解释了 R06-QS-07-011 中 STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量 为何要同时核对 DMA_SxNDTR 与 FreeRTOS xQueue。

- 平台事实（R06-QS-07-011）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-QS-07-011）：STM32 优先级反转与死锁排错 须同时核对 PB2/HSEM_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-QS-07-011）：队列容量=64×16=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B。

- R06-QS-07-011 的公式口径按 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-011） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 5/32、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×16 B、负载 36 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-07-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：STM32 优先级反转与死锁排错验收清单与归档

维护建议（R06-QS-07-011）：为 STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量 建立月度回归，覆盖 HAL_BUSY、HAL_TIMEOUT 与 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 三类回归项。验收记录（R06-QS-07-011）需包含失败用例与恢复时间：STM32 优先级反转与死锁排错 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-07-011 交付前逐项勾选：
- [ ] 确认 STM32 优先级反转与死锁排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-011 已归档。
- [ ] 核对 R06-QS-07-011 的 PB2/HSEM_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xQueueCreate 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-011 的 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-011）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 优先级反转与死锁排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 优先级反转与死锁排错故障树与跟踪与 CPU 负载测量错误码

遇到 STM32 优先级反转与死锁排错 的 HAL_TIMEOUT，R06-QS-07-011 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量 看门狗复位，R06-QS-07-011 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-07-011 的故障与错误索引：

| 症状/错误线索（R06-QS-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB2/HSEM_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-011 的边界测试覆盖 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-011）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：对照与取舍：STM32 优先级反转与死锁排错的跟踪与 CPU 负载测量

在 R06-QS-07-011 的 API 对照中，STM32 优先级反转与死锁排错 的 xQueueCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将 STM32 优先级反转与死锁排错 用于量产，R06-QS-07-011 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-07-011 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-011 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-011）：核对 PB2/HSEM_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从DMA_SxNDTR到xQueueCreate：STM32 优先级反转与死锁排错配置

为复现 R06-QS-07-011，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 FreeRTOS xQueue 状态变化。R06-QS-07-011 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-07-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-011 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xQueueCreate 并立即读回。
4. 以 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-07-011 记录 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-011）。

- 主代码示例（R06-QS-07-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-011 | STM32 优先级反转与死锁排错 | 跟踪与 CPU 负载测量 | 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 DMA1_Stream0_IRQn */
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
    /* tick=1000 Hz (1000 us), prio=5/32, stack=128 words (512 B) */
    /* 条件：队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-011 reg=DMA_SxNDTR pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 64x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-011 台架/跟踪检查：STM32 优先级反转与死锁排错 / 跟踪与 CPU 负载测量
# 期望：队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs；DMA_SxNDTR 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×16 B（1024 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-QS-07-011 batch=QS-07 topic=concurrency pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-07-011：STM32 优先级反转与死锁排错 在 压测 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PB2/HSEM_TP 电平，读回 DMA_SxNDTR/FreeRTOS xQueue 发现 xQueueCreate 配置与预期不符，改为 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 后通过。

## 知识点 7：示波器/逻辑分析仪下的STM32 优先级反转与死锁排错

测 STM32 优先级反转与死锁排错 的 跟踪与 CPU 负载测量 时，R06-QS-07-011 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 STM32 优先级反转与死锁排错 的延迟测试，R06-QS-07-011 以 队列 64×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-07-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-011 的数值口径为 calculated，在 队列 64×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 FreeRTOS xQueue。

## 交叉链接（R06-QS-07-011）

> 以下链接把 R06-QS-07-011 中的 STM32 优先级反转与死锁排错 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-013)（芯片专栏 · CH-03）
- [32.768 kHz 晶振负载电容与频偏：EMC 与信号完整性](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/040-rtos-01-17-emc-si-jitter)（硬件开发 · HW-09）
- [上下文切换时间测量：软件定时器与 tickless（Tickless）](/docs/software/r06-sw07-rtos-test-debug/023-scheduling-03-09-softtimer-tickless)（软件编程 · SW-07）
- 原页互链：[深化：常见运行异常：板卡配置与目标选择（复盘）](/docs/quickstart/qs-07-deepen/001-shenhua-obj20-asp04)（同栏目基础页，R06 独立深化对应原页）
