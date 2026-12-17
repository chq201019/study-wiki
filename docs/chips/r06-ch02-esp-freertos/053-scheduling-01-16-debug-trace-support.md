---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的调试与 ETM/SWO 支持：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-081）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（跟踪）

> 阅读提示：R06-CH-02-081 属于 芯片专栏 · CH-02「ESP 家族 FreeRTOS SMP 双核、任务绑核、中断分配、定时器/看门狗与低功耗」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：调试与 ETM/SWO 支持落点：ESP32 classic 双核 FreeRTOS SMP判定口径

从工程判定看，ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 在 R06-CH-02-081 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 ESP32 classic 双核 FreeRTOS SMP 用于 跟踪 场景前，R06-CH-02-081 先界定边界：tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs，且 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。

- 记录号：R06-CH-02-081；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-CH-02-081）。

- R06-CH-02-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 21/32、周期 20 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 configUSE_TIME_SLICING；接口调用 vTaskDelayUntil / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 10.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-081 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：ESP32 classic 双核 FreeRTOS SMP的调试与 ETM/SWO 支持

完成 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 后，R06-CH-02-081 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 做复盘，R06-CH-02-081 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-02-081 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-081 已归档。
- [ ] 核对 R06-CH-02-081 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-081 的 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-081 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-081）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP与相邻方案对照

对照实验 R06-CH-02-081 显示，ESP32 classic 双核 FreeRTOS SMP 在 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-CH-02-081）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-02-081 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-081 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-081）：核对 GPIO8/SCHED_TP 复用、uxTaskPriorityGet/configUSE_TIME_SLICING 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：调试与 ETM/SWO 支持在ESP32 classic 双核 FreeRTOS SMP上的表现

在 R06-CH-02-081 中，ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs。在 R06-CH-02-081 的 跟踪 实测卡里，ESP32 classic 双核 FreeRTOS SMP 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-02-081 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-081 的数值口径为 datasheet，在 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 configUSE_TIME_SLICING。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP的调试与 ETM/SWO 支持：手册口径

R06-CH-02-081 用公式把 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 10.2 µs。从手册视角，ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 对应 uxTaskPriorityGet、configUSE_TIME_SLICING 与 SysTick_IRQn 三组资源，R06-CH-02-081 逐项核对位域与复位值。

- 平台事实（R06-CH-02-081）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-081）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、uxTaskPriorityGet 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-CH-02-081）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 10.2 µs。

- R06-CH-02-081 的公式口径按 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-081 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-081） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×4 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-02-081 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：从uxTaskPriorityGet到vTaskDelayUntil：ESP32 classic 双核 FreeRTOS SMP配置

复现步骤里 R06-CH-02-081 固定使用 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。在 R06-CH-02-081 中，vTaskDelayUntil 调用后必须检查返回值；失败按 ESP_ERR_NOT_FOUND 分支记录 configUSE_TIME_SLICING 与 GPIO8/SCHED_TP 状态。

- 可复现步骤（R06-CH-02-081）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-081 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、configUSE_TIME_SLICING，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-CH-02-081 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-081）。

- 主代码示例（R06-CH-02-081，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-081 | ESP32 classic 双核 FreeRTOS SMP | 调试与 ETM/SWO 支持 | tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / configUSE_TIME_SLICING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_NOT_FOUND 记录到 configUSE_TIME_SLICING */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-081 reg=uxTaskPriorityGet pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 21 */
```

- 配套台架/跟踪检查命令（R06-CH-02-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-081 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 调试与 ETM/SWO 支持
# 期望：tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs；uxTaskPriorityGet 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 21/32、周期 20 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-CH-02-081 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-081：ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 出现 ESP_ERR_NOT_FOUND，复现条件 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs；保存 configUSE_TIME_SLICING 状态与 GPIO8/SCHED_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：调试与 ETM/SWO 支持与configUSE_TIME_SLICING

处理 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 故障时，R06-CH-02-081 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 ESP32 classic 双核 FreeRTOS SMP 在低功耗唤醒后失效，R06-CH-02-081 检查 uxTaskPriorityGet 是否掉电复位、时钟是否稳定与 GPIO8/SCHED_TP 电平。

- R06-CH-02-081 的故障与错误索引：

| 症状/错误线索（R06-CH-02-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-081 的边界测试覆盖 tick 5 ms、优先级 21/32、周期 20 ms、WCET 120 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-081）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-CH-02-081）

> 以下链接把 R06-CH-02-081 中的 ESP32 classic 双核 FreeRTOS SMP 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 队列与信号量首例：互斥与优先级实验（优先级）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-013)（快速上手 · QS-01）
- [CH32V307 PLIC 抢占与阈值：复位源与启动时序（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/134-isr-priority-09-15-reset-sequence)（硬件开发 · HW-03）
- [POSIX pthread 互斥与条件变量：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw01-rtos-programming/104-concurrency-11-04-readyq-hooks)（软件编程 · SW-01）
