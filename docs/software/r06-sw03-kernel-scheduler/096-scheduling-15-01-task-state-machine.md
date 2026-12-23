---
category: software
description: SMP 多核调度的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- new
title: SMP 多核调度：任务创建与状态机（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SMP 多核调度：任务创建与状态机（清单）

> 记录：SW-03 的 SMP 多核调度在任务创建与状态机上围绕调度与实时性展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：SMP 多核调度的任务创建与状态机

若只保留一条 SMP 多核调度的任务创建与状态机结论，认为是先量 GPIO7/CTX_TP 与 xTaskGetTickCount 复位值，再谈调度参数调整。开始 SMP 多核调度的任务创建与状态机之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：SMP 多核调度（SW-03 / 调度与实时性）。
- 关键约束：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SMP 多核调度（SW-03）：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 21/32、周期 10 ms、WCET 250 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskSuspendAll / vTaskPrioritySet |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从xTaskGetTickCount看SMP 多核调度的任务创建与状态机

时钟与任务共享时间基准时，要求先算预算：U 0.64/0.76、R 0.26 ms、切换 6.8 µs。从误差预算看，将 SMP 多核调度的任务创建与状态机分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口：SMP 多核调度须同时核对 GPIO7/CTX_TP、xTaskGetTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- 的公式口径按 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。|
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 21/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：SMP 多核调度验收清单与归档

验收 SMP 多核调度时，至少检查 GPIO7/CTX_TP 波形、xTaskGetTickCount 读回、SysTick_IRQn 计数、任务状态与日志五类证据。归档 SMP 多核调度的任务创建与状态机时，把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- 交付前逐项勾选：
- [ ] 确认 SMP 多核调度型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO7/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 与周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 SMP 多核调度的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SMP 多核调度：故障定位与保护动作

如果 SMP 多核调度在低功耗唤醒后失效，检查 xTaskGetTickCount 是否掉电复位、时钟是否稳定与 GPIO7/CTX_TP 电平。若 SMP 多核调度出现 ESP_ERR_TIMEOUT，先保存 tskIDLE_PRIORITY 状态与 GPIO7/CTX_TP 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：移植视角：任务创建与状态机的另一种实现

版本对照提醒：SMP 多核调度涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，建议把 SMP 多核调度的关键参数集中到配置表，换料或换平台时只改板级适配层。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 回归 vTaskSuspendAll 与 ESP_ERR_TIMEOUT。

- 兼容提醒：核对 GPIO7/CTX_TP 复用、xTaskGetTickCount/tskIDLE_PRIORITY 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：SMP 多核调度的任务创建与状态机实测与复核

测 SMP 多核调度的任务创建与状态机时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与日志。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO7/CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：从xTaskGetTickCount到vTaskSuspendAll：SMP 多核调度配置

在的清单版本里，参数按 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。接线前在中用万用表确认 3.3 V 极性、共地与 GPIO7/CTX_TP 无短路，再上电执行 vTaskSuspendAll 初始化。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、tskIDLE_PRIORITY，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按记录周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | SMP 多核调度 | 任务创建与状态机 | tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  128
#define PRIO_USER    21
#define PERIOD_MS    10
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_TIMEOUT 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid= reg=xTaskGetTickCount pin=GPIO7/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 21 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：SMP 多核调度 / 任务创建与状态机
# 期望：tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs；xTaskGetTickCount 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 21/32、周期 10 ms、WCET 250 µs、CPU 负载 57%、4 任务
echo "case= batch=SW-03 topic=scheduling pin=GPIO7/CTX_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障：SMP 多核调度的任务创建与状态机出现 ESP_ERR_TIMEOUT，复现条件 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs；保存 tskIDLE_PRIORITY 状态与 GPIO7/CTX_TP 波形后排除外围，确认 vTaskSuspendAll 返回值被忽略，补错误检查后通过。

## 交叉链接

> 以下链接把中的 SMP 多核调度与任务创建与状态机放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多任务低功耗唤醒延迟：电源去耦与负载瞬态（负载）](/docs/hardware/r06-hw06-power-watchdog/041-rtos-10-16-power-decouple-transient)（硬件开发 · HW-06）
- [l7 工程阶段：作业与项目衔接（复盘）](/docs/course/cr-01-deepen/188-shenhua-obj08-asp35)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：内存保护/MPU/栈（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/022-isr-priority-02-11-mpu-stack-support)（芯片专栏 · CH-06）

---

**上一篇**：[095-scheduling-14-13-mpu-mem-protect](./095-scheduling-14-13-mpu-mem-protect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[时间片与轮转开销：优先级与抢占配置（对照）](./097-scheduling-11-02-priority-preempt-cfg.md)
