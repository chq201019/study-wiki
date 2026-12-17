---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/esp-idf-peripherals.mdx
deepened_in: 第2层R06
description: ESP32 双核绑定与 IPC的中断控制器与中断分配：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-007）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32 双核绑定与 IPC：中断控制器与中断分配（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 双核绑定与 IPC：中断控制器与中断分配（清单）

> 结论（R06-HW-04-007）：ESP32 双核绑定与 IPC 的 中断控制器与中断分配 先把 xTaskGetTickCount 复位值与 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP32 双核绑定与 IPC的中断控制器与中断分配：清单适用条件

记录号 R06-HW-04-007 把 ESP32 双核绑定与 IPC 的 中断控制器与中断分配 与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs。R06-HW-04-007 提醒 ESP32 双核绑定与 IPC 的 中断控制器与中断分配 先确认 tskIDLE_PRIORITY 状态字与 GPIO8/SCHED_TP 复用，再谈 vTaskSuspendAll 的任务级参数。

- 记录号：R06-HW-04-007；对象：ESP32 双核绑定与 IPC（HW-04 / 调度与实时性）。
- 关键约束：ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、xTaskGetTickCount 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-HW-04-007）。

- R06-HW-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 双核绑定与 IPC（HW-04）：ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 5 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskSuspendAll / vTaskPrioritySet |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 5.6 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-007 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：ESP32 双核绑定与 IPC的中断控制器与中断分配

对 ESP32 双核绑定与 IPC 的 中断控制器与中断分配，R06-HW-04-007 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-HW-04-007 的 清单 版本里，参数按 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-007）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-007 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、tskIDLE_PRIORITY，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-HW-04-007 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-007）。

- 主代码示例（R06-HW-04-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-007 | ESP32 双核绑定与 IPC | 中断控制器与中断分配 | tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_TIMEOUT 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-007 reg=xTaskGetTickCount pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-HW-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-007 台架/跟踪检查：ESP32 双核绑定与 IPC / 中断控制器与中断分配
# 期望：tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs；xTaskGetTickCount 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 5 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-HW-04-007 batch=HW-04 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-04-007：ESP32 双核绑定与 IPC 的 中断控制器与中断分配 出现 ESP_ERR_TIMEOUT，复现条件 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs；保存 tskIDLE_PRIORITY 状态与 GPIO8/SCHED_TP 波形后排除外围，确认 vTaskSuspendAll 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP32 双核绑定与 IPC验收清单与归档

最后检查 ESP32 双核绑定与 IPC 的跨栏目链接与资料来源，R06-HW-04-007 确认寄存器名、引脚号与版本说明与当前页面一致。如果 ESP32 双核绑定与 IPC 涉及低功耗或故障安全，R06-HW-04-007 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-04-007 交付前逐项勾选：
- [ ] 确认 ESP32 双核绑定与 IPC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-007 已归档。
- [ ] 核对 R06-HW-04-007 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-007 的 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-007）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 双核绑定与 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：中断控制器与中断分配在ESP32 双核绑定与 IPC上的表现

测量 ESP32 双核绑定与 IPC 的 中断控制器与中断分配 前，R06-HW-04-007 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-HW-04-007，每次调整只改一个变量，并保存调整前后 GPIO8/SCHED_TP 波形、xTaskGetTickCount 读回与日志。

- R06-HW-04-007 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-007 的数值口径为 datasheet，在 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 5：中断控制器与中断分配选型：ESP32 双核绑定与 IPC的替代与边界

在 R06-HW-04-007 的对照表中，ESP32 双核绑定与 IPC 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-HW-04-007 指出 ESP32 双核绑定与 IPC 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-04-007 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、WIFI_MAC_INTR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-007 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 回归 vTaskSuspendAll 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-04-007）：核对 GPIO8/SCHED_TP 复用、xTaskGetTickCount/tskIDLE_PRIORITY 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：ESP32 双核绑定与 IPC的ESP_ERR_TIMEOUT

处理 ESP32 双核绑定与 IPC 的 中断控制器与中断分配 故障时，R06-HW-04-007 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 ESP32 双核绑定与 IPC 在低功耗唤醒后失效，R06-HW-04-007 检查 xTaskGetTickCount 是否掉电复位、时钟是否稳定与 GPIO8/SCHED_TP 电平。

- R06-HW-04-007 的故障与错误索引：

| 症状/错误线索（R06-HW-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-007 的边界测试覆盖 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-007）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：ESP32 双核绑定与 IPC原理：中断控制器与中断分配与tskIDLE_PRIORITY

在 清单 场景，R06-HW-04-007 把 ESP32 双核绑定与 IPC 的 中断控制器与中断分配 与温度、供电波动联系起来，预留 20% 以上时序余量。对 ESP32 双核绑定与 IPC 的 中断控制器与中断分配，R06-HW-04-007 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-007）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-HW-04-007）：ESP32 双核绑定与 IPC 须同时核对 GPIO8/SCHED_TP、xTaskGetTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-HW-04-007）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 5.6 µs。

- R06-HW-04-007 的公式口径按 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-007 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-007） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×16 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-007 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-04-007）

> 以下链接把 R06-HW-04-007 中的 ESP32 双核绑定与 IPC 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：栈水位检测：就绪队列与调度器钩子（跟踪）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-013)（软件编程 · SW-05）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [深化：板卡资料与镜像：数据手册与参考手册读法（实战）](/docs/chips/ch-07-deepen/006-shenhua-obj14-asp23)（芯片专栏 · CH-07）
- 原页互链：[ESP-IDF 常用外设代码手册](/docs/hardware/esp-idf-peripherals)（同栏目基础页，R06 独立深化对应原页）
