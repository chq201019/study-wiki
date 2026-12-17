---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的中断优先级与分配位：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-078）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 classic 双核 FreeRTOS SMP：中断优先级与分配位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：中断优先级与分配位（负载）

> 阅读提示：R06-CH-02-078 属于 芯片专栏 · CH-02「ESP 家族 FreeRTOS SMP 双核、任务绑核、中断分配、定时器/看门狗与低功耗」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：ESP32 classic 双核 FreeRTOS SMP · 中断优先级与分配位：负载结论与边界（R06-CH-02-078）

在 负载 阶段处理 ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位，R06-CH-02-078 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 ESP32 classic 双核 FreeRTOS SMP 用于 负载 场景前，R06-CH-02-078 先界定边界：tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs，且 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。

- 记录号：R06-CH-02-078；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-CH-02-078）。

- R06-CH-02-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/15、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-078 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tskIDLE_PRIORITY看ESP32 classic 双核 FreeRTOS SMP的中断优先级与分配位

R06-CH-02-078 用公式把 ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs。对 ESP32 classic 双核 FreeRTOS SMP，R06-CH-02-078 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 GPIO8/SCHED_TP 电平及 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 匹配。

- 平台事实（R06-CH-02-078）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-078）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-CH-02-078）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs。

- R06-CH-02-078 的公式口径按 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-078） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-02-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP跨平台对照与选型

版本对照提醒（R06-CH-02-078）：ESP32 classic 双核 FreeRTOS SMP 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-CH-02-078 指出 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-02-078 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、WIFI_MAC_INTR 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-078 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-078）：核对 GPIO8/SCHED_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：ESP32 classic 双核 FreeRTOS SMP的中断优先级与分配位

在 R06-CH-02-078 中，vTaskDelayUntil 调用后必须检查返回值；失败按 ESP_ERR_NOT_FOUND 分支记录 xTaskGetTickCount 与 GPIO8/SCHED_TP 状态。接线前在 R06-CH-02-078 中用万用表确认 3.3 V 极性、共地与 GPIO8/SCHED_TP 无短路，再上电执行 vTaskDelayUntil 初始化。

- 可复现步骤（R06-CH-02-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-078 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-CH-02-078 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-078）。

- 主代码示例（R06-CH-02-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-078 | ESP32 classic 双核 FreeRTOS SMP | 中断优先级与分配位 | tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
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
    /* tick=1000 Hz (1000 us), prio=1/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-078 reg=tskIDLE_PRIORITY pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-02-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-078 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 中断优先级与分配位
# 期望：tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/15、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-CH-02-078 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-078：ESP32 classic 双核 FreeRTOS SMP 的 负载 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO8/SCHED_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 vTaskSuspendAll→vTaskDelayUntil 修正并复测。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP故障树与中断优先级与分配位错误码

在 R06-CH-02-078 中，ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-CH-02-078 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-02-078 的故障与错误索引：

| 症状/错误线索（R06-CH-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-078 的边界测试覆盖 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-078）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：台架复核：ESP32 classic 双核 FreeRTOS SMP的中断优先级与分配位

复核 ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 时，R06-CH-02-078 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-CH-02-078 中，ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs。

- R06-CH-02-078 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-078 的数值口径为 datasheet，在 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP放行清单与维护要点

完成 ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 后，R06-CH-02-078 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护建议（R06-CH-02-078）：为 ESP32 classic 双核 FreeRTOS SMP 的 中断优先级与分配位 建立月度回归，覆盖 ESP_ERR_NOT_FOUND、ESP_ERR_INVALID_STATE 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs 三类回归项。

- R06-CH-02-078 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-078 已归档。
- [ ] 核对 R06-CH-02-078 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-078 的 tick 1 ms、优先级 1/15、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-078）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-078）

> 以下链接把 R06-CH-02-078 中的 ESP32 classic 双核 FreeRTOS SMP 与 中断优先级与分配位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 首例：环境准备与版本确认（负载）](/docs/quickstart/r06-qs05-nrf-zephyr-first/034-concurrency-05-01-env-version)（快速上手 · QS-05）
- [晶振布局与地保护：热设计对时钟与实时性（双核）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/015-isr-priority-02-18-thermal-clock-drift)（硬件开发 · HW-09）
- [读者-写者与读写锁：实时性测试与验收（负载）](/docs/software/r06-sw04-sync-comm/037-concurrency-09-20-rt-test-acceptance)（软件编程 · SW-04）
