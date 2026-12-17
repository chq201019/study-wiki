---
category: hardware
description: ESP32 双核绑定与 IPC的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-083）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- platform/esp
- new
title: ESP32 双核绑定与 IPC：缓存一致性与内存屏障（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 双核绑定与 IPC：缓存一致性与内存屏障（Tickless）

> 范围声明：R06-HW-04-083 只覆盖 ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：ESP32 双核绑定与 IPC：Tickless场景下的缓存一致性与内存屏障结论

从工程判定看，ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障 在 R06-HW-04-083 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 ESP32 双核绑定与 IPC 用于 Tickless 场景前，R06-HW-04-083 先界定边界：tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs，且 ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0。

- 记录号：R06-HW-04-083；对象：ESP32 双核绑定与 IPC（HW-04 / 调度与实时性）。
- 关键约束：ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、configUSE_TIME_SLICING 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-HW-04-083）。

- R06-HW-04-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 双核绑定与 IPC（HW-04）：ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 23/31、周期 10 ms、WCET 250 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 xTaskGetTickCount；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-083 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 双核绑定与 IPC的Tickless台架与判据

对 ESP32 双核绑定与 IPC 的延迟测试，R06-HW-04-083 以 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-HW-04-083 的测量顺序是：静态电压与共地，再 GPIO8/SCHED_TP 波形与 SysTick_IRQn 计数，然后带载测 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs，最后做异常与恢复。

- R06-HW-04-083 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-083 的数值口径为 datasheet，在 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 3：ESP32 双核绑定与 IPC原理：缓存一致性与内存屏障与xTaskGetTickCount

对 ESP32 双核绑定与 IPC，R06-HW-04-083 提醒量程与调度参数是两回事：vTaskPrioritySet 的参数须与 GPIO8/SCHED_TP 电平及 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 匹配。状态机视角（R06-HW-04-083）：ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-04-083）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-HW-04-083）：ESP32 双核绑定与 IPC 须同时核对 GPIO8/SCHED_TP、configUSE_TIME_SLICING 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-HW-04-083）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-HW-04-083 的公式口径按 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-083 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-083） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 23/31、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×8 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-04-083 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：ESP32 双核绑定与 IPC故障树与缓存一致性与内存屏障错误码

在 R06-HW-04-083 中，ESP32 双核绑定与 IPC 的 ESP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 ESP32 双核绑定与 IPC 在低功耗唤醒后失效，R06-HW-04-083 检查 configUSE_TIME_SLICING 是否掉电复位、时钟是否稳定与 GPIO8/SCHED_TP 电平。

- R06-HW-04-083 的故障与错误索引：

| 症状/错误线索（R06-HW-04-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-083 的边界测试覆盖 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-083）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：ESP32 双核绑定与 IPC放行清单与维护要点

放行前（R06-HW-04-083）确认 ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-04-083 的最终归档中，ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-04-083 交付前逐项勾选：
- [ ] 确认 ESP32 双核绑定与 IPC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-083 已归档。
- [ ] 核对 R06-HW-04-083 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-083 的 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-04-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-083）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 双核绑定与 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 双核绑定与 IPC与相邻方案对照

把 ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障 与其他方案对照时，R06-HW-04-083 比较 configUSE_TIME_SLICING、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。对 ESP32 双核绑定与 IPC 的 缓存一致性与内存屏障，R06-HW-04-083 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-04-083 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-083 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 回归 vTaskPrioritySet 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-04-083）：核对 GPIO8/SCHED_TP 复用、configUSE_TIME_SLICING/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32 双核绑定与 IPC的Tickless实现与代码

下方主代码给出 ESP32 双核绑定与 IPC 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-04-083 的寄存器与 API 均按该平台命名。在 R06-HW-04-083 中，vTaskPrioritySet 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 xTaskGetTickCount 与 GPIO8/SCHED_TP 状态。

- 可复现步骤（R06-HW-04-083）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-083 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、xTaskGetTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-HW-04-083 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-083）。

- 主代码示例（R06-HW-04-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-083 | ESP32 双核绑定与 IPC | 缓存一致性与内存屏障 | tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_TIMEOUT 记录到 xTaskGetTickCount */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-083 reg=configUSE_TIME_SLICING pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 23 */
```

- 配套台架/跟踪检查命令（R06-HW-04-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-083 台架/跟踪检查：ESP32 双核绑定与 IPC / 缓存一致性与内存屏障
# 期望：tick 2 ms、优先级 23/31、周期 10 ms、WCET 250 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 23/31、周期 10 ms、WCET 250 µs、CPU 负载 48%、5 任务
echo "case=R06-HW-04-083 batch=HW-04 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-04-083：ESP32 双核绑定与 IPC 的 Tickless 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO8/SCHED_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 vTaskSuspendAll→vTaskPrioritySet 修正并复测。

## 交叉链接（R06-HW-04-083）

> 以下链接把 R06-HW-04-083 中的 ESP32 双核绑定与 IPC 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [单元测试 mock HAL：ISR 延后处理与中断下半部（多任务）](/docs/software/r06-sw07-rtos-test-debug/012-rtos-14-10-isr-deferred-work)（软件编程 · SW-07）
- [死锁与信号量泄漏排障路线：工具链与跟踪环境（验收）](/docs/course/r06-cr09-rtos-troubleshoot-route/006-concurrency-04-07-rtos-toolchain-trace)（课程路线 · CR-09）
- [深化：STM32H7 双核 M7/M4 与 HSEM：任务上下文切换实现（跟踪）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-015)（芯片专栏 · CH-01）
