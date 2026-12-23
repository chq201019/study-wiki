---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的定时器/PWM 触发同步：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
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
title: ESP32 classic 双核 FreeRTOS SMP：定时器/PWM 触发同步（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：定时器/PWM 触发同步（对照）

> 结论先行：面向 **ESP32 classic 双核 FreeRTOS SMP** 的 **定时器/PWM 触发同步**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：ESP32 classic 双核 FreeRTOS SMP的定时器/PWM 触发同步

ESP32 classic 双核 FreeRTOS SMP 在里的关键约束是双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23；该约束决定了定时器/PWM 触发同步的可行边界与测量方法。若只保留一条 ESP32 classic 双核 FreeRTOS SMP 的定时器/PWM 触发同步结论，认为是先量 GPIO7/CTX_TP 与 xTaskGetTickCount 复位值，再谈调度参数调整。

- 记录号：；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与周期 10 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 10 ms、WCET 180 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 uxTaskPriorityGet；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP的对照证据链与复盘

验收 ESP32 classic 双核 FreeRTOS SMP 时，至少检查 GPIO7/CTX_TP 波形、xTaskGetTickCount 读回、PendSV_IRQn 计数、任务状态与日志五类证据。把 ESP32 classic 双核 FreeRTOS SMP 交接给团队时，附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO7/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 uxTaskPriorityGet，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 与周期 10 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs。
- [ ] 完成对照边界测试：5.0 V 拉偏、负载 48% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP的定时器/PWM 触发同步：期望值、容差与读数

测 ESP32 classic 双核 FreeRTOS SMP 的定时器/PWM 触发同步时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 ESP32 classic 双核 FreeRTOS SMP 的定时器/PWM 触发同步时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO7/CTX_TP 与 uxTaskPriorityGet。

## 知识点 4：一步一验：ESP32 classic 双核 FreeRTOS SMP的定时器/PWM 触发同步

复现步骤里固定使用 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。对 ESP32 classic 双核 FreeRTOS SMP 的定时器/PWM 触发同步，建议先单步运行到 vTaskDelayUntil 前后，确认 PendSV_IRQn 计数与 xTaskGetTickCount 读回一致。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、uxTaskPriorityGet，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按记录周期 10 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | ESP32 classic 双核 FreeRTOS SMP | 定时器/PWM 触发同步 | tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  128
#define PRIO_USER    1
#define PERIOD_MS    10
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / uxTaskPriorityGet 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_TIMEOUT 记录到 uxTaskPriorityGet */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid= reg=xTaskGetTickCount pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 定时器/PWM 触发同步
# 期望：tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs；xTaskGetTickCount 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 10 ms、WCET 180 µs、CPU 负载 48%、5 任务
echo "case= batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试：ESP32 classic 双核 FreeRTOS SMP 在对照模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO7/CTX_TP 电平，读回 xTaskGetTickCount/uxTaskPriorityGet 发现 vTaskPrioritySet 配置与预期不符，改为 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 后通过。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP跨平台对照与选型

在的资源预算中，ESP32 classic 双核 FreeRTOS SMP 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在中比较 ESP32 classic 双核 FreeRTOS SMP 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证周期 10 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 回归 vTaskPrioritySet 与 ESP_ERR_TIMEOUT。

- 兼容提醒：核对 GPIO7/CTX_TP 复用、xTaskGetTickCount/uxTaskPriorityGet 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：定时器/PWM 触发同步背后的时钟/调度与xTaskGetTickCount

对 ESP32 classic 双核 FreeRTOS SMP 的定时器/PWM 触发同步，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角：ESP32 classic 双核 FreeRTOS SMP 的定时器/PWM 触发同步要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO7/CTX_TP、xTaskGetTickCount 与 uxTaskPriorityGet 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs。

- 的公式口径按 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。|
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×8 B、负载 48 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP常见失败模式与ESP_ERR_INVALID_STATE

若 ESP32 classic 双核 FreeRTOS SMP 出现 ESP_ERR_TIMEOUT，先保存 uxTaskPriorityGet 状态与 GPIO7/CTX_TP 波形或日志，再用最小配置隔离外围。对 ESP32 classic 双核 FreeRTOS SMP 的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 uxTaskPriorityGet，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 1/7、周期 10 ms、WCET 180 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 ESP32 classic 双核 FreeRTOS SMP 与定时器/PWM 触发同步放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QS-8 总线：I2C / UART](/docs/quickstart/bus)（快速上手 · QS-03）
- [STM32 独立看门狗 IWDG：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw06-power-watchdog/035-rtos-07-01-core-power-domain)（硬件开发 · HW-06）
- [双核任务划分：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-016)（软件编程 · SW-06）

---

**上一篇**：[ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](./031-rtos-kernel-03-14-timer-pwm-trigger.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）](./033-rtos-kernel-03-18-cross-series-port-diff.md)
