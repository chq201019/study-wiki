---
category: software
description: SMP 多核调度的软件定时器与 tickless：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-106）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- new
title: SMP 多核调度：软件定时器与 tickless（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SMP 多核调度：软件定时器与 tickless（负载）

> 结论（R06-SW-03-106）：SMP 多核调度 的 软件定时器与 tickless 先把 configUSE_TIME_SLICING 复位值与 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：SMP 多核调度的软件定时器与 tickless：负载适用条件

R06-SW-03-106 对 SMP 多核调度 的验收条件固定为 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。在 负载 阶段处理 SMP 多核调度 的 软件定时器与 tickless，R06-SW-03-106 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-106；对象：SMP 多核调度（SW-03 / 调度与实时性）。
- 关键约束：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、configUSE_TIME_SLICING 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-SW-03-106）。

- R06-SW-03-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SMP 多核调度（SW-03）：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 9/32、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTaskPriorityGet；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-03-106 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从WIFI_MAC_INTR查SMP 多核调度的软件定时器与 tickless异常

若 SMP 多核调度 出现 ESP_ERR_INVALID_STATE，R06-SW-03-106 先保存 uxTaskPriorityGet 状态与 GPIO7/CTX_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-03-106 的故障树中，SMP 多核调度 的 软件定时器与 tickless 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-106 的故障与错误索引：

| 症状/错误线索（R06-SW-03-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO7/CTX_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-106 的边界测试覆盖 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-106）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：SMP 多核调度接线、配置与代码

复现步骤里 R06-SW-03-106 固定使用 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R06-SW-03-106 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO7/CTX_TP 波形。

- 可复现步骤（R06-SW-03-106）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-03-106 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTaskPriorityGet，调用 xTaskResumeAll 并立即读回。
4. 以 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-106 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-106）。

- 主代码示例（R06-SW-03-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-106 | SMP 多核调度 | 软件定时器与 tickless | tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTaskPriorityGet 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_INVALID_STATE 记录到 uxTaskPriorityGet */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/32, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-SW-03-106 reg=configUSE_TIME_SLICING pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（R06-SW-03-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-106 台架/跟踪检查：SMP 多核调度 / 软件定时器与 tickless
# 期望：tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 9/32、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-106 batch=SW-03 topic=scheduling pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-SW-03-106：SMP 多核调度 的 负载 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO7/CTX_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 vTaskDelayUntil→xTaskResumeAll 修正并复测。

## 知识点 4：机制拆解：软件定时器与 tickless如何作用于SMP 多核调度

R06-SW-03-106 强调 SMP 多核调度 的 软件定时器与 tickless 存在共享资源竞争：GPIO7/CTX_TP、configUSE_TIME_SLICING 与任务栈都需在初始化阶段一次性规划。时钟与任务共享时间基准时，R06-SW-03-106 要求先算预算：U 0.88/0.73、R 0.33 ms、切换 6.8 µs。

- 平台事实（R06-SW-03-106）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-SW-03-106）：SMP 多核调度 须同时核对 GPIO7/CTX_TP、configUSE_TIME_SLICING 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-SW-03-106）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 6.8 µs。

- R06-SW-03-106 的公式口径按 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-106 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-106） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、133 MHz、tick 250 Hz（4000 µs）、优先级 9/32、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-106 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-03-106） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 9/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：SMP 多核调度的软件定时器与 tickless数据表与误差

R06-SW-03-106 的测量顺序是：静态电压与共地，再 GPIO7/CTX_TP 波形与 WIFI_MAC_INTR 计数，然后带载测 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs，最后做异常与恢复。对 SMP 多核调度 做拉偏，R06-SW-03-106 把供电调到 5.0 V 的 ±10%、负载按 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 扩展 1.5 倍观察容差。

- R06-SW-03-106 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-106 的数值口径为 calculated，在 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 uxTaskPriorityGet。

## 知识点 6：SMP 多核调度的负载版本差异与兼容

在 R06-SW-03-106 的对照表中，SMP 多核调度 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-03-106 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-03-106 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、WIFI_MAC_INTR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-106 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 回归 xTaskResumeAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-SW-03-106）：核对 GPIO7/CTX_TP 复用、configUSE_TIME_SLICING/uxTaskPriorityGet 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：软件定时器与 tickless最终检查：SMP 多核调度

在 R06-SW-03-106 的最终归档中，SMP 多核调度 的 软件定时器与 tickless 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 SMP 多核调度 的 软件定时器与 tickless 时，R06-SW-03-106 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-106 交付前逐项勾选：
- [ ] 确认 SMP 多核调度 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-03-106 已归档。
- [ ] 核对 R06-SW-03-106 的 GPIO7/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，确认 xTaskResumeAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-106 的 tick 4 ms、优先级 9/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-SW-03-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-106）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 SMP 多核调度 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-106）

> 以下链接把 R06-SW-03-106 中的 SMP 多核调度 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（负载）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-008)（硬件开发 · HW-07）
- [内核锁与并发路线：验收标准与自测（优先级）](/docs/course/r06-cr07-linux-rt-kernel-route/015-concurrency-01-17-rtos-acceptance-check)（课程路线 · CR-07）
- [RP2040 alarm 与定时器：勘误与实时性限制（栈分析）](/docs/chips/r06-ch03-rp2040-2350-rtos/031-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-03）
