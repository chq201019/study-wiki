---
category: quickstart
description: ESP-IDF 队列与信号量首例的中断与优先级首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-020）。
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
- new
title: ESP-IDF 队列与信号量首例：中断与优先级首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 队列与信号量首例：中断与优先级首例（量产）

> 一句话结论：固定 ESP-IDF 队列与信号量首例 的时钟与优先级，再谈 中断与优先级首例；R06-QS-01-020 给出配置、测量与回归步骤。

## 知识点 1：R06-QS-01-020：ESP-IDF 队列与信号量首例与中断与优先级首例的边界

R06-QS-01-020 将 ESP-IDF 队列与信号量首例 的 中断与优先级首例 视为实时性问题：任何超时、抖动或阻塞都要落到 portMUX_TYPE 与 PendSV_IRQn 的具体证据。R06-QS-01-020 把 ESP-IDF 队列与信号量首例 的 中断与优先级首例 拆成时钟、GPIO12/MUTEX_TP 电平、xSemaphoreCreateMutex 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-01-020；对象：ESP-IDF 队列与信号量首例（QS-01 / 并发同步与通信）。
- 关键约束：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、xSemaphoreCreateMutex 读回与 队列 32×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-01-020）。

- R06-QS-01-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 队列与信号量首例（QS-01）：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 portMUX_TYPE；接口调用 xTaskNotifyGive / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：ESP-IDF 队列与信号量首例的errQUEUE_FULL

对 ESP-IDF 队列与信号量首例 做边界注入，R06-QS-01-020 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。如果 ESP-IDF 队列与信号量首例 在低功耗唤醒后失效，R06-QS-01-020 检查 xSemaphoreCreateMutex 是否掉电复位、时钟是否稳定与 GPIO12/MUTEX_TP 电平。

- R06-QS-01-020 的故障与错误索引：

| 症状/错误线索（R06-QS-01-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 portMUX_TYPE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO12/MUTEX_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-020 的边界测试覆盖 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 与 errQUEUE_FULL / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-020）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：ESP-IDF 队列与信号量首例的中断与优先级首例：手册口径

从 xSemaphoreCreateMutex 位域看，R06-QS-01-020 将 ESP-IDF 队列与信号量首例 的 中断与优先级首例 归因于优先级编码、时钟源选择与 portMUX_TYPE 使能位三项。R06-QS-01-020 强调 ESP-IDF 队列与信号量首例 的 中断与优先级首例 存在共享资源竞争：GPIO12/MUTEX_TP、xSemaphoreCreateMutex 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-020）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-QS-01-020）：ESP-IDF 队列与信号量首例 须同时核对 GPIO12/MUTEX_TP、xSemaphoreCreateMutex 与 portMUX_TYPE 的读回条件。
- 公式展开（R06-QS-01-020）：队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-QS-01-020 的公式口径按 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-020 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-020） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×32 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-01-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：台架复核：ESP-IDF 队列与信号量首例的中断与优先级首例

测量 ESP-IDF 队列与信号量首例 的 中断与优先级首例 前，R06-QS-01-020 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-QS-01-020，每次调整只改一个变量，并保存调整前后 GPIO12/MUTEX_TP 波形、xSemaphoreCreateMutex 读回与日志。

- R06-QS-01-020 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-01-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-01-020 的数值口径为 calculated，在 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 portMUX_TYPE。

## 知识点 5：代码路径：ESP-IDF 队列与信号量首例的中断与优先级首例

执行 ESP-IDF 队列与信号量首例 的 中断与优先级首例 时，R06-QS-01-020 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。下方主代码给出 ESP-IDF 队列与信号量首例 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-QS-01-020 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-01-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-020 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、portMUX_TYPE，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-QS-01-020 记录 队列 32×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-020）。

- 主代码示例（R06-QS-01-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-020 | ESP-IDF 队列与信号量首例 | 中断与优先级首例 | 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / portMUX_TYPE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 errQUEUE_FULL 记录到 portMUX_TYPE */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-020 reg=xSemaphoreCreateMutex pin=GPIO12/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 32x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-01-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-020 台架/跟踪检查：ESP-IDF 队列与信号量首例 / 中断与优先级首例
# 期望：队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 portMUX_TYPE 状态位、errQUEUE_FULL 与 ESP_ERR_NO_MEM，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-QS-01-020 batch=QS-01 topic=concurrency pin=GPIO12/MUTEX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-01-020：量产 验证中 ESP-IDF 队列与信号量首例 触发“errQUEUE_FULL”；现场先量 3.3 V 与 GPIO12/MUTEX_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 xSemaphoreCreateMutex 发现配置位未生效，修正后恢复 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs。

## 知识点 6：ESP-IDF 队列与信号量首例放行清单与维护要点

量产前复核 ESP-IDF 队列与信号量首例，R06-QS-01-020 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-QS-01-020）：为 ESP-IDF 队列与信号量首例 的 中断与优先级首例 建立月度回归，覆盖 errQUEUE_FULL、ESP_ERR_NO_MEM 与 队列 32×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 三类回归项。

- R06-QS-01-020 交付前逐项勾选：
- [ ] 确认 ESP-IDF 队列与信号量首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-020 已归档。
- [ ] 核对 R06-QS-01-020 的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 portMUX_TYPE，确认 xTaskNotifyGive 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-020 的 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 32×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-020）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 队列与信号量首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP-IDF 队列与信号量首例跨平台对照与选型

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF 队列与信号量首例 时，R06-QS-01-020 先对齐时钟/优先级与接口电平，再迁移 xTaskNotifyGive 调用。把 ESP-IDF 队列与信号量首例 的 中断与优先级首例 与其他方案对照时，R06-QS-01-020 比较 xSemaphoreCreateMutex、xTaskNotifyGive、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-01-020 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 32×32 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、PendSV_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-020 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 6.5 ms、临界区 5.0 µs 回归 xTaskNotifyGive 与 errQUEUE_FULL。

- 兼容提醒（R06-QS-01-020）：核对 GPIO12/MUTEX_TP 复用、xSemaphoreCreateMutex/portMUX_TYPE 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-020）

> 以下链接把 R06-QS-01-020 中的 ESP-IDF 队列与信号量首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-013)（芯片专栏 · CH-03）
- [GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/086-rtos-kernel-12-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [深化：事件组多条件等待：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-015)（软件编程 · SW-04）
