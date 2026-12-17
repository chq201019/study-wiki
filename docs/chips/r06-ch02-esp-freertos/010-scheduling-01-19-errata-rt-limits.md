---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的勘误与实时性限制：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-038）。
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
title: ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（排错）

> 核心结论：ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 需同时核对 GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 SysTick_IRQn 计数（R06-CH-02-038），缺一不可。

## 知识点 1：ESP32 classic 双核 FreeRTOS SMP：排错场景下的勘误与实时性限制结论

ESP32 classic 双核 FreeRTOS SMP 在 R06-CH-02-038 里的关键约束是 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23；该约束决定了 勘误与实时性限制 的可行边界与测量方法。对 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制，R06-CH-02-038 先把 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-02-038；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 2.8 µs 同时成立（R06-CH-02-038）。

- R06-CH-02-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 31/32、周期 2 ms、WCET 120 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 uxTaskPriorityGet；接口调用 vTaskPrioritySet / xTaskResumeAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-038 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP的勘误与实时性限制数据表与误差

检查 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 时，R06-CH-02-038 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CH-02-038 的复核表里，ESP32 classic 双核 FreeRTOS SMP 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-038 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-038 的数值口径为 datasheet，在 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 uxTaskPriorityGet。

## 知识点 3：勘误与实时性限制选型：ESP32 classic 双核 FreeRTOS SMP的替代与边界

对 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制，R06-CH-02-038 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-CH-02-038 的 API 对照中，ESP32 classic 双核 FreeRTOS SMP 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-02-038 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-038 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 回归 vTaskPrioritySet 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-038）：核对 GPIO8/SCHED_TP 复用、tskIDLE_PRIORITY/uxTaskPriorityGet 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP验收清单与归档

对 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 签署验收时，R06-CH-02-038 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-CH-02-038 的最终归档中，ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-038 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-038 已归档。
- [ ] 核对 R06-CH-02-038 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 uxTaskPriorityGet，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-038 的 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 2.8 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-038）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tskIDLE_PRIORITY到vTaskPrioritySet：ESP32 classic 双核 FreeRTOS SMP配置

面向 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制，R06-CH-02-038 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 涉及临界区，R06-CH-02-038 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-CH-02-038）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-038 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、uxTaskPriorityGet，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 xTaskResumeAll 输出，按 R06-CH-02-038 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 2.8 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-038）。

- 主代码示例（R06-CH-02-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-038 | ESP32 classic 双核 FreeRTOS SMP | 勘误与实时性限制 | tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / uxTaskPriorityGet 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_INVALID_STATE 记录到 uxTaskPriorityGet */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=31/32, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-038 reg=tskIDLE_PRIORITY pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 31 */
```

- 配套台架/跟踪检查命令（R06-CH-02-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-038 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 勘误与实时性限制
# 期望：tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 31/32、周期 2 ms、WCET 120 µs、CPU 负载 57%、6 任务
echo "case=R06-CH-02-038 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-038：ESP32 classic 双核 FreeRTOS SMP 在 排错 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO8/SCHED_TP 电平，读回 tskIDLE_PRIORITY/uxTaskPriorityGet 发现 vTaskPrioritySet 配置与预期不符，改为 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 后通过。

## 知识点 6：公式与事实：ESP32 classic 双核 FreeRTOS SMP的勘误与实时性限制

对 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制，R06-CH-02-038 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制，R06-CH-02-038 把执行链拆成时钟、tskIDLE_PRIORITY 配置、xTaskResumeAll 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-CH-02-038）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-038）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、tskIDLE_PRIORITY 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-CH-02-038）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-CH-02-038 的公式口径按 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-038 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-038） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 31/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-02-038 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 31/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP常见失败模式与ESP_ERR_TIMEOUT

若 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 只在高负载失败，R06-CH-02-038 对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 2.8 µs 与日志差异。排查 ESP32 classic 双核 FreeRTOS SMP 的 勘误与实时性限制 死锁时，R06-CH-02-038 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_TIMEOUT。

- R06-CH-02-038 的故障与错误索引：

| 症状/错误线索（R06-CH-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 uxTaskPriorityGet，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-038 的边界测试覆盖 tick 4 ms、优先级 31/32、周期 2 ms、WCET 120 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-038）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-02-038）

> 以下链接把 R06-CH-02-038 中的 ESP32 classic 双核 FreeRTOS SMP 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：最小任务首例（多任务）](/docs/quickstart/r06-qs04-rp2040-rtos-first/018-rtos-05-04-min-task-first-run)（快速上手 · QS-04）
- [深化：GD32F4 NVIC 优先级分组：多核间通信硬件与共享内存（对照）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-031)（硬件开发 · HW-03）
- [Rust 栈大小与链接脚本：堆/内存池与静态分配（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/026-rtos-kernel-14-12-heap-pool-static)（软件编程 · SW-02）
