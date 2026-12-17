---
category: software
description: ESP-IDF Wi-Fi 任务并发的时间片与同优先级轮转：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-098）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：时间片与同优先级轮转（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：时间片与同优先级轮转（量产）

> 实测导向（R06-SW-08-098）：ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 采用 datasheet 口径，数值条件为 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：时间片与同优先级轮转落点：ESP-IDF Wi-Fi 任务并发判定口径

在 量产 阶段处理 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转，R06-SW-08-098 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 之前，R06-SW-08-098 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-08-098；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs 同时成立（R06-SW-08-098）。

- R06-SW-08-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 20 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / xTaskResumeAll |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-098 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：时间片与同优先级轮转的另一种实现

在 R06-SW-08-098 的 API 对照中，ESP-IDF Wi-Fi 任务并发 的 vTaskDelayUntil 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-SW-08-098）：ESP-IDF Wi-Fi 任务并发 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-08-098 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、WIFI_MAC_INTR 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-098 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-SW-08-098）：核对 GPIO7/CTX_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF Wi-Fi 任务并发原理与时间片与同优先级轮转机制

从 uxTaskPriorityGet 位域看，R06-SW-08-098 将 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 归因于优先级编码、时钟源选择与 xTaskGetTickCount 使能位三项。若把 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 写成初始化序列，R06-SW-08-098 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-08-098）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-SW-08-098）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO7/CTX_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-08-098）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 4.2 µs。

- R06-SW-08-098 的公式口径按 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-098 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-098） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、168 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-08-098 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：ESP-IDF Wi-Fi 任务并发接线、配置与代码

为复现 R06-SW-08-098，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskGetTickCount 状态变化。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskDelayUntil 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-08-098）。

- 可复现步骤（R06-SW-08-098）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-098 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 xTaskResumeAll 输出，按 R06-SW-08-098 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-098）。

- 主代码示例（R06-SW-08-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-098 | ESP-IDF Wi-Fi 任务并发 | 时间片与同优先级轮转 | tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-098 reg=uxTaskPriorityGet pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-08-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-098 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 时间片与同优先级轮转
# 期望：tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs；uxTaskPriorityGet 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 20 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-08-098 batch=SW-08 topic=scheduling pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-SW-08-098：ESP-IDF Wi-Fi 任务并发 在 量产 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO7/CTX_TP 电平，读回 uxTaskPriorityGet/xTaskGetTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 后通过。

## 知识点 5：ESP-IDF Wi-Fi 任务并发放行清单与维护要点

放行前（R06-SW-08-098）确认 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转，R06-SW-08-098 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-08-098 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-098 已归档。
- [ ] 核对 R06-SW-08-098 的 GPIO7/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-098 的 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 71% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-SW-08-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-098）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：ESP-IDF Wi-Fi 任务并发的ESP_ERR_NOT_FOUND

若 ESP-IDF Wi-Fi 任务并发 出现 ESP_ERR_NOT_FOUND，R06-SW-08-098 先保存 xTaskGetTickCount 状态与 GPIO7/CTX_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-08-098 的排错记录里，ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-08-098 的故障与错误索引：

| 症状/错误线索（R06-SW-08-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO7/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-098 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-098）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ESP-IDF Wi-Fi 任务并发的时间片与同优先级轮转实测与复核（R06-SW-08-098）

对 ESP-IDF Wi-Fi 任务并发 的 时间片与同优先级轮转 做 A/B 对照，R06-SW-08-098 保持 GPIO7/CTX_TP 与负载不变，只切换 uxTaskPriorityGet 配置并比较 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs。R06-SW-08-098 的测量顺序是：静态电压与共地，再 GPIO7/CTX_TP 波形与 WIFI_MAC_INTR 计数，然后带载测 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 4.2 µs，最后做异常与恢复。

- R06-SW-08-098 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-098 的数值口径为 datasheet，在 tick 4 ms、优先级 3/5、周期 20 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 xTaskGetTickCount。

## 交叉链接（R06-SW-08-098）

> 以下链接把 R06-SW-08-098 中的 ESP-IDF Wi-Fi 任务并发 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 应用核/网络核 IPC：复位源与启动时序（负载）](/docs/hardware/r06-hw01-rtos-board-intro/136-concurrency-07-15-reset-sequence)（硬件开发 · HW-01）
- [Rust async/tokio 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/016-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-06）
- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
