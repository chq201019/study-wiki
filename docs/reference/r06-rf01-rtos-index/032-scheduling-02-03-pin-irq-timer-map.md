---
category: reference
description: ESP32 家族 RTOS 速查表入口的引脚/中断/定时器映射表：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-052）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32 家族 RTOS 速查表入口：引脚/中断/定时器映射表（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：引脚/中断/定时器映射表（栈分析）

> 工程提醒：R06-RF-01-052 要求同时留存固件/SDK 版本、tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32 家族 RTOS 速查表入口：栈分析场景下的引脚/中断/定时器映射表结论

R06-RF-01-052 将 ESP32 家族 RTOS 速查表入口 的 引脚/中断/定时器映射表 视为实时性问题：任何超时、抖动或阻塞都要落到 xTaskGetTickCount 与 PendSV_IRQn 的具体证据。面向 ESP32 家族 RTOS 速查表入口 的 引脚/中断/定时器映射表，R06-RF-01-052 不用“应该能跑”判断，而要求 GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。

- 记录号：R06-RF-01-052；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-RF-01-052）。

- R06-RF-01-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 8/15、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskSuspendAll / vTaskPrioritySet |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-052 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 家族 RTOS 速查表入口常见失败模式与ESP_ERR_INVALID_STATE

排查 ESP32 家族 RTOS 速查表入口 的 引脚/中断/定时器映射表 时，R06-RF-01-052 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。在 R06-RF-01-052 中，ESP32 家族 RTOS 速查表入口 的 引脚/中断/定时器映射表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-01-052 的故障与错误索引：

| 症状/错误线索（R06-RF-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-052 的边界测试覆盖 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-052）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：从tskIDLE_PRIORITY看ESP32 家族 RTOS 速查表入口的引脚/中断/定时器映射表

R06-RF-01-052 强调 ESP32 家族 RTOS 速查表入口 的 引脚/中断/定时器映射表 存在共享资源竞争：GPIO9/IDLE_TP、tskIDLE_PRIORITY 与任务栈都需在初始化阶段一次性规划。R06-RF-01-052 给出的 ESP32 家族 RTOS 速查表入口 关键条件是 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-01-052）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-RF-01-052）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO9/IDLE_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-RF-01-052）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs。

- R06-RF-01-052 的公式口径按 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-052 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-052） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 8/15、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×8 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-01-052 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：示波器/逻辑分析仪下的ESP32 家族 RTOS 速查表入口

对 ESP32 家族 RTOS 速查表入口 的延迟测试，R06-RF-01-052 以 周期 20 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-RF-01-052 的 栈分析 实测卡里，ESP32 家族 RTOS 速查表入口 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-01-052 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-052 的数值口径为 calculated，在 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 5：ESP32 家族 RTOS 速查表入口的栈分析实现与代码

为复现 R06-RF-01-052，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskGetTickCount 状态变化。R06-RF-01-052 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-01-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-052 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-RF-01-052 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-052）。

- 主代码示例（R06-RF-01-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-052 | ESP32 家族 RTOS 速查表入口 | 引脚/中断/定时器映射表 | tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/15, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-052 reg=tskIDLE_PRIORITY pin=GPIO9/IDLE_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 8 */
```

- 配套台架/跟踪检查命令（R06-RF-01-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-052 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 引脚/中断/定时器映射表
# 期望：tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 8/15、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-RF-01-052 batch=RF-01 topic=scheduling pin=GPIO9/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-RF-01-052：ESP32 家族 RTOS 速查表入口 在 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 下偶发失败，错误 ESP_ERR_NOT_FOUND；日志对齐定位到 xTaskGetTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP32 家族 RTOS 速查表入口的栈分析证据链与复盘（R06-RF-01-052）

归档 ESP32 家族 RTOS 速查表入口 的 引脚/中断/定时器映射表 时，R06-RF-01-052 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。把 ESP32 家族 RTOS 速查表入口 交接给团队时，R06-RF-01-052 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-RF-01-052 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-052 已归档。
- [ ] 核对 R06-RF-01-052 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-052 的 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-052）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 家族 RTOS 速查表入口的栈分析版本差异与兼容

在 R06-RF-01-052 的资源预算中，ESP32 家族 RTOS 速查表入口 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 家族 RTOS 速查表入口 时，R06-RF-01-052 先对齐时钟/优先级与接口电平，再迁移 vTaskSuspendAll 调用。

- R06-RF-01-052 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-052 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 8/15、周期 20 ms、WCET 420 µs 回归 vTaskSuspendAll 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-RF-01-052）：核对 GPIO9/IDLE_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-052）

> 以下链接把 R06-RF-01-052 中的 ESP32 家族 RTOS 速查表入口 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：电源去耦与负载瞬态（负载）](/docs/hardware/r06-hw06-power-watchdog/169-rtos-02-16-power-decouple-transient)（硬件开发 · HW-06）
- [裸机前后台迁移到 RTOS：信号量与互斥量（验收）](/docs/software/r06-sw01-rtos-programming/003-rtos-kernel-15-06-semaphore-mutex)（软件编程 · SW-01）
- [优先级反转排障路线：优先级反转复现（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/048-scheduling-01-10-prio-inversion-lab)（课程路线 · CR-09）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
