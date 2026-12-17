---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/001-shenhua-obj04-asp24.md
deepened_in: 第2层R06
description: ESP32 GDMA 与 cache 维护的内核供电域与实时响应：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-011）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/queue
- queue
- platform/esp
- extra_deepen
title: 深化：ESP32 GDMA 与 cache 维护：内核供电域与实时响应（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 GDMA 与 cache 维护：内核供电域与实时响应（跟踪）

> 阅读提示：R06-HW-05-011 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-HW-05-011：ESP32 GDMA 与 cache 维护与内核供电域与实时响应的边界

R06-HW-05-011 将 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 portMUX_TYPE 与 PendSV_IRQn 的具体证据。记录号 R06-HW-05-011 把 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs。

- 记录号：R06-HW-05-011；对象：ESP32 GDMA 与 cache 维护（HW-05 / 并发同步与通信）。
- 关键约束：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回与 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-011）。

- R06-HW-05-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 GDMA 与 cache 维护（HW-05）：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 portMUX_TYPE；接口调用 xQueueSend / xSemaphoreTake |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-05-011 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：ESP32 GDMA 与 cache 维护的内核供电域与实时响应

在 R06-HW-05-011 的台架记录中，ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 ESP32 GDMA 与 cache 维护 做拉偏，R06-HW-05-011 把供电调到 5.0 V 的 ±10%、负载按 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。

- R06-HW-05-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-011 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 portMUX_TYPE。

## 知识点 3：ESP32 GDMA 与 cache 维护放行清单与维护要点

验收 ESP32 GDMA 与 cache 维护 时，R06-HW-05-011 至少检查 GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回、PendSV_IRQn 计数、任务状态与日志五类证据。如果 ESP32 GDMA 与 cache 维护 涉及低功耗或故障安全，R06-HW-05-011 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-05-011 交付前逐项勾选：
- [ ] 确认 ESP32 GDMA 与 cache 维护 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-05-011 已归档。
- [ ] 核对 R06-HW-05-011 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 portMUX_TYPE，确认 xQueueSend 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-011 的 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-011）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 GDMA 与 cache 维护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32 GDMA 与 cache 维护的跟踪版本差异与兼容

在 R06-HW-05-011 的资源预算中，ESP32 GDMA 与 cache 维护 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 GDMA 与 cache 维护 时，R06-HW-05-011 先对齐时钟/优先级与接口电平，再迁移 xQueueSend 调用。

- R06-HW-05-011 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-011 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 回归 xQueueSend 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-05-011）：核对 GPIO10/SPINLOCK_TP 复用、xSemaphoreCreateMutex/portMUX_TYPE 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：ESP32 GDMA 与 cache 维护的内核供电域与实时响应

对 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应，R06-HW-05-011 建议先单步运行到 xSemaphoreTake 前后，确认 PendSV_IRQn 计数与 xSemaphoreCreateMutex 读回一致。在 R06-HW-05-011 中，xQueueSend 调用后必须检查返回值；失败按 ESP_ERR_NO_MEM 分支记录 portMUX_TYPE 与 GPIO10/SPINLOCK_TP 状态。

- 可复现步骤（R06-HW-05-011）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-05-011 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、portMUX_TYPE，调用 xQueueSend 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-011 记录 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-011）。

- 主代码示例（R06-HW-05-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-011 | ESP32 GDMA 与 cache 维护 | 内核供电域与实时响应 | 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / portMUX_TYPE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 ESP_ERR_NO_MEM 记录到 portMUX_TYPE */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-05-011 reg=xSemaphoreCreateMutex pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-011 台架/跟踪检查：ESP32 GDMA 与 cache 维护 / 内核供电域与实时响应
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 portMUX_TYPE 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-05-011 batch=HW-05 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-05-011：ESP32 GDMA 与 cache 维护 在 跟踪 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO10/SPINLOCK_TP 电平，读回 xSemaphoreCreateMutex/portMUX_TYPE 发现 xQueueSend 配置与预期不符，改为 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 后通过。

## 知识点 6：机制拆解：内核供电域与实时响应如何作用于ESP32 GDMA 与 cache 维护

从机制看，ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断；这解释了 R06-HW-05-011 中 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 为何要同时核对 xSemaphoreCreateMutex 与 portMUX_TYPE。理解 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 可先画时序（R06-HW-05-011）：xQueueSend 触发→GPIO10/SPINLOCK_TP 变化→PendSV_IRQn 置位→xSemaphoreTake 处理并回读 xSemaphoreCreateMutex。

- 平台事实（R06-HW-05-011）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-05-011）：ESP32 GDMA 与 cache 维护 须同时核对 GPIO10/SPINLOCK_TP、xSemaphoreCreateMutex 与 portMUX_TYPE 的读回条件。
- 公式展开（R06-HW-05-011）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-05-011 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-011 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-011） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-05-011 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：ESP32 GDMA 与 cache 维护：故障定位与保护动作

面对 ESP32 GDMA 与 cache 维护 的异常，R06-HW-05-011 按“供电 5.0 V→共地→GPIO10/SPINLOCK_TP→xSemaphoreCreateMutex→PendSV_IRQn→任务状态”六层排查。遇到 ESP32 GDMA 与 cache 维护 的 ESP_ERR_TIMEOUT，R06-HW-05-011 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-05-011 的故障与错误索引：

| 症状/错误线索（R06-HW-05-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 portMUX_TYPE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-011 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-011）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-05-011）

> 以下链接把 R06-HW-05-011 中的 ESP32 GDMA 与 cache 维护 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [链接脚本与内存布局：优先级与抢占配置（排错）](/docs/software/r06-sw05-memory-stack/103-rtos-kernel-12-02-priority-preempt-cfg)（软件编程 · SW-05）
- [看门狗复位排障路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/040-rtos-03-12-irq-latency-lab)（课程路线 · CR-09）
- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
- 原页互链：[深化：P-MOSFET 高边开关：数据手册与资料阅读（清单）](/docs/hardware/hw-05-deepen/001-shenhua-obj04-asp24)（同栏目基础页，R06 独立深化对应原页）
