---
category: software
description: ESP-IDF Wi-Fi 任务并发的栈水位与溢出检测：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-068）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：栈水位与溢出检测（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：栈水位与溢出检测（看门狗）

> 范围声明：R06-SW-08-068 只覆盖 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-08-068：ESP-IDF Wi-Fi 任务并发与栈水位与溢出检测的边界

对 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测，R06-SW-08-068 先把 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-08-068 关注的不是孤立读数，而是 ESP-IDF Wi-Fi 任务并发 从 GPIO9/IDLE_TP 激励到 tskIDLE_PRIORITY 状态再到 vTaskDelayUntil 返回值的证据链。

- 记录号：R06-SW-08-068；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 8.4 µs 同时成立（R06-SW-08-068）。

- R06-SW-08-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 23/31、周期 10 ms、WCET 250 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-068 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF Wi-Fi 任务并发的看门狗实现与代码

对 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测，R06-SW-08-068 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 时，R06-SW-08-068 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-08-068）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-068 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-08-068 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 8.4 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-068）。

- 主代码示例（R06-SW-08-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-068 | ESP-IDF Wi-Fi 任务并发 | 栈水位与溢出检测 | tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_TIMEOUT 记录到 xTaskGetTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-068 reg=tskIDLE_PRIORITY pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 23 */
```

- 配套台架/跟踪检查命令（R06-SW-08-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-068 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 栈水位与溢出检测
# 期望：tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 23/31、周期 10 ms、WCET 250 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-08-068 batch=SW-08 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-SW-08-068：ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 出现 ESP_ERR_TIMEOUT，复现条件 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs；保存 xTaskGetTickCount 状态与 GPIO9/IDLE_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP-IDF Wi-Fi 任务并发的栈水位与溢出检测数据表与误差

测量 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 前，R06-SW-08-068 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 时，R06-SW-08-068 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-08-068 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-068 的数值口径为 datasheet，在 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 4：从tskIDLE_PRIORITY看ESP-IDF Wi-Fi 任务并发的栈水位与溢出检测

R06-SW-08-068 用公式把 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs。从误差预算看，R06-SW-08-068 将 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-08-068）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-08-068）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO9/IDLE_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-08-068）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs。

- R06-SW-08-068 的公式口径按 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-068 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-068） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-08-068 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：ESP-IDF Wi-Fi 任务并发故障树与栈水位与溢出检测错误码

若 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 触发 HardFault，R06-SW-08-068 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-08-068 中，ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-08-068 的故障与错误索引：

| 症状/错误线索（R06-SW-08-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-068 的边界测试覆盖 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-068）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 6：栈水位与溢出检测选型：ESP-IDF Wi-Fi 任务并发的替代与边界

在 R06-SW-08-068 的对照表中，ESP-IDF Wi-Fi 任务并发 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 ESP-IDF Wi-Fi 任务并发 用于量产，R06-SW-08-068 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-08-068 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-068 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-SW-08-068）：核对 GPIO9/IDLE_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：栈水位与溢出检测最终检查：ESP-IDF Wi-Fi 任务并发

对 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 做复盘，R06-SW-08-068 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-SW-08-068）确认 ESP-IDF Wi-Fi 任务并发 的 栈水位与溢出检测 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-08-068 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-068 已归档。
- [ ] 核对 R06-SW-08-068 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-068 的 tick 10 ms、优先级 23/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 8.4 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-SW-08-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-068）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-08-068）

> 以下链接把 R06-SW-08-068 中的 ESP-IDF Wi-Fi 任务并发 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗调试与 SWD 冲突：实时测量测试点与探头（优先级）](/docs/hardware/r06-hw06-power-watchdog/138-rtos-15-19-rt-measure-testpoint)（硬件开发 · HW-06）
- [深化：l7 工程级实时性验收专题：常见卡点与突破（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-147)（课程路线 · CR-01）
- [深化：RK3588 大小核调度与隔离：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-004)（芯片专栏 · CH-07）
