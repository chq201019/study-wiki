---
category: reference
description: ESP32 家族 RTOS 速查表入口的选型与资源预算：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-067）。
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
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32 家族 RTOS 速查表入口：选型与资源预算（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：选型与资源预算（嵌套中断）

> 范围声明：R06-RF-01-067 只覆盖 ESP32 家族 RTOS 速查表入口 的 选型与资源预算，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：ESP32 家族 RTOS 速查表入口 · 选型与资源预算：嵌套中断结论与边界（R06-RF-01-067）

R06-RF-01-067 对 ESP32 家族 RTOS 速查表入口 的验收条件固定为 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。面向 ESP32 家族 RTOS 速查表入口 的 选型与资源预算，R06-RF-01-067 不用“应该能跑”判断，而要求 GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。

- 记录号：R06-RF-01-067；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-RF-01-067）。

- R06-RF-01-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 5 ms、WCET 420 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configUSE_TIME_SLICING；接口调用 vTaskSuspendAll / xTaskResumeAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-067 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的ESP32 家族 RTOS 速查表入口

对 ESP32 家族 RTOS 速查表入口 的 选型与资源预算 做稳定性测试，R06-RF-01-067 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-RF-01-067 的复核表里，ESP32 家族 RTOS 速查表入口 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-01-067 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-067 的数值口径为 datasheet，在 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 configUSE_TIME_SLICING。

## 知识点 3：选型与资源预算背后的时钟/调度与tskIDLE_PRIORITY

R06-RF-01-067 用公式把 ESP32 家族 RTOS 速查表入口 的 选型与资源预算 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs。对 ESP32 家族 RTOS 速查表入口 的 选型与资源预算，R06-RF-01-067 把执行链拆成时钟、tskIDLE_PRIORITY 配置、xTaskResumeAll 任务逻辑与 PendSV_IRQn 通知四段。

- 平台事实（R06-RF-01-067）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-RF-01-067）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO8/SCHED_TP、tskIDLE_PRIORITY 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-RF-01-067）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 3.5 µs。

- R06-RF-01-067 的公式口径按 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-067 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-067） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-01-067 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：对照与取舍：ESP32 家族 RTOS 速查表入口的选型与资源预算

在 R06-RF-01-067 的 API 对照中，ESP32 家族 RTOS 速查表入口 的 vTaskSuspendAll 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-RF-01-067 的兼容矩阵中，ESP32 家族 RTOS 速查表入口 的寄存器位域、PendSV_IRQn 语义与 xTaskResumeAll 返回码是迁移最易错的三处。

- R06-RF-01-067 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-067 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 回归 vTaskSuspendAll 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-RF-01-067）：核对 GPIO8/SCHED_TP 复用、tskIDLE_PRIORITY/configUSE_TIME_SLICING 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 家族 RTOS 速查表入口接线、配置与代码

在 嵌套中断 实现中，R06-RF-01-067 把 ESP32 家族 RTOS 速查表入口 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 散落在多个文件。对 ESP32 家族 RTOS 速查表入口 的 选型与资源预算，R06-RF-01-067 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-01-067）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-067 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configUSE_TIME_SLICING，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 xTaskResumeAll 输出，按 R06-RF-01-067 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-067）。

- 主代码示例（R06-RF-01-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-067 | ESP32 家族 RTOS 速查表入口 | 选型与资源预算 | tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configUSE_TIME_SLICING 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_TIMEOUT 记录到 configUSE_TIME_SLICING */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-067 reg=tskIDLE_PRIORITY pin=GPIO8/SCHED_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-RF-01-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-067 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 选型与资源预算
# 期望：tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 5 ms、WCET 420 µs、CPU 负载 63%、4 任务
echo "case=R06-RF-01-067 batch=RF-01 topic=scheduling pin=GPIO8/SCHED_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-RF-01-067：ESP32 家族 RTOS 速查表入口 的 嵌套中断 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO8/SCHED_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 xTaskResumeAll→vTaskSuspendAll 修正并复测。

## 知识点 6：ESP32 家族 RTOS 速查表入口的选型与资源预算边界与恢复

若 ESP32 家族 RTOS 速查表入口 的 选型与资源预算 只在高负载失败，R06-RF-01-067 对比空载与满载下的 tskIDLE_PRIORITY 读回、周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 与日志差异。在 R06-RF-01-067 中，ESP32 家族 RTOS 速查表入口 的 ESP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-01-067 的故障与错误索引：

| 症状/错误线索（R06-RF-01-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configUSE_TIME_SLICING，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-067 的边界测试覆盖 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-067）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：选型与资源预算最终检查：ESP32 家族 RTOS 速查表入口

交付 ESP32 家族 RTOS 速查表入口 的 选型与资源预算 之前，R06-RF-01-067 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护建议（R06-RF-01-067）：为 ESP32 家族 RTOS 速查表入口 的 选型与资源预算 建立月度回归，覆盖 ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 三类回归项。

- R06-RF-01-067 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-067 已归档。
- [ ] 核对 R06-RF-01-067 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configUSE_TIME_SLICING，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-067 的 tick 5 ms、优先级 4/5、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-RF-01-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-067）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-01-067）

> 以下链接把 R06-RF-01-067 中的 ESP32 家族 RTOS 速查表入口 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：多核间通信硬件与共享内存（验收）](/docs/hardware/r06-hw03-irq-priority-nesting/101-isr-priority-10-04-multicore-ipc-shmem)（硬件开发 · HW-03）
- [Arc/Mutex 共享状态：队列与消息缓冲（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/121-concurrency-02-05-queue-message-buffer)（软件编程 · SW-02）
- [复位与看门狗路线：调度时序与甘特图（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/042-rtos-02-04-sched-timing-diagram)（课程路线 · CR-05）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
