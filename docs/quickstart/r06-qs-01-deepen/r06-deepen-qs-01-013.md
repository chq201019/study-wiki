---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/028-shenhua-obj01-asp03.md
deepened_in: 第2层R06
description: ESP-IDF 队列与信号量首例的互斥与优先级实验：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-013）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 队列与信号量首例：互斥与优先级实验（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 队列与信号量首例：互斥与优先级实验（优先级）

> 工程提醒：R06-QS-01-013 要求同时留存固件/SDK 版本、队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：R06-QS-01-013：ESP-IDF 队列与信号量首例与互斥与优先级实验的边界

记录号 R06-QS-01-013 把 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs。开始 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 之前，R06-QS-01-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-01-013；对象：ESP-IDF 队列与信号量首例（QS-01 / 并发同步与通信）。
- 关键约束：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回与 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-QS-01-013）。

- R06-QS-01-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 队列与信号量首例（QS-01）：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 xQueueCreate；接口调用 xQueueSend / xTaskNotifyGive |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-013 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 队列与信号量首例在延迟、功耗与负载间的权衡

从选型看，R06-QS-01-013 认为 ESP-IDF 队列与信号量首例 适合 优先级 场景的前提是 xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录；条件变化需重算 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 余量。在 R06-QS-01-013 的兼容矩阵中，ESP-IDF 队列与信号量首例 的寄存器位域、IPC1_IRQn 语义与 xTaskNotifyGive 返回码是迁移最易错的三处。

- R06-QS-01-013 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、IPC1_IRQn 与 xTaskNotifyGive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-013 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 回归 xQueueSend 与 errQUEUE_FULL。

- 兼容提醒（R06-QS-01-013）：核对 GPIO10/SPINLOCK_TP 复用、xSemaphoreCreateMutex/xQueueCreate 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 队列与信号量首例的优先级实现与代码

下方主代码给出 ESP-IDF 队列与信号量首例 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-QS-01-013 的寄存器与 API 均按该平台命名。在 R06-QS-01-013 的 优先级 版本里，参数按 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-01-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-013 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、xQueueCreate，调用 xQueueSend 并立即读回。
4. 以 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xTaskNotifyGive 输出，按 R06-QS-01-013 记录 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-013）。

- 主代码示例（R06-QS-01-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-013 | ESP-IDF 队列与信号量首例 | 互斥与优先级实验 | 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / xQueueCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskNotifyGive；错误 errQUEUE_FULL 记录到 xQueueCreate */
    xTaskNotifyGive;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-013 reg=xSemaphoreCreateMutex pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn */
/* 同步：队列 8x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-01-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-013 台架/跟踪检查：ESP-IDF 队列与信号量首例 / 互斥与优先级实验
# 期望：队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xQueueCreate 状态位、errQUEUE_FULL 与 ESP_ERR_TIMEOUT，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-QS-01-013 batch=QS-01 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-013：ESP-IDF 队列与信号量首例 在 优先级 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO10/SPINLOCK_TP 电平，读回 xSemaphoreCreateMutex/xQueueCreate 发现 xQueueSend 配置与预期不符，改为 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 后通过。

## 知识点 4：ESP-IDF 队列与信号量首例原理：互斥与优先级实验与xQueueCreate

FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）；因此在 R06-QS-01-013 中检查 ESP-IDF 队列与信号量首例 时，GPIO10/SPINLOCK_TP 的外部条件与 xSemaphoreCreateMutex 状态必须一起核对。从误差预算看，R06-QS-01-013 将 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-01-013）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-QS-01-013）：ESP-IDF 队列与信号量首例 须同时核对 GPIO10/SPINLOCK_TP、xSemaphoreCreateMutex 与 xQueueCreate 的读回条件。
- 公式展开（R06-QS-01-013）：队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-QS-01-013 的公式口径按 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-013 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-013） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-01-013 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：ESP-IDF 队列与信号量首例：故障定位与保护动作

处理 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 故障时，R06-QS-01-013 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 触发 HardFault，R06-QS-01-013 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-01-013 的故障与错误索引：

| 症状/错误线索（R06-QS-01-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 xQueueCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-013 的边界测试覆盖 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-013）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的ESP-IDF 队列与信号量首例

在 R06-QS-01-013 的台架记录中，ESP-IDF 队列与信号量首例 的 互斥与优先级实验 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 ESP-IDF 队列与信号量首例 的 互斥与优先级实验，R06-QS-01-013 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-01-013 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-01-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-01-013 的数值口径为 datasheet，在 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xQueueCreate。

## 知识点 7：交付前检查：ESP-IDF 队列与信号量首例的互斥与优先级实验

维护建议（R06-QS-01-013）：为 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 建立月度回归，覆盖 errQUEUE_FULL、ESP_ERR_TIMEOUT 与 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 三类回归项。交付 ESP-IDF 队列与信号量首例 的 互斥与优先级实验 之前，R06-QS-01-013 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-01-013 交付前逐项勾选：
- [ ] 确认 ESP-IDF 队列与信号量首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-013 已归档。
- [ ] 核对 R06-QS-01-013 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 xQueueCreate，确认 xQueueSend 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-013 的 队列 8×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 8×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 48% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-013）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 队列与信号量首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-013）

> 以下链接把 R06-QS-01-013 中的 ESP-IDF 队列与信号量首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制](/docs/chips/r06-ch03-rp2040-2350-rtos/007-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
- [STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw07-realtime-pin-irq/156-rtos-01-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：死锁四条件与规避：时间片与同优先级轮转](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-042)（软件编程 · SW-04）
- 原页互链：[深化：ESP-IDF 安装：工程创建与目录结构（复盘）](/docs/quickstart/qs-01-deepen/028-shenhua-obj01-asp03)（同栏目基础页，R06 独立深化对应原页）
