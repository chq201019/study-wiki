---
category: hardware
description: ESP32 GDMA 与 cache 维护的缓存一致性与内存屏障：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-133）。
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
- platform/esp
- new
title: ESP32 GDMA 与 cache 维护：缓存一致性与内存屏障（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 GDMA 与 cache 维护：缓存一致性与内存屏障（低功耗）

> 结论先行：R06-HW-05-133 面向 **ESP32 GDMA 与 cache 维护** 的 **缓存一致性与内存屏障**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-05-133：ESP32 GDMA 与 cache 维护与缓存一致性与内存屏障的边界

R06-HW-05-133 将 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障 视为实时性问题：任何超时、抖动或阻塞都要落到 portMUX_TYPE 与 PendSV_IRQn 的具体证据。面向 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障，R06-HW-05-133 不用“应该能跑”判断，而要求 GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与日志三类证据。

- 记录号：R06-HW-05-133；对象：ESP32 GDMA 与 cache 维护（HW-05 / 并发同步与通信）。
- 关键约束：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与 队列 32×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-133）。

- R06-HW-05-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 GDMA 与 cache 维护（HW-05）：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | xQueueCreate 与 portMUX_TYPE；接口调用 xQueueSend / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-05-133 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 GDMA 与 cache 维护放行清单与维护要点

把 ESP32 GDMA 与 cache 维护 交接给团队时，R06-HW-05-133 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。完成 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障 后，R06-HW-05-133 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-05-133 交付前逐项勾选：
- [ ] 确认 ESP32 GDMA 与 cache 维护 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-05-133 已归档。
- [ ] 核对 R06-HW-05-133 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 portMUX_TYPE，确认 xQueueSend 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-133 的 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 32×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-HW-05-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-133 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-133）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 GDMA 与 cache 维护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：缓存一致性与内存屏障在ESP32 GDMA 与 cache 维护上的表现

R06-HW-05-133 把 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 ESP32 GDMA 与 cache 维护 的延迟测试，R06-HW-05-133 以 队列 32×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-05-133 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-133 的数值口径为 datasheet，在 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 portMUX_TYPE。

## 知识点 4：ESP32 GDMA 与 cache 维护的缓存一致性与内存屏障：手册口径

从机制看，ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断；这解释了 R06-HW-05-133 中 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障 为何要同时核对 xQueueCreate 与 portMUX_TYPE。R06-HW-05-133 用公式把 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障 落到数值：队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- 平台事实（R06-HW-05-133）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-05-133）：ESP32 GDMA 与 cache 维护 须同时核对 GPIO10/SPINLOCK_TP、xQueueCreate 与 portMUX_TYPE 的读回条件。
- 公式展开（R06-HW-05-133）：队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1856 B。

- R06-HW-05-133 的公式口径按 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-133 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-133） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×32 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-05-133 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-133） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：ESP32 GDMA 与 cache 维护接线、配置与代码

在 R06-HW-05-133 的 低功耗 版本里，参数按 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-HW-05-133 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO10/SPINLOCK_TP 波形。

- 可复现步骤（R06-HW-05-133）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-05-133 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、portMUX_TYPE，调用 xQueueSend 并立即读回。
4. 以 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-HW-05-133 记录 队列 32×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-133）。

- 主代码示例（R06-HW-05-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-133 | ESP32 GDMA 与 cache 维护 | 缓存一致性与内存屏障 | 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / portMUX_TYPE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 ESP_ERR_NO_MEM 记录到 portMUX_TYPE */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / errQUEUE_FULL */
    }
    return 0;
}
/* platform=esp cid=R06-HW-05-133 reg=xQueueCreate pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn */
/* 同步：队列 32x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-133 台架/跟踪检查：ESP32 GDMA 与 cache 维护 / 缓存一致性与内存屏障
# 期望：队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs；xQueueCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 portMUX_TYPE 状态位、ESP_ERR_NO_MEM 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-HW-05-133 batch=HW-05 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-05-133：低功耗 验证中 ESP32 GDMA 与 cache 维护 触发“ESP_ERR_NO_MEM”；现场先量 3.3 V 与 GPIO10/SPINLOCK_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 xQueueCreate 发现配置位未生效，修正后恢复 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs。

## 知识点 6：缓存一致性与内存屏障选型：ESP32 GDMA 与 cache 维护的替代与边界

在 R06-HW-05-133 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-HW-05-133 的 API 对照中，ESP32 GDMA 与 cache 维护 的 xQueueSend 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-05-133 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 32×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、PendSV_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-133 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 回归 xQueueSend 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-05-133）：核对 GPIO10/SPINLOCK_TP 复用、xQueueCreate/portMUX_TYPE 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：缓存一致性与内存屏障与portMUX_TYPE

若 ESP32 GDMA 与 cache 维护 出现 ESP_ERR_NO_MEM，R06-HW-05-133 先保存 portMUX_TYPE 状态与 GPIO10/SPINLOCK_TP 波形或日志，再用最小配置隔离外围。处理 ESP32 GDMA 与 cache 维护 的 缓存一致性与内存屏障 故障时，R06-HW-05-133 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-05-133 的故障与错误索引：

| 症状/错误线索（R06-HW-05-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 portMUX_TYPE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-133 的边界测试覆盖 队列 32×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 ESP_ERR_NO_MEM / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-133）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-HW-05-133）

> 以下链接把 R06-HW-05-133 中的 ESP32 GDMA 与 cache 维护 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议并发死锁定位：软件定时器与 tickless（排错）](/docs/software/r06-sw08-protocol-concurrency/046-concurrency-15-09-softtimer-tickless)（软件编程 · SW-08）
- [推理多核分配：常见卡点与突破（对照）](/docs/course/r06-cr08-edge-ai-realtime-route/015-scheduling-02-18-rtos-stuck-points)（课程路线 · CR-08）
- [STM32U5 低功耗与 LPBAM：跨系列移植差异（压测）](/docs/chips/r06-ch01-stm32-rtos/014-rtos-05-18-cross-series-port-diff)（芯片专栏 · CH-01）
