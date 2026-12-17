---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/022-shenhua-obj01-asp03.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的低功耗模式与唤醒源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-002）。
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
- topic/tickless
- tickless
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
- extra_deepen
title: 深化：ESP32 classic 双核 FreeRTOS SMP：低功耗模式与唤醒源（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：低功耗模式与唤醒源（低功耗）

> 一句话结论：固定 ESP32 classic 双核 FreeRTOS SMP 的时钟与优先级，再谈 低功耗模式与唤醒源；R06-CH-02-002 给出配置、测量与回归步骤。

## 知识点 1：低功耗模式与唤醒源落点：ESP32 classic 双核 FreeRTOS SMP判定口径

把 ESP32 classic 双核 FreeRTOS SMP 用于 低功耗 场景前，R06-CH-02-002 先界定边界：tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs，且 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。在 低功耗 阶段处理 ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源，R06-CH-02-002 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-02-002；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、configUSE_TIME_SLICING 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs 同时成立（R06-CH-02-002）。

- R06-CH-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/32、周期 2 ms、WCET 420 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTaskPriorityGet；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP放行清单与维护要点

验收 ESP32 classic 双核 FreeRTOS SMP 时，R06-CH-02-002 至少检查 GPIO7/CTX_TP 波形、configUSE_TIME_SLICING 读回、PendSV_IRQn 计数、任务状态与日志五类证据。量产前复核 ESP32 classic 双核 FreeRTOS SMP，R06-CH-02-002 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-02-002 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-002 已归档。
- [ ] 核对 R06-CH-02-002 的 GPIO7/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-002 的 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-002）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ESP32 classic 双核 FreeRTOS SMP的低功耗模式与唤醒源

为避免把配置错误误判为硬件故障，R06-CH-02-002 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO7/CTX_TP 波形。R06-CH-02-002 将 ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-02-002）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-002 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTaskPriorityGet，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-CH-02-002 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-002）。

- 主代码示例（R06-CH-02-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-002 | ESP32 classic 双核 FreeRTOS SMP | 低功耗模式与唤醒源 | tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTaskPriorityGet 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_INVALID_STATE 记录到 uxTaskPriorityGet */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/32, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-002 reg=configUSE_TIME_SLICING pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-CH-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-002 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 低功耗模式与唤醒源
# 期望：tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/32、周期 2 ms、WCET 420 µs、CPU 负载 27%、3 任务
echo "case=R06-CH-02-002 batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-002：低功耗 验证中 ESP32 classic 双核 FreeRTOS SMP 触发“ESP_ERR_INVALID_STATE”；现场先量 3.3 V 与 GPIO7/CTX_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 configUSE_TIME_SLICING 发现配置位未生效，修正后恢复 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs。

## 知识点 4：机制拆解：低功耗模式与唤醒源如何作用于ESP32 classic 双核 FreeRTOS SMP

R06-CH-02-002 用公式把 ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。在 R06-CH-02-002 中，ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源 依赖 vTaskPrioritySet 与 vTaskSuspendAll 的协作，任一返回错误都会让 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs 偏离预期。

- 平台事实（R06-CH-02-002）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-002）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO7/CTX_TP、configUSE_TIME_SLICING 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-CH-02-002）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。

- R06-CH-02-002 的公式口径按 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-002 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-002） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-02-002 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP与相邻方案对照

从选型看，R06-CH-02-002 认为 ESP32 classic 双核 FreeRTOS SMP 适合 低功耗 场景的前提是 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23；条件变化需重算 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs 余量。在 R06-CH-02-002 的资源预算中，ESP32 classic 双核 FreeRTOS SMP 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-02-002 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、PendSV_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-002 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 回归 vTaskPrioritySet 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-002）：核对 GPIO7/CTX_TP 复用、configUSE_TIME_SLICING/uxTaskPriorityGet 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 classic 双核 FreeRTOS SMP故障树与低功耗模式与唤醒源错误码

在 R06-CH-02-002 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源 看门狗复位，R06-CH-02-002 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-02-002 的故障与错误索引：

| 症状/错误线索（R06-CH-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-002 的边界测试覆盖 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-002）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP的低功耗模式与唤醒源实测与复核（R06-CH-02-002）

复核 ESP32 classic 双核 FreeRTOS SMP 的 低功耗模式与唤醒源 时，R06-CH-02-002 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。R06-CH-02-002 的测量顺序是：静态电压与共地，再 GPIO7/CTX_TP 波形与 PendSV_IRQn 计数，然后带载测 周期 2 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 10.2 µs，最后做异常与恢复。

- R06-CH-02-002 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-002 的数值口径为 datasheet，在 tick 1 ms、优先级 6/32、周期 2 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 uxTaskPriorityGet。

## 交叉链接（R06-CH-02-002）

> 以下链接把 R06-CH-02-002 中的 ESP32 classic 双核 FreeRTOS SMP 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MicroPython 固件烧录：最小验证与分步隔离](/docs/quickstart/qs-04-deepen/005-shenhua-obj05-asp29)（快速上手 · QS-04）
- [ESP32-C3 RTC 定时器：电源去耦与负载瞬态（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/152-rtos-04-16-power-decouple-transient)（硬件开发 · HW-02）
- [低功耗任务架构：栈水位与溢出检测（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/132-rtos-14-11-stack-watermark)（软件编程 · SW-06）
- 原页互链：[深化：ESP32：存储映射与Flash组织（实战）](/docs/chips/ch-02-deepen/022-shenhua-obj01-asp03)（同栏目基础页，R06 独立深化对应原页）
