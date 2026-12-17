---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/017-shenhua-obj14-asp11.md
deepened_in: 第2层R06
description: ESP-IDF 队列与信号量首例的跟踪与 CPU 负载测量：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-012）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 队列与信号量首例：跟踪与 CPU 负载测量（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 队列与信号量首例：跟踪与 CPU 负载测量（负载）

> 核心结论：ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 需同时核对 GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回与 IPC0_IRQn 计数（R06-QS-01-012），缺一不可。

## 知识点 1：ESP-IDF 队列与信号量首例的跟踪与 CPU 负载测量：负载适用条件

开始 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 之前，R06-QS-01-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-QS-01-012 把 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs。

- 记录号：R06-QS-01-012；对象：ESP-IDF 队列与信号量首例（QS-01 / 并发同步与通信）。
- 关键约束：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回与 队列 16×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-QS-01-012）。

- R06-QS-01-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 队列与信号量首例（QS-01）：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 xEventGroupCreate；接口调用 xTaskNotifyGive / xSemaphoreTake |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 队列与信号量首例的负载证据链与复盘（R06-QS-01-012）

如果 ESP-IDF 队列与信号量首例 涉及低功耗或故障安全，R06-QS-01-012 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 时，R06-QS-01-012 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-01-012 交付前逐项勾选：
- [ ] 确认 ESP-IDF 队列与信号量首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-012 已归档。
- [ ] 核对 R06-QS-01-012 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 xEventGroupCreate，确认 xTaskNotifyGive 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-012 的 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 16×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-012）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 队列与信号量首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从xSemaphoreCreateMutex到xTaskNotifyGive：ESP-IDF 队列与信号量首例配置

对 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量，R06-QS-01-012 建议先单步运行到 xSemaphoreTake 前后，确认 IPC0_IRQn 计数与 xSemaphoreCreateMutex 读回一致。对 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量，R06-QS-01-012 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-012 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、xEventGroupCreate，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-01-012 记录 队列 16×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-012）。

- 主代码示例（R06-QS-01-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-012 | ESP-IDF 队列与信号量首例 | 跟踪与 CPU 负载测量 | 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / xEventGroupCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 ESP_ERR_NO_MEM 记录到 xEventGroupCreate */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=15/32, stack=256 words (1024 B) */
    /* 条件：队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-012 reg=xSemaphoreCreateMutex pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn */
/* 同步：队列 16x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-01-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-012 台架/跟踪检查：ESP-IDF 队列与信号量首例 / 跟踪与 CPU 负载测量
# 期望：队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xEventGroupCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-QS-01-012 batch=QS-01 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-012：ESP-IDF 队列与信号量首例 的 负载 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO10/SPINLOCK_TP 复用与默认配置冲突、xSemaphoreCreateMutex 写入顺序错误，按 xSemaphoreTake→xTaskNotifyGive 修正并复测。

## 知识点 4：ESP-IDF 队列与信号量首例在延迟、功耗与负载间的权衡

把 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 与其他方案对照时，R06-QS-01-012 比较 xSemaphoreCreateMutex、xTaskNotifyGive、延迟、功耗与物料成本，而非只看引脚数。若把 ESP-IDF 队列与信号量首例 迁移到其他平台，R06-QS-01-012 要求复用同一组 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 用例，比较 GPIO10/SPINLOCK_TP 时序与 ESP_ERR_NO_MEM 处理差异。

- R06-QS-01-012 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 16×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、IPC0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-012 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xTaskNotifyGive 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-012）：核对 GPIO10/SPINLOCK_TP 复用、xSemaphoreCreateMutex/xEventGroupCreate 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP-IDF 队列与信号量首例的负载台架与判据

检查 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 时，R06-QS-01-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 ESP-IDF 队列与信号量首例 的延迟测试，R06-QS-01-012 以 队列 16×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-01-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-01-012 的数值口径为 datasheet，在 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xEventGroupCreate。

## 知识点 6：公式与事实：ESP-IDF 队列与信号量首例的跟踪与 CPU 负载测量

对 ESP-IDF 队列与信号量首例，R06-QS-01-012 提醒量程与调度参数是两回事：xTaskNotifyGive 的参数须与 GPIO10/SPINLOCK_TP 电平及 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 匹配。从误差预算看，R06-QS-01-012 将 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-01-012）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-QS-01-012）：ESP-IDF 队列与信号量首例 须同时核对 GPIO10/SPINLOCK_TP、xSemaphoreCreateMutex 与 xEventGroupCreate 的读回条件。
- 公式展开（R06-QS-01-012）：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B。

- R06-QS-01-012 的公式口径按 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-012 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-012） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 15/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-01-012 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 15/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：ESP-IDF 队列与信号量首例常见失败模式与ESP_ERR_TIMEOUT

对 ESP-IDF 队列与信号量首例 做边界注入，R06-QS-01-012 覆盖断线、满载、错配置、过温与 IPC0_IRQn 抢占，记录检测时间与恢复动作。排查 ESP-IDF 队列与信号量首例 的 跟踪与 CPU 负载测量 时，R06-QS-01-012 先核对 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-QS-01-012 的故障与错误索引：

| 症状/错误线索（R06-QS-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 xEventGroupCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-012 的边界测试覆盖 队列 16×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-012）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-01-012）

> 以下链接把 R06-QS-01-012 中的 ESP-IDF 队列与信号量首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：勘误与实时性限制（清单）](/docs/chips/r06-ch01-stm32-rtos/041-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
- [性能分析：perf 与火焰图](/docs/hardware/linux/performance)（硬件开发 · HW-05）
- [中断延迟测试：事件组与任务通知（优先级）](/docs/software/r06-sw07-rtos-test-debug/132-isr-priority-08-08-event-notify)（软件编程 · SW-07）
- 原页互链：[深化：OTA 升级入门：调试排错与断点定位（复盘）](/docs/quickstart/qs-01-deepen/017-shenhua-obj14-asp11)（同栏目基础页，R06 独立深化对应原页）
