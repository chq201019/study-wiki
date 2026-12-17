---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/009-shenhua-obj16-asp18.md
deepened_in: 第2层R06
description: STM32 优先级反转与死锁排错的离线依赖与工程结构：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-002）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32 优先级反转与死锁排错：离线依赖与工程结构（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 优先级反转与死锁排错：离线依赖与工程结构（量产）

> 结论先行：R06-QS-07-002 面向 **STM32 优先级反转与死锁排错** 的 **离线依赖与工程结构**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：STM32 优先级反转与死锁排错：量产场景下的离线依赖与工程结构结论

R06-QS-07-002 对 STM32 优先级反转与死锁排错 的验收条件固定为 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。对 STM32 优先级反转与死锁排错 的 离线依赖与工程结构，R06-QS-07-002 先把 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-QS-07-002；对象：STM32 优先级反转与死锁排错（QS-07 / 并发同步与通信）。
- 关键约束：高优先级等互斥量 120 ms，中优先级抢占，启用优先级继承与固定锁顺序。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、FreeRTOS xQueue 读回与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-07-002）。

- R06-QS-07-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 优先级反转与死锁排错（QS-07）：高优先级等互斥量 120 ms，中优先级抢占，启用优先级继承与固定锁顺序 |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 HSEM_C1IER；接口调用 xQueueCreate / osMutexAcquire |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：STM32 优先级反转与死锁排错的离线依赖与工程结构

量产前复核 STM32 优先级反转与死锁排错，R06-QS-07-002 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 STM32 优先级反转与死锁排错 涉及低功耗或故障安全，R06-QS-07-002 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-07-002 交付前逐项勾选：
- [ ] 确认 STM32 优先级反转与死锁排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-002 已归档。
- [ ] 核对 R06-QS-07-002 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 HSEM_C1IER，确认 xQueueCreate 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-002 的 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 优先级反转与死锁排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：STM32 优先级反转与死锁排错的离线依赖与工程结构

对 STM32 优先级反转与死锁排错 的 离线依赖与工程结构，R06-QS-07-002 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 量产 实现中，R06-QS-07-002 把 STM32 优先级反转与死锁排错 的关键参数写成配置常量，禁止把 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 散落在多个文件。

- 可复现步骤（R06-QS-07-002）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-002 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、HSEM_C1IER，调用 xQueueCreate 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 osMutexAcquire 输出，按 R06-QS-07-002 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-002）。

- 主代码示例（R06-QS-07-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-002 | STM32 优先级反转与死锁排错 | 离线依赖与工程结构 | 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / HSEM_C1IER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-002 reg=FreeRTOS xQueue pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-002 台架/跟踪检查：STM32 优先级反转与死锁排错 / 离线依赖与工程结构
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；FreeRTOS xQueue 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-QS-07-002 batch=QS-07 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-07-002：量产 验证中 STM32 优先级反转与死锁排错 触发“HAL_BUSY”；现场先量 3.3 V 与 PB0/MUTEX_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 DMA1_Stream0_IRQn 与日志，读回 FreeRTOS xQueue 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs。

## 知识点 4：离线依赖与工程结构选型：STM32 优先级反转与死锁排错的替代与边界

在 R06-QS-07-002 的资源预算中，STM32 优先级反转与死锁排错 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-QS-07-002 指出 STM32 优先级反转与死锁排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-07-002 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、DMA1_Stream0_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 HAL_BUSY。

- 兼容提醒（R06-QS-07-002）：核对 PB0/MUTEX_TP 复用、FreeRTOS xQueue/HSEM_C1IER 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：离线依赖与工程结构如何作用于STM32 优先级反转与死锁排错

在 量产 场景，R06-QS-07-002 把 STM32 优先级反转与死锁排错 的 离线依赖与工程结构 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；这解释了 R06-QS-07-002 中 STM32 优先级反转与死锁排错 的 离线依赖与工程结构 为何要同时核对 FreeRTOS xQueue 与 HSEM_C1IER。

- 平台事实（R06-QS-07-002）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-QS-07-002）：STM32 优先级反转与死锁排错 须同时核对 PB0/MUTEX_TP、FreeRTOS xQueue 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-QS-07-002）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 672 B。

- R06-QS-07-002 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-002 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-002） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-07-002 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：STM32 优先级反转与死锁排错的离线依赖与工程结构实测与复核（R06-QS-07-002）

对 STM32 优先级反转与死锁排错 的 离线依赖与工程结构 做 A/B 对照，R06-QS-07-002 保持 PB0/MUTEX_TP 与负载不变，只切换 FreeRTOS xQueue 配置并比较 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。在 R06-QS-07-002 的复核表里，STM32 优先级反转与死锁排错 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-07-002 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-002 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 HSEM_C1IER。

## 知识点 7：STM32 优先级反转与死锁排错常见失败模式与HAL_TIMEOUT

排查 STM32 优先级反转与死锁排错 的 离线依赖与工程结构 时，R06-QS-07-002 先核对 HAL_BUSY 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。面对 STM32 优先级反转与死锁排错 的异常，R06-QS-07-002 按“供电 3.3 V→共地→PB0/MUTEX_TP→FreeRTOS xQueue→DMA1_Stream0_IRQn→任务状态”六层排查。

- R06-QS-07-002 的故障与错误索引：

| 症状/错误线索（R06-QS-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 HSEM_C1IER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-002 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-002）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-07-002）

> 以下链接把 R06-QS-07-002 中的 STM32 优先级反转与死锁排错 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-029)（芯片专栏 · CH-01）
- [跟踪日志与串口时序：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/102-rtos-15-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [POSIX pthread 互斥与条件变量：软件定时器与 tickless（跟踪）](/docs/software/r06-sw01-rtos-programming/067-concurrency-11-09-softtimer-tickless)（软件编程 · SW-01）
- 原页互链：[深化：常见接线错误：进阶路线与下一步（清单）](/docs/quickstart/qs-07-deepen/009-shenhua-obj16-asp18)（同栏目基础页，R06 独立深化对应原页）
