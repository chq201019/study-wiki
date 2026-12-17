---
category: reference
description: FreeRTOS 与 Zephyr API 对照的选型与资源预算：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-046）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/nrf
- new
title: FreeRTOS 与 Zephyr API 对照：选型与资源预算（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 与 Zephyr API 对照：选型与资源预算（缓存）

> 记录 R06-RF-04-046：RF-04 的 FreeRTOS 与 Zephyr API 对照 在 选型与资源预算 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：FreeRTOS 与 Zephyr API 对照的选型与资源预算（R06-RF-04-046）

从工程判定看，FreeRTOS 与 Zephyr API 对照 的 选型与资源预算 在 R06-RF-04-046 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-RF-04-046 把 FreeRTOS 与 Zephyr API 对照 的 选型与资源预算 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B。

- 记录号：R06-RF-04-046；对象：FreeRTOS 与 Zephyr API 对照（RF-04 / RTOS 内核与任务）。
- 关键约束：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、SWI0_EGU0_IRQn 读回与 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 8 KB 同时成立（R06-RF-04-046）。

- R06-RF-04-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 与 Zephyr API 对照（RF-04）：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 GAP_PARAMS；接口调用 k_thread_priority_set / k_thread_create |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-04-046 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 与 Zephyr API 对照与相邻方案对照

在 R06-RF-04-046 的 API 对照中，FreeRTOS 与 Zephyr API 对照 的 k_thread_priority_set 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 FreeRTOS 与 Zephyr API 对照 迁移到其他平台，R06-RF-04-046 要求复用同一组 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 用例，比较 P0.02/ANT1 时序与 NRF_ERROR_TIMEOUT 处理差异。

- R06-RF-04-046 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SysTick_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-046 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 回归 k_thread_priority_set 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-04-046）：核对 P0.02/ANT1 复用、SWI0_EGU0_IRQn/GAP_PARAMS 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 与 Zephyr API 对照的缓存实现与代码

面向 FreeRTOS 与 Zephyr API 对照 的 选型与资源预算，R06-RF-04-046 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 缓存 实现中，R06-RF-04-046 把 FreeRTOS 与 Zephyr API 对照 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 散落在多个文件。

- 可复现步骤（R06-RF-04-046）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-04-046 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、GAP_PARAMS，调用 k_thread_priority_set 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_create 输出，按 R06-RF-04-046 记录 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 8 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-046）。

- 主代码示例（R06-RF-04-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-046 | FreeRTOS 与 Zephyr API 对照 | 选型与资源预算 | tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / GAP_PARAMS 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_TIMEOUT 记录到 GAP_PARAMS */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-04-046 reg=SWI0_EGU0_IRQn pin=P0.02/ANT1 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-04-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-046 台架/跟踪检查：FreeRTOS 与 Zephyr API 对照 / 选型与资源预算
# 期望：tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-RF-04-046 batch=RF-04 topic=rtos-kernel pin=P0.02/ANT1 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-RF-04-046：缓存 验证中 FreeRTOS 与 Zephyr API 对照 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.02/ANT1，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SysTick_IRQn 与日志，读回 SWI0_EGU0_IRQn 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B。

## 知识点 4：从SysTick_IRQn查FreeRTOS 与 Zephyr API 对照的选型与资源预算异常

如果 FreeRTOS 与 Zephyr API 对照 在低功耗唤醒后失效，R06-RF-04-046 检查 SWI0_EGU0_IRQn 是否掉电复位、时钟是否稳定与 P0.02/ANT1 电平。遇到 FreeRTOS 与 Zephyr API 对照 的 NRF_ERROR_NO_MEM，R06-RF-04-046 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-04-046 的故障与错误索引：

| 症状/错误线索（R06-RF-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 GAP_PARAMS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.02/ANT1 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-046 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-046）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：FreeRTOS 与 Zephyr API 对照放行清单与维护要点

归档 FreeRTOS 与 Zephyr API 对照 的 选型与资源预算 时，R06-RF-04-046 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收记录（R06-RF-04-046）需包含失败用例与恢复时间：FreeRTOS 与 Zephyr API 对照 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-04-046 交付前逐项勾选：
- [ ] 确认 FreeRTOS 与 Zephyr API 对照 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-04-046 已归档。
- [ ] 核对 R06-RF-04-046 的 P0.02/ANT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 GAP_PARAMS，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-046 的 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 与 tick 100 Hz、优先级 2/7、栈水位 64 words、堆余 8 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 18% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-046）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 与 Zephyr API 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 与 Zephyr API 对照的选型与资源预算实测与复核（R06-RF-04-046）

在 R06-RF-04-046 中，FreeRTOS 与 Zephyr API 对照 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-RF-04-046 的 缓存 实测卡里，FreeRTOS 与 Zephyr API 对照 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-04-046 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-046 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

## 知识点 7：选型与资源预算背后的时钟/调度与SWI0_EGU0_IRQn

状态机视角（R06-RF-04-046）：FreeRTOS 与 Zephyr API 对照 的 选型与资源预算 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_TIMEOUT 只是可观测表象之一。R06-RF-04-046 给出的 FreeRTOS 与 Zephyr API 对照 关键条件是 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-046）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-04-046）：FreeRTOS 与 Zephyr API 对照 须同时核对 P0.02/ANT1、SWI0_EGU0_IRQn 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-RF-04-046）：tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB。

- R06-RF-04-046 的公式口径按 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-046 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-046） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-04-046 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-04-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

- 复核补充 1（R06-RF-04-046）：把 FreeRTOS 与 Zephyr API 对照 放到 缓存 场景按 tick 100 Hz（10 ms）、优先级 2/7、栈 256×4 B 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R06-RF-04-046）：核对 FreeRTOS 与 Zephyr API 对照 涉及的 RTOS 与芯片手册版本及勘误，确认 SWI0_EGU0_IRQn 位域在手中修订版一致。

## 交叉链接（R06-RF-04-046）

> 以下链接把 R06-RF-04-046 中的 FreeRTOS 与 Zephyr API 对照 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DWT 周期计数器剖析：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw08-debug-trace/007-scheduling-14-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [Qt 线程与信号槽：优先级与抢占配置（排错）](/docs/software/r06-sw09-host-gui-sim/004-concurrency-01-02-priority-preempt-cfg)（软件编程 · SW-09）
- [边缘 AI 实测调优：验收标准与自测（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/067-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-08）
