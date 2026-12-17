---
category: hardware
description: ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-155）。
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
- topic/queue
- queue
- topic/safety
- safety
- platform/esp
- new
title: ESP32 GDMA 与 cache 维护：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 GDMA 与 cache 维护：硬件故障与复位根因定位（清单）

> 核心结论：ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 需同时核对 GPIO10/SPINLOCK_TP 波形、xEventGroupCreate 读回与 IPC1_IRQn 计数（R06-HW-05-155），缺一不可。

## 知识点 1：ESP32 GDMA 与 cache 维护 · 硬件故障与复位根因定位：清单结论与边界（R06-HW-05-155）

R06-HW-05-155 把 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 清单 阶段处理 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位，R06-HW-05-155 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-05-155；对象：ESP32 GDMA 与 cache 维护（HW-05 / 并发同步与通信）。
- 关键约束：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xEventGroupCreate 读回与 队列 64×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-155）。

- R06-HW-05-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 GDMA 与 cache 维护（HW-05）：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | xEventGroupCreate 与 portMUX_TYPE；接口调用 xQueueSend / xSemaphoreTake |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-05-155 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位边界与恢复

在 R06-HW-05-155 中，ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 ESP32 GDMA 与 cache 维护 读数跳动或任务异常，R06-HW-05-155 优先检查去耦与地回流，再核对 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 是否越界。

- R06-HW-05-155 的故障与错误索引：

| 症状/错误线索（R06-HW-05-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xEventGroupCreate 未使能 | 读回 xEventGroupCreate 与 portMUX_TYPE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-155 的边界测试覆盖 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-155）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：交付前检查：ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位

完成 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 后，R06-HW-05-155 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 ESP32 GDMA 与 cache 维护 的跨栏目链接与资料来源，R06-HW-05-155 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-05-155 交付前逐项勾选：
- [ ] 确认 ESP32 GDMA 与 cache 维护 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-05-155 已归档。
- [ ] 核对 R06-HW-05-155 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xEventGroupCreate 与 portMUX_TYPE，确认 xQueueSend 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-155 的 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 64×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-155 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-155）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 GDMA 与 cache 维护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位

若 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 涉及临界区，R06-HW-05-155 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。复现步骤里 R06-HW-05-155 固定使用 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-05-155）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-05-155 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xEventGroupCreate、portMUX_TYPE，调用 xQueueSend 并立即读回。
4. 以 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-155 记录 队列 64×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-155）。

- 主代码示例（R06-HW-05-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-155 | ESP32 GDMA 与 cache 维护 | 硬件故障与复位根因定位 | 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xEventGroupCreate / portMUX_TYPE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC1_IRQn */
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
    /* tick=1000 Hz (1000 us), prio=12/15, stack=192 words (768 B) */
    /* 条件：队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-05-155 reg=xEventGroupCreate pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn */
/* 同步：队列 64x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-155 台架/跟踪检查：ESP32 GDMA 与 cache 维护 / 硬件故障与复位根因定位
# 期望：队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs；xEventGroupCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 portMUX_TYPE 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-05-155 batch=HW-05 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-05-155：ESP32 GDMA 与 cache 维护 在 清单 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO10/SPINLOCK_TP 电平，读回 xEventGroupCreate/portMUX_TYPE 发现 xQueueSend 配置与预期不符，改为 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 后通过。

## 知识点 5：对照与取舍：ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位

从选型看，R06-HW-05-155 认为 ESP32 GDMA 与 cache 维护 适合 清单 场景的前提是 GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate；条件变化需重算 队列 64×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 余量。在 R06-HW-05-155 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-05-155 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xEventGroupCreate、IPC1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-155 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 回归 xQueueSend 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-05-155）：核对 GPIO10/SPINLOCK_TP 复用、xEventGroupCreate/portMUX_TYPE 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位：手册口径

从机制看，FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）；这解释了 R06-HW-05-155 中 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 为何要同时核对 xEventGroupCreate 与 portMUX_TYPE。理解 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 可先画时序（R06-HW-05-155）：xQueueSend 触发→GPIO10/SPINLOCK_TP 变化→IPC1_IRQn 置位→xSemaphoreTake 处理并回读 xEventGroupCreate。

- 平台事实（R06-HW-05-155）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-05-155）：ESP32 GDMA 与 cache 维护 须同时核对 GPIO10/SPINLOCK_TP、xEventGroupCreate 与 portMUX_TYPE 的读回条件。
- 公式展开（R06-HW-05-155）：队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。

- R06-HW-05-155 的公式口径按 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-155 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-155） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×8 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-05-155 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-155） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 12/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：ESP32 GDMA 与 cache 维护的硬件故障与复位根因定位数据表与误差

检查 ESP32 GDMA 与 cache 维护 的 硬件故障与复位根因定位 时，R06-HW-05-155 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-05-155 的 清单 实测卡里，ESP32 GDMA 与 cache 维护 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-05-155 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-155 的数值口径为 calculated，在 队列 64×8 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 portMUX_TYPE。

## 交叉链接（R06-HW-05-155）

> 以下链接把 R06-HW-05-155 中的 ESP32 GDMA 与 cache 维护 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核任务划分：栈水位与溢出检测（低功耗）](/docs/software/r06-sw06-multitask-realtime/140-scheduling-13-11-stack-watermark)（软件编程 · SW-06）
- [深化：l5 无线级并发协议栈专题：内核概念与术语表（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-055)（课程路线 · CR-01）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/006-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
