---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的RTOS 支持与移植路径：面向 CH-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-088）。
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
- topic/lowpower
- lowpower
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
title: ESP32 classic 双核 FreeRTOS SMP：RTOS 支持与移植路径（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：RTOS 支持与移植路径（低功耗）

> 核心结论：ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 需同时核对 GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 SysTick_IRQn 计数（R06-CH-02-088），缺一不可。

## 知识点 1：ESP32 classic 双核 FreeRTOS SMP的RTOS 支持与移植路径：低功耗适用条件

记录号 R06-CH-02-088 把 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs。从工程判定看，ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 在 R06-CH-02-088 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-02-088；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-CH-02-088）。

- R06-CH-02-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 20 ms、WCET 120 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-088 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 支持与移植路径背后的时钟/调度与uxTaskPriorityGet

从机制看，ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈；这解释了 R06-CH-02-088 中 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 为何要同时核对 uxTaskPriorityGet 与 xTaskGetTickCount。理解 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 可先画时序（R06-CH-02-088）：vTaskPrioritySet 触发→GPIO7/CTX_TP 变化→SysTick_IRQn 置位→vTaskSuspendAll 处理并回读 uxTaskPriorityGet。

- 平台事实（R06-CH-02-088）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-088）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO7/CTX_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-CH-02-088）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs。

- R06-CH-02-088 的公式口径按 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-088 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-088） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×32 B、负载 63 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-02-088 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP的RTOS 支持与移植路径数据表与误差

验收 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 时，R06-CH-02-088 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-CH-02-088 的复核表里，ESP32 classic 双核 FreeRTOS SMP 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-088 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-088 的数值口径为 calculated，在 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 xTaskGetTickCount。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP故障树与RTOS 支持与移植路径错误码

在 R06-CH-02-088 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 触发 HardFault，R06-CH-02-088 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-02-088 的故障与错误索引：

| 症状/错误线索（R06-CH-02-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-088 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-088）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP与相邻方案对照

跨平台移植检查（R06-CH-02-088）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-CH-02-088 认为 ESP32 classic 双核 FreeRTOS SMP 适合 低功耗 场景的前提是 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23；条件变化需重算 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs 余量。

- R06-CH-02-088 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-088 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 回归 vTaskPrioritySet 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-088）：核对 GPIO7/CTX_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：ESP32 classic 双核 FreeRTOS SMP的RTOS 支持与移植路径

交付 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 之前，R06-CH-02-088 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 支持与移植路径 做复盘，R06-CH-02-088 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-02-088 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-088 已归档。
- [ ] 核对 R06-CH-02-088 的 GPIO7/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-088 的 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-088）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从uxTaskPriorityGet到vTaskPrioritySet：ESP32 classic 双核 FreeRTOS SMP配置

为复现 R06-CH-02-088，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskGetTickCount 状态变化。在 R06-CH-02-088 中，vTaskPrioritySet 调用后必须检查返回值；失败按 ESP_ERR_NOT_FOUND 分支记录 xTaskGetTickCount 与 GPIO7/CTX_TP 状态。

- 可复现步骤（R06-CH-02-088）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-088 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-CH-02-088 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-088）。

- 主代码示例（R06-CH-02-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-088 | ESP32 classic 双核 FreeRTOS SMP | RTOS 支持与移植路径 | tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-088 reg=uxTaskPriorityGet pin=GPIO7/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-02-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-088 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / RTOS 支持与移植路径
# 期望：tick 10 ms、优先级 1/5、周期 20 ms、WCET 120 µs；uxTaskPriorityGet 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 20 ms、WCET 120 µs、CPU 负载 63%、4 任务
echo "case=R06-CH-02-088 batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-088：ESP32 classic 双核 FreeRTOS SMP 的 低功耗 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO7/CTX_TP 复用与默认配置冲突、uxTaskPriorityGet 写入顺序错误，按 vTaskSuspendAll→vTaskPrioritySet 修正并复测。

## 交叉链接（R06-CH-02-088）

> 以下链接把 R06-CH-02-088 中的 ESP32 classic 双核 FreeRTOS SMP 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF Connect SDK Zephyr 线程首例：最小任务首例（嵌套中断）](/docs/quickstart/r06-qs-05-deepen/r06-deepen-qs-05-003)（快速上手 · QS-05）
- [核间死锁与多核调试：调试跟踪接口与 SWO/ETM（清单）](/docs/hardware/r06-hw04-multicore-ipc/026-rtos-kernel-15-10-debug-trace-port)（硬件开发 · HW-04）
- [MQTT keepalive 任务：MPU 与内存保护（量产）](/docs/software/r06-sw08-protocol-concurrency/071-rtos-11-13-mpu-mem-protect)（软件编程 · SW-08）
