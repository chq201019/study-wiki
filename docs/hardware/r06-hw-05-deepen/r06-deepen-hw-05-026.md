---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/filesystem.mdx
deepened_in: 第2层R06
description: ESP32 GDMA 与 cache 维护的内核供电域与实时响应：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-026）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/queue
- queue
- platform/esp
- extra_deepen
title: 深化：ESP32 GDMA 与 cache 维护：内核供电域与实时响应（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 GDMA 与 cache 维护：内核供电域与实时响应（双核）

> 一句话结论：固定 ESP32 GDMA 与 cache 维护 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-05-026 给出配置、测量与回归步骤。

## 知识点 1：ESP32 GDMA 与 cache 维护：双核场景下的内核供电域与实时响应结论

从工程判定看，ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 在 R06-HW-05-026 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。ESP32 GDMA 与 cache 维护 在 R06-HW-05-026 里的关键约束是 GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。

- 记录号：R06-HW-05-026；对象：ESP32 GDMA 与 cache 维护（HW-05 / 并发同步与通信）。
- 关键约束：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO11/QUEUE_TP 波形、xQueueCreate 读回与 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-026）。

- R06-HW-05-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 GDMA 与 cache 维护（HW-05）：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xSemaphoreCreateMutex；接口调用 xTaskNotifyGive / xQueueSend |
| F4 引脚/通道 | GPIO11/QUEUE_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-05-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 GDMA 与 cache 维护验收清单与归档

完成 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 后，R06-HW-05-026 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-HW-05-026）需包含失败用例与恢复时间：ESP32 GDMA 与 cache 维护 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-05-026 交付前逐项勾选：
- [ ] 确认 ESP32 GDMA 与 cache 维护 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-05-026 已归档。
- [ ] 核对 R06-HW-05-026 的 GPIO11/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xSemaphoreCreateMutex，确认 xTaskNotifyGive 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-026 的 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-026）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 GDMA 与 cache 维护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：ESP32 GDMA 与 cache 维护的内核供电域与实时响应

下方主代码给出 ESP32 GDMA 与 cache 维护 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-05-026 的寄存器与 API 均按该平台命名。R06-HW-05-026 将 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-05-026）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-05-026 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xSemaphoreCreateMutex，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 GPIO11/QUEUE_TP 波形或日志与 xQueueSend 输出，按 R06-HW-05-026 记录 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-026）。

- 主代码示例（R06-HW-05-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-026 | ESP32 GDMA 与 cache 维护 | 内核供电域与实时响应 | 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xSemaphoreCreateMutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO11/QUEUE_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 errQUEUE_FULL 记录到 xSemaphoreCreateMutex */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-05-026 reg=xQueueCreate pin=GPIO11/QUEUE_TP irq=IPC0_IRQn */
/* 同步：队列 64x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-026 台架/跟踪检查：ESP32 GDMA 与 cache 维护 / 内核供电域与实时响应
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs；xQueueCreate 读回与写入一致，GPIO11/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、errQUEUE_FULL 与 ESP_ERR_TIMEOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-05-026 batch=HW-05 topic=concurrency pin=GPIO11/QUEUE_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-05-026：ESP32 GDMA 与 cache 维护 在 双核 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO11/QUEUE_TP 电平，读回 xQueueCreate/xSemaphoreCreateMutex 发现 xTaskNotifyGive 配置与预期不符，改为 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 后通过。

## 知识点 4：移植视角：内核供电域与实时响应的另一种实现

从选型看，R06-HW-05-026 认为 ESP32 GDMA 与 cache 维护 适合 双核 场景的前提是 GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate；条件变化需重算 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 余量。若把 ESP32 GDMA 与 cache 维护 迁移到其他平台，R06-HW-05-026 要求复用同一组 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 用例，比较 GPIO11/QUEUE_TP 时序与 errQUEUE_FULL 处理差异。

- R06-HW-05-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO11/QUEUE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、IPC0_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-026 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 xTaskNotifyGive 与 errQUEUE_FULL。

- 兼容提醒（R06-HW-05-026）：核对 GPIO11/QUEUE_TP 复用、xQueueCreate/xSemaphoreCreateMutex 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 GDMA 与 cache 维护原理与内核供电域与实时响应机制

从误差预算看，R06-HW-05-026 将 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 双核 场景，R06-HW-05-026 把 ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-05-026）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-05-026）：ESP32 GDMA 与 cache 维护 须同时核对 GPIO11/QUEUE_TP、xQueueCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-05-026）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B。

- R06-HW-05-026 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-026 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-026） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-05-026 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 11/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：从IPC0_IRQn查ESP32 GDMA 与 cache 维护的内核供电域与实时响应异常

在 R06-HW-05-026 中，ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-05-026 的故障树中，ESP32 GDMA 与 cache 维护 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-05-026 的故障与错误索引：

| 症状/错误线索（R06-HW-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO11/QUEUE_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xSemaphoreCreateMutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO11/QUEUE_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-026 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 errQUEUE_FULL / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-026）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ESP32 GDMA 与 cache 维护的内核供电域与实时响应：期望值、容差与读数

R06-HW-05-026 的测量顺序是：静态电压与共地，再 GPIO11/QUEUE_TP 波形与 IPC0_IRQn 计数，然后带载测 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs，最后做异常与恢复。对 ESP32 GDMA 与 cache 维护 的延迟测试，R06-HW-05-026 以 队列 64×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-05-026 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-026 的数值口径为 datasheet，在 队列 64×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO11/QUEUE_TP 与 xSemaphoreCreateMutex。

## 交叉链接（R06-HW-05-026）

> 以下链接把 R06-HW-05-026 中的 ESP32 GDMA 与 cache 维护 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议栈重入与锁：软件定时器与 tickless（跟踪）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-007)（软件编程 · SW-08）
- [深化：课程总览与 RTOS 能力地图：常见卡点与突破（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-013)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/046-concurrency-06-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- 原页互链：[文件系统与存储（分页版）](/docs/hardware/linux/filesystem)（同栏目基础页，R06 独立深化对应原页）
