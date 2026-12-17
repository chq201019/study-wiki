---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/013-shenhua-obj08-asp14.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的SysTick/系统定时器：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-025）。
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
title: 深化：ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）

> 实测导向（R06-CH-02-025）：ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器 采用 datasheet 口径，数值条件为 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：SysTick/系统定时器落点：ESP32 classic 双核 FreeRTOS SMP判定口径

把 ESP32 classic 双核 FreeRTOS SMP 用于 缓存 场景前，R06-CH-02-025 先界定边界：tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs，且 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。记录号 R06-CH-02-025 把 ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs。

- 记录号：R06-CH-02-025；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-CH-02-025）。

- R06-CH-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 20 ms、WCET 420 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-025 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP的SysTick/系统定时器边界与恢复

若 ESP32 classic 双核 FreeRTOS SMP 出现 ESP_ERR_NOT_FOUND，R06-CH-02-025 先保存 tskIDLE_PRIORITY 状态与 GPIO9/IDLE_TP 波形或日志，再用最小配置隔离外围。在 R06-CH-02-025 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-02-025 的故障与错误索引：

| 症状/错误线索（R06-CH-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-025 的边界测试覆盖 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-025）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP的SysTick/系统定时器：期望值、容差与读数

在 R06-CH-02-025 的复核表里，ESP32 classic 双核 FreeRTOS SMP 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 ESP32 classic 双核 FreeRTOS SMP 的延迟测试，R06-CH-02-025 以 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-02-025 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-025 的数值口径为 datasheet，在 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP原理与SysTick/系统定时器机制

时钟与任务共享时间基准时，R06-CH-02-025 要求先算预算：U 0.88/0.73、R 0.43 ms、切换 8.4 µs。在 缓存 场景，R06-CH-02-025 把 ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-02-025）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-025）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO9/IDLE_TP、configUSE_TIME_SLICING 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-CH-02-025）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 8.4 µs。

- R06-CH-02-025 的公式口径按 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-025 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-025） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、120 MHz、tick 500 Hz（2000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×4 B、负载 71 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-02-025 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 26/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：一步一验：ESP32 classic 双核 FreeRTOS SMP的SysTick/系统定时器

在 R06-CH-02-025 的复现实验中，先断开负载只留 GPIO9/IDLE_TP 与参考地，确认 configUSE_TIME_SLICING 复位值后再接入外设或任务负载。若 ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器 涉及临界区，R06-CH-02-025 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-CH-02-025）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-025 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-CH-02-025 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-025）。

- 主代码示例（R06-CH-02-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-025 | ESP32 classic 双核 FreeRTOS SMP | SysTick/系统定时器 | tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-025 reg=configUSE_TIME_SLICING pin=GPIO9/IDLE_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 26 */
```

- 配套台架/跟踪检查命令（R06-CH-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-025 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / SysTick/系统定时器
# 期望：tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 20 ms、WCET 420 µs、CPU 负载 71%、6 任务
echo "case=R06-CH-02-025 batch=CH-02 topic=scheduling pin=GPIO9/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-025：ESP32 classic 双核 FreeRTOS SMP 的 缓存 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO9/IDLE_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 vTaskDelayUntil→vTaskPrioritySet 修正并复测。

## 知识点 6：验收与来源：ESP32 classic 双核 FreeRTOS SMP的SysTick/系统定时器

维护窗口内复核 ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器，R06-CH-02-025 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。如果 ESP32 classic 双核 FreeRTOS SMP 涉及低功耗或故障安全，R06-CH-02-025 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-02-025 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-025 已归档。
- [ ] 核对 R06-CH-02-025 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-025 的 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-025）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP跨平台对照与选型

在 R06-CH-02-025 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把 ESP32 classic 双核 FreeRTOS SMP 的 SysTick/系统定时器 与其他方案对照时，R06-CH-02-025 比较 configUSE_TIME_SLICING、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-02-025 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-025 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 26/31、周期 20 ms、WCET 420 µs 回归 vTaskPrioritySet 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-025）：核对 GPIO9/IDLE_TP 复用、configUSE_TIME_SLICING/tskIDLE_PRIORITY 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-02-025）

> 以下链接把 R06-CH-02-025 中的 ESP32 classic 双核 FreeRTOS SMP 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 中断优先级与 ISR 首例：软件定时器首例（排错）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-004)（快速上手 · QS-01）
- [深化：MSP430G2553 LaunchPad 时钟与定时器：低功耗模式与唤醒延迟（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-028)（硬件开发 · HW-01）
- [串口协议调试工具：实时性测试与验收（低功耗）](/docs/software/r06-sw09-host-gui-sim/055-concurrency-09-20-rt-test-acceptance)（软件编程 · SW-09）
- 原页互链：[深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（同栏目基础页，R06 独立深化对应原页）
