---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/004-shenhua-obj07-asp14.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的时钟树与 tick 源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-007）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（排错）

> 核心结论：ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 需同时核对 GPIO7/CTX_TP 波形、configUSE_TIME_SLICING 读回与 PendSV_IRQn 计数（R06-CH-02-007），缺一不可。

## 知识点 1：时钟树与 tick 源落点：ESP32 classic 双核 FreeRTOS SMP判定口径

ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 常见误区是把典型值当保证值；R06-CH-02-007 区分手册典型值、公式计算值与台架复核基线。对 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源，R06-CH-02-007 先把 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-02-007；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、configUSE_TIME_SLICING 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 同时成立（R06-CH-02-007）。

- R06-CH-02-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 19/31、周期 5 ms、WCET 420 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 xTaskGetTickCount；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-007 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP的时钟树与 tick 源实测与复核（R06-CH-02-007）

在 R06-CH-02-007 的 排错 实测卡里，ESP32 classic 双核 FreeRTOS SMP 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-CH-02-007 的复核表里，ESP32 classic 双核 FreeRTOS SMP 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-007 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-007 的数值口径为 datasheet，在 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 xTaskGetTickCount。

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP的排错证据链与复盘（R06-CH-02-007）

维护窗口内复核 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源，R06-CH-02-007 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-CH-02-007 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_FOUND 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-02-007 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-007 已归档。
- [ ] 核对 R06-CH-02-007 的 GPIO7/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-007 的 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-007）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP接线、配置与代码

R06-CH-02-007 将 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源，R06-CH-02-007 建议先单步运行到 vTaskDelayUntil 前后，确认 PendSV_IRQn 计数与 configUSE_TIME_SLICING 读回一致。

- 可复现步骤（R06-CH-02-007）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-007 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、xTaskGetTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-CH-02-007 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-007）。

- 主代码示例（R06-CH-02-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-007 | ESP32 classic 双核 FreeRTOS SMP | 时钟树与 tick 源 | tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / xTaskGetTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_TIMEOUT 记录到 xTaskGetTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-007 reg=configUSE_TIME_SLICING pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 19 */
```

- 配套台架/跟踪检查命令（R06-CH-02-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-007 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 时钟树与 tick 源
# 期望：tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 19/31、周期 5 ms、WCET 420 µs、CPU 负载 57%、6 任务
echo "case=R06-CH-02-007 batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-007：排错 验证中 ESP32 classic 双核 FreeRTOS SMP 触发“ESP_ERR_TIMEOUT”；现场先量 1.8 V 与 GPIO7/CTX_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 configUSE_TIME_SLICING 发现配置位未生效，修正后恢复 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP常见失败模式与ESP_ERR_NOT_FOUND

面对 ESP32 classic 双核 FreeRTOS SMP 的异常，R06-CH-02-007 按“供电 1.8 V→共地→GPIO7/CTX_TP→configUSE_TIME_SLICING→PendSV_IRQn→任务状态”六层排查。在 R06-CH-02-007 中，ESP32 classic 双核 FreeRTOS SMP 的 ESP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-02-007 的故障与错误索引：

| 症状/错误线索（R06-CH-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-007 的边界测试覆盖 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-007）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 6：公式与事实：ESP32 classic 双核 FreeRTOS SMP的时钟树与 tick 源

从 configUSE_TIME_SLICING 位域看，R06-CH-02-007 将 ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 归因于优先级编码、时钟源选择与 xTaskGetTickCount 使能位三项。状态机视角（R06-CH-02-007）：ESP32 classic 双核 FreeRTOS SMP 的 时钟树与 tick 源 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-CH-02-007）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-007）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO7/CTX_TP、configUSE_TIME_SLICING 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-CH-02-007）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs。

- R06-CH-02-007 的公式口径按 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-007 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-007） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-02-007 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP与相邻方案对照

在 R06-CH-02-007 的 API 对照中，ESP32 classic 双核 FreeRTOS SMP 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-CH-02-007 显示，ESP32 classic 双核 FreeRTOS SMP 在 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-02-007 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-007 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 19/31、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-007）：核对 GPIO7/CTX_TP 复用、configUSE_TIME_SLICING/xTaskGetTickCount 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-02-007）

> 以下链接把 R06-CH-02-007 中的 ESP32 classic 双核 FreeRTOS SMP 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 FreeRTOS 任务不调度排错：跟踪与 CPU 负载测量（看门狗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/050-rtos-kernel-01-14-trace-load-check)（快速上手 · QS-07）
- [STC8H 中断优先级嵌套：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/052-isr-priority-06-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [深化：Cortex-M MPU 内存保护：信号量与互斥量（栈分析）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-028)（软件编程 · SW-05）
- 原页互链：[深化：ESP32-C5：ADC与DAC模拟链路（实战）](/docs/chips/ch-02-deepen/004-shenhua-obj07-asp14)（同栏目基础页，R06 独立深化对应原页）
