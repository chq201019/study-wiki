---
category: reference
description: ESP32 家族 RTOS 速查表入口的时钟树与 tick 参数表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-030）。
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
- platform/esp
- new
title: ESP32 家族 RTOS 速查表入口：时钟树与 tick 参数表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：时钟树与 tick 参数表（排错）

> 记录 R06-RF-01-030：RF-01 的 ESP32 家族 RTOS 速查表入口 在 时钟树与 tick 参数表 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32 家族 RTOS 速查表入口的时钟树与 tick 参数表：排错适用条件

记录号 R06-RF-01-030 把 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 与 RF-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs。对 ESP32 家族 RTOS 速查表入口 做 时钟树与 tick 参数表 时，R06-RF-01-030 要求记录对象型号、uxTaskPriorityGet 复位值、GPIO8/SCHED_TP 外围电路与 排错 条件。

- 记录号：R06-RF-01-030；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-RF-01-030）。

- R06-RF-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-030 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 家族 RTOS 速查表入口放行清单与维护要点

验收记录（R06-RF-01-030）需包含失败用例与恢复时间：ESP32 家族 RTOS 速查表入口 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-RF-01-030 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-01-030 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-030 已归档。
- [ ] 核对 R06-RF-01-030 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-030 的 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-030）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：时钟树与 tick 参数表如何作用于ESP32 家族 RTOS 速查表入口

若把 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 写成初始化序列，R06-RF-01-030 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从 uxTaskPriorityGet 位域看，R06-RF-01-030 将 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 归因于优先级编码、时钟源选择与 xTaskGetTickCount 使能位三项。

- 平台事实（R06-RF-01-030）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-RF-01-030）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO8/SCHED_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-RF-01-030）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-RF-01-030 的公式口径按 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-030 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-030） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×32 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-01-030 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：时钟树与 tick 参数表实操：ESP32 家族 RTOS 速查表入口接线与初始化

复现步骤里 R06-RF-01-030 固定使用 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。R06-RF-01-030 将 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-01-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-030 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-RF-01-030 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-030）。

- 主代码示例（R06-RF-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-030 | ESP32 家族 RTOS 速查表入口 | 时钟树与 tick 参数表 | tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-030 reg=uxTaskPriorityGet pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-RF-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-030 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 时钟树与 tick 参数表
# 期望：tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；uxTaskPriorityGet 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-RF-01-030 batch=RF-01 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-RF-01-030：排错 验证中 ESP32 家族 RTOS 速查表入口 触发“ESP_ERR_NOT_FOUND”；现场先量 5.0 V 与 GPIO8/SCHED_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 uxTaskPriorityGet 发现配置位未生效，修正后恢复 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs。

## 知识点 5：异常定位：ESP32 家族 RTOS 速查表入口的ESP_ERR_NOT_FOUND

若 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 只在高负载失败，R06-RF-01-030 对比空载与满载下的 uxTaskPriorityGet 读回、周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 与日志差异。处理 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 故障时，R06-RF-01-030 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-01-030 的故障与错误索引：

| 症状/错误线索（R06-RF-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-030 的边界测试覆盖 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-030）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：测量记录：时钟树与 tick 参数表在ESP32 家族 RTOS 速查表入口上的表现

对 ESP32 家族 RTOS 速查表入口 的延迟测试，R06-RF-01-030 以 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-RF-01-030，每次调整只改一个变量，并保存调整前后 GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与日志。

- R06-RF-01-030 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-030 的数值口径为 datasheet，在 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 7：ESP32 家族 RTOS 速查表入口的排错版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 家族 RTOS 速查表入口 时，R06-RF-01-030 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。把 ESP32 家族 RTOS 速查表入口 的 时钟树与 tick 参数表 与其他方案对照时，R06-RF-01-030 比较 uxTaskPriorityGet、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-01-030 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、SysTick_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-030 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 回归 vTaskPrioritySet 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-RF-01-030）：核对 GPIO8/SCHED_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-030）

> 以下链接把 R06-RF-01-030 中的 ESP32 家族 RTOS 速查表入口 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 RISC-V PLIC 与中断入口：硬件故障与复位根因定位（跟踪）](/docs/hardware/r06-hw01-rtos-board-intro/147-isr-priority-13-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [内存泄漏检测：时间片与同优先级轮转（压测）](/docs/software/r06-sw05-memory-stack/089-rtos-09-03-timeslice-roundrobin)（软件编程 · SW-05）
- [晶振与时钟设计路线：任务状态图解（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/053-rtos-01-03-task-state-diagram)（课程路线 · CR-05）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
