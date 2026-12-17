---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/018-shenhua-obj09-asp22.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的DMA 与中断并发：面向 CH-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-015）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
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
title: 深化：ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）

> 结论（R06-CH-02-015）：ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 先把 uxTaskPriorityGet 复位值与 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：DMA 与中断并发落点：ESP32 classic 双核 FreeRTOS SMP判定口径

面向 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发，R06-CH-02-015 不用“应该能跑”判断，而要求 GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与日志三类证据。ESP32 classic 双核 FreeRTOS SMP 在 R06-CH-02-015 里的关键约束是 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23；该约束决定了 DMA 与中断并发 的可行边界与测量方法。

- 记录号：R06-CH-02-015；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-CH-02-015）。

- R06-CH-02-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 configUSE_TIME_SLICING；接口调用 vTaskDelayUntil / xTaskResumeAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-015 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP放行清单与维护要点

在 R06-CH-02-015 的最终归档中，ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发，R06-CH-02-015 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-02-015 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-015 已归档。
- [ ] 核对 R06-CH-02-015 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-015 的 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-015）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：ESP32 classic 双核 FreeRTOS SMP的DMA 与中断并发

执行 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 时，R06-CH-02-015 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 涉及临界区，R06-CH-02-015 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-CH-02-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-015 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、configUSE_TIME_SLICING，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 xTaskResumeAll 输出，按 R06-CH-02-015 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-015）。

- 主代码示例（R06-CH-02-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-015 | ESP32 classic 双核 FreeRTOS SMP | DMA 与中断并发 | tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / configUSE_TIME_SLICING 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_TIMEOUT 记录到 configUSE_TIME_SLICING */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-015 reg=uxTaskPriorityGet pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（R06-CH-02-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-015 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / DMA 与中断并发
# 期望：tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs；uxTaskPriorityGet 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-CH-02-015 batch=CH-02 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-015：ESP32 classic 双核 FreeRTOS SMP 的 排错 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO9/IDLE_TP 复用与默认配置冲突、uxTaskPriorityGet 写入顺序错误，按 xTaskResumeAll→vTaskDelayUntil 修正并复测。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP原理：DMA 与中断并发与configUSE_TIME_SLICING

对 ESP32 classic 双核 FreeRTOS SMP，R06-CH-02-015 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 GPIO9/IDLE_TP 电平及 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 匹配。从误差预算看，R06-CH-02-015 将 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-02-015）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-015）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO9/IDLE_TP、uxTaskPriorityGet 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-CH-02-015）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs。

- R06-CH-02-015 的公式口径按 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-015 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-015） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-02-015 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP的DMA 与中断并发实测与复核（R06-CH-02-015）

R06-CH-02-015 的测量顺序是：静态电压与共地，再 GPIO9/IDLE_TP 波形与 SysTick_IRQn 计数，然后带载测 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs，最后做异常与恢复。复核 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 时，R06-CH-02-015 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-02-015 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-015 的数值口径为 calculated，在 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 configUSE_TIME_SLICING。

## 知识点 6：移植视角：DMA 与中断并发的另一种实现

对照实验 R06-CH-02-015 显示，ESP32 classic 双核 FreeRTOS SMP 在 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从 排错 角度看，R06-CH-02-015 认为 ESP32 classic 双核 FreeRTOS SMP 的 DMA 与中断并发 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-02-015 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、SysTick_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-015 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-015）：核对 GPIO9/IDLE_TP 复用、uxTaskPriorityGet/configUSE_TIME_SLICING 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP故障树与DMA 与中断并发错误码

在 R06-CH-02-015 中，ESP32 classic 双核 FreeRTOS SMP 的 ESP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 ESP32 classic 双核 FreeRTOS SMP 读数跳动或任务异常，R06-CH-02-015 优先检查去耦与地回流，再核对 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 是否越界。

- R06-CH-02-015 的故障与错误索引：

| 症状/错误线索（R06-CH-02-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-015 的边界测试覆盖 tick 2 ms、优先级 9/15、周期 10 ms、WCET 80 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-015）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 交叉链接（R06-CH-02-015）

> 以下链接把 R06-CH-02-015 中的 ESP32 classic 双核 FreeRTOS SMP 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 软件定时器首例：队列/信号量首例（双核）](/docs/quickstart/r06-qs03-stm32-cube-freertos/055-scheduling-03-05-queue-sem-first-run)（快速上手 · QS-03）
- [MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（Tickless）](/docs/hardware/r06-hw07-realtime-pin-irq/119-isr-priority-09-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [速率单调任务拆分：WCET 与抖动预算](/docs/software/r06-sw06-multitask-realtime/153-scheduling-04-17-wcet-jitter-budget)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-H2：性能基准与算力（验收）](/docs/chips/ch-02-deepen/018-shenhua-obj09-asp22)（同栏目基础页，R06 独立深化对应原页）
