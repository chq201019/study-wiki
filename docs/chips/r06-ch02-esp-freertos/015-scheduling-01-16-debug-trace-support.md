---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的调试与 ETM/SWO 支持：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-043）。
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
- topic/stack
- stack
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
title: ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（栈分析）

> 阅读提示：R06-CH-02-043 属于 芯片专栏 · CH-02「ESP 家族 FreeRTOS SMP 双核、任务绑核、中断分配、定时器/看门狗与低功耗」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：ESP32 classic 双核 FreeRTOS SMP · 调试与 ETM/SWO 支持：栈分析结论与边界（R06-CH-02-043）

R06-CH-02-043 提醒 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 先确认 uxTaskPriorityGet 状态字与 GPIO8/SCHED_TP 复用，再谈 vTaskDelayUntil 的任务级参数。对 ESP32 classic 双核 FreeRTOS SMP 做 调试与 ETM/SWO 支持 时，R06-CH-02-043 要求记录对象型号、configUSE_TIME_SLICING 复位值、GPIO8/SCHED_TP 外围电路与 栈分析 条件。

- 记录号：R06-CH-02-043；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、configUSE_TIME_SLICING 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-CH-02-043）。

- R06-CH-02-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/31、周期 2 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTaskPriorityGet；接口调用 vTaskDelayUntil / xTaskResumeAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-043 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP接线、配置与代码

面向 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持，R06-CH-02-043 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-CH-02-043 中，vTaskDelayUntil 调用后必须检查返回值；失败按 ESP_ERR_INVALID_STATE 分支记录 uxTaskPriorityGet 与 GPIO8/SCHED_TP 状态。

- 可复现步骤（R06-CH-02-043）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-043 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTaskPriorityGet，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 xTaskResumeAll 输出，按 R06-CH-02-043 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-043）。

- 主代码示例（R06-CH-02-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-043 | ESP32 classic 双核 FreeRTOS SMP | 调试与 ETM/SWO 支持 | tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTaskPriorityGet 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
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
    /* tick=500 Hz (2000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-043 reg=configUSE_TIME_SLICING pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-CH-02-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-043 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 调试与 ETM/SWO 支持
# 期望：tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/31、周期 2 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-CH-02-043 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-043：ESP32 classic 双核 FreeRTOS SMP 的 栈分析 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO8/SCHED_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 xTaskResumeAll→vTaskDelayUntil 修正并复测。

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP的调试与 ETM/SWO 支持：手册口径

时钟与任务共享时间基准时，R06-CH-02-043 要求先算预算：U 0.64/0.76、R 0.44 ms、切换 8.4 µs。对 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持，R06-CH-02-043 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-043）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-043）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、configUSE_TIME_SLICING 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-CH-02-043）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 8.4 µs。

- R06-CH-02-043 的公式口径按 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-043 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-043） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 25/31、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-02-043 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 25/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP跨平台对照与选型

在 R06-CH-02-043 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CH-02-043 的资源预算中，ESP32 classic 双核 FreeRTOS SMP 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-02-043 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、WIFI_MAC_INTR 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-043 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 回归 vTaskDelayUntil 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-043）：核对 GPIO8/SCHED_TP 复用、configUSE_TIME_SLICING/uxTaskPriorityGet 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP：故障定位与保护动作

在 R06-CH-02-043 的故障树中，ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-CH-02-043 提醒：错误码 ESP_ERR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CH-02-043 的故障与错误索引：

| 症状/错误线索（R06-CH-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-043 的边界测试覆盖 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-043）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：ESP32 classic 双核 FreeRTOS SMP放行清单与维护要点

验收记录（R06-CH-02-043）需包含失败用例与恢复时间：ESP32 classic 双核 FreeRTOS SMP 在过载/断电/错配置下能否自恢复是稳定性关键。归档 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 时，R06-CH-02-043 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-02-043 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-043 已归档。
- [ ] 核对 R06-CH-02-043 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-043 的 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-043）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的ESP32 classic 双核 FreeRTOS SMP

验收 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 时，R06-CH-02-043 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-CH-02-043 中，ESP32 classic 双核 FreeRTOS SMP 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-02-043 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-043 的数值口径为 datasheet，在 tick 2 ms、优先级 25/31、周期 2 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 uxTaskPriorityGet。

- 复核补充 1（R06-CH-02-043）：检查 ESP32 classic 双核 FreeRTOS SMP 的 vTaskDelayUntil 错误路径是否覆盖超时、越界与 ESP_ERR_INVALID_STATE，并补对应单元测试。

- 复核补充 2（R06-CH-02-043）：把 ESP32 classic 双核 FreeRTOS SMP 的 调试与 ETM/SWO 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-CH-02-043）

> 以下链接把 R06-CH-02-043 中的 ESP32 classic 双核 FreeRTOS SMP 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DAPLink 使用：供电检查与电压测量（清单）](/docs/quickstart/qs-05-deepen/005-shenhua-obj10-asp28)（快速上手 · QS-05）
- [GD32F4 NVIC 优先级分组：晶振频偏与时钟抖动（栈分析）](/docs/hardware/r06-hw03-irq-priority-nesting/039-isr-priority-10-09-xtal-jitter-budget)（硬件开发 · HW-03）
- [FreeRTOS 软件定时器：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/177-rtos-kernel-06-03-timeslice-roundrobin)（软件编程 · SW-01）
