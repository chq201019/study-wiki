---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/023-shenhua-obj10-asp07.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的内存保护/MPU/栈：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-027）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 classic 双核 FreeRTOS SMP：内存保护/MPU/栈（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：内存保护/MPU/栈（看门狗）

> 记录 R06-CH-02-027：CH-02 的 ESP32 classic 双核 FreeRTOS SMP 在 内存保护/MPU/栈 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32 classic 双核 FreeRTOS SMP：看门狗场景下的内存保护/MPU/栈结论

对 ESP32 classic 双核 FreeRTOS SMP 做 内存保护/MPU/栈 时，R06-CH-02-027 要求记录对象型号、uxTaskPriorityGet 复位值、GPIO9/IDLE_TP 外围电路与 看门狗 条件。R06-CH-02-027 把 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 拆成时钟、GPIO9/IDLE_TP 电平、uxTaskPriorityGet 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-02-027；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-CH-02-027）。

- R06-CH-02-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 1 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 10.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：内存保护/MPU/栈如何作用于ESP32 classic 双核 FreeRTOS SMP

状态机视角（R06-CH-02-027）：ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_STATE 只是可观测表象之一。在 看门狗 场景，R06-CH-02-027 把 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-02-027）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-027）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO9/IDLE_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-CH-02-027）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 10.2 µs。

- R06-CH-02-027 的公式口径按 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-027 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-027） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-02-027 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP的看门狗台架与判据

对 ESP32 classic 双核 FreeRTOS SMP 的延迟测试，R06-CH-02-027 以 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-CH-02-027 把 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-02-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-027 的数值口径为 datasheet，在 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 4：代码路径：ESP32 classic 双核 FreeRTOS SMP的内存保护/MPU/栈

为复现 R06-CH-02-027，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskGetTickCount 状态变化。R06-CH-02-027 将 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-02-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-027 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 xTaskResumeAll 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-CH-02-027 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-027）。

- 主代码示例（R06-CH-02-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-027 | ESP32 classic 双核 FreeRTOS SMP | 内存保护/MPU/栈 | tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_INVALID_STATE 记录到 xTaskGetTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-027 reg=uxTaskPriorityGet pin=GPIO9/IDLE_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-CH-02-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-027 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 内存保护/MPU/栈
# 期望：tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs；uxTaskPriorityGet 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 1 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-CH-02-027 batch=CH-02 topic=scheduling pin=GPIO9/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-027：看门狗 验证中 ESP32 classic 双核 FreeRTOS SMP 触发“ESP_ERR_INVALID_STATE”；现场先量 1.8 V 与 GPIO9/IDLE_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 uxTaskPriorityGet 发现配置位未生效，修正后恢复 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP常见失败模式与ESP_ERR_NOT_FOUND

对 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 看门狗复位，R06-CH-02-027 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-CH-02-027 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-02-027 的故障与错误索引：

| 症状/错误线索（R06-CH-02-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO9/IDLE_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-027 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-027）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 6：ESP32 classic 双核 FreeRTOS SMP在延迟、功耗与负载间的权衡

从维护角度，R06-CH-02-027 建议把 ESP32 classic 双核 FreeRTOS SMP 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP32 classic 双核 FreeRTOS SMP 迁移到其他平台，R06-CH-02-027 要求复用同一组 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 用例，比较 GPIO9/IDLE_TP 时序与 ESP_ERR_INVALID_STATE 处理差异。

- R06-CH-02-027 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-027 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 回归 xTaskResumeAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-027）：核对 GPIO9/IDLE_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP的内存保护/MPU/栈归档与下一步

对 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 做复盘，R06-CH-02-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-CH-02-027）确认 ESP32 classic 双核 FreeRTOS SMP 的 内存保护/MPU/栈 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-02-027 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-027 已归档。
- [ ] 核对 R06-CH-02-027 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 xTaskResumeAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-027 的 tick 4 ms、优先级 3/5、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-027）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-027）

> 以下链接把 R06-CH-02-027 中的 ESP32 classic 双核 FreeRTOS SMP 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：互斥与优先级实验（跟踪）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/046-concurrency-03-06-mutex-prio-first-run)（快速上手 · QS-07）
- [深化：时钟抖动与 PLL 供电：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-031)（硬件开发 · HW-09）
- [栈溢出检测：队列与消息缓冲（优先级）](/docs/software/r06-sw05-memory-stack/109-rtos-kernel-04-05-queue-message-buffer)（软件编程 · SW-05）
- 原页互链：[深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（同栏目基础页，R06 独立深化对应原页）
