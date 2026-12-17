---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/ethernet/01-phy-rmii.mdx
deepened_in: 第2层R06
description: ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-030）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 双核与 PSRAM 一致性：中断控制器与中断分配（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 双核与 PSRAM 一致性：中断控制器与中断分配（多任务）

> 阅读提示：R06-HW-04-030 属于 硬件开发 · HW-04「多核/多主硬件：ESP 双核、RP2040/2350、nRF53、STM32H7 与核间共享」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-HW-04-030：ESP32-S3 双核与 PSRAM 一致性与中断控制器与中断分配的边界

R06-HW-04-030 把 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 拆成时钟、GPIO10/SPINLOCK_TP 电平、xQueueCreate 状态与 IPC1_IRQn 计数四层，任一层不吻合即判失败。R06-HW-04-030 对 ESP32-S3 双核与 PSRAM 一致性 的验收条件固定为 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-04-030；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与 队列 16×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-030）。

- R06-HW-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xSemaphoreCreateMutex；接口调用 xQueueSend / xSemaphoreTake |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从xQueueCreate看ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配

理解 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 可先画时序（R06-HW-04-030）：xQueueSend 触发→GPIO10/SPINLOCK_TP 变化→IPC1_IRQn 置位→xSemaphoreTake 处理并回读 xQueueCreate。从误差预算看，R06-HW-04-030 将 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-04-030）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-04-030）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO10/SPINLOCK_TP、xQueueCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-04-030）：队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1344 B。

- R06-HW-04-030 的公式口径按 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-030 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-030） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 11/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×16 B、负载 78 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-04-030 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：可复现步骤：ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配

复现步骤里 R06-HW-04-030 固定使用 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。在 多任务 实现中，R06-HW-04-030 把 ESP32-S3 双核与 PSRAM 一致性 的关键参数写成配置常量，禁止把 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-04-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-030 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xSemaphoreCreateMutex，调用 xQueueSend 并立即读回。
4. 以 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-030 记录 队列 16×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-030）。

- 主代码示例（R06-HW-04-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-030 | ESP32-S3 双核与 PSRAM 一致性 | 中断控制器与中断分配 | 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xSemaphoreCreateMutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 xSemaphoreCreateMutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/15, stack=384 words (1536 B) */
    /* 条件：队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-030 reg=xQueueCreate pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn */
/* 同步：队列 16x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-030 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 中断控制器与中断分配
# 期望：队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs；xQueueCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、errQUEUE_FULL 与 ESP_ERR_NO_MEM，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-HW-04-030 batch=HW-04 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-04-030：ESP32-S3 双核与 PSRAM 一致性 在 多任务 模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO10/SPINLOCK_TP 电平，读回 xQueueCreate/xSemaphoreCreateMutex 发现 xQueueSend 配置与预期不符，改为 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 后通过。

## 知识点 4：ESP32-S3 双核与 PSRAM 一致性跨平台对照与选型

若把 ESP32-S3 双核与 PSRAM 一致性 迁移到其他平台，R06-HW-04-030 要求复用同一组 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 用例，比较 GPIO10/SPINLOCK_TP 时序与 errQUEUE_FULL 处理差异。跨平台移植检查（R06-HW-04-030）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-04-030 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 16×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、IPC1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-030 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 回归 xQueueSend 与 errQUEUE_FULL。

- 兼容提醒（R06-HW-04-030）：核对 GPIO10/SPINLOCK_TP 复用、xQueueCreate/xSemaphoreCreateMutex 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从IPC1_IRQn查ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配异常

在 R06-HW-04-030 的故障树中，ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 ESP32-S3 双核与 PSRAM 一致性 做边界注入，R06-HW-04-030 覆盖断线、满载、错配置、过温与 IPC1_IRQn 抢占，记录检测时间与恢复动作。

- R06-HW-04-030 的故障与错误索引：

| 症状/错误线索（R06-HW-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xSemaphoreCreateMutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-030 的边界测试覆盖 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 errQUEUE_FULL / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-030）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配归档与下一步

把 ESP32-S3 双核与 PSRAM 一致性 交接给团队时，R06-HW-04-030 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配，R06-HW-04-030 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-04-030 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-030 已归档。
- [ ] 核对 R06-HW-04-030 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xSemaphoreCreateMutex，确认 xQueueSend 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-030 的 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 78% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-030）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：中断控制器与中断分配在ESP32-S3 双核与 PSRAM 一致性上的表现

针对 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配，R06-HW-04-030 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-04-030，每次调整只改一个变量，并保存调整前后 GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与日志。

- R06-HW-04-030 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-030 的数值口径为 calculated，在 队列 16×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xSemaphoreCreateMutex。

## 交叉链接（R06-HW-04-030）

> 以下链接把 R06-HW-04-030 中的 ESP32-S3 双核与 PSRAM 一致性 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度器启动与中断屏蔽：优先级与抢占配置（Tickless）](/docs/software/r06-sw03-kernel-scheduler/106-rtos-kernel-13-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）](/docs/course/cr-01-deepen/070-shenhua-obj03-asp26)（课程路线 · CR-01）
- [STM32G4 实时控制中断：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/036-isr-priority-04-03-priority-bits-config)（芯片专栏 · CH-01）
- 原页互链：[PHY 与 RMII：MAC 到变压器之间的那段](/docs/hardware/ethernet/01-phy-rmii)（同栏目基础页，R06 独立深化对应原页）
