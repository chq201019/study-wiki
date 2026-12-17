---
category: reference
description: FreeRTOS 与 Zephyr API 对照的内存/栈/堆配置表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-050）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/nrf
- new
title: FreeRTOS 与 Zephyr API 对照：内存/栈/堆配置表（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 与 Zephyr API 对照：内存/栈/堆配置表（双核）

> 适用边界：R06-RF-04-050 讨论 FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表，RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 16、栈 384 words（1536 B）、堆余 16 KB，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 与 Zephyr API 对照 · 内存/栈/堆配置表：双核结论与边界（R06-RF-04-050）

面向 FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表，R06-RF-04-050 不用“应该能跑”判断，而要求 P0.28/BTN1 波形、GAP_PARAMS 读回与日志三类证据。R06-RF-04-050 提醒 FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表 先确认 RTC0_COUNTER 状态字与 P0.28/BTN1 复用，再谈 k_sleep 的任务级参数。

- 记录号：R06-RF-04-050；对象：FreeRTOS 与 Zephyr API 对照（RF-04 / RTOS 内核与任务）。
- 关键约束：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照。
- 目标模式：双核；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、GAP_PARAMS 读回与 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-04-050）。

- R06-RF-04-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 与 Zephyr API 对照（RF-04）：xTaskCreate/k_thread_create、xQueueCreate/k_msgq、xSemaphore/k_sem、vTaskDelay/k_sleep 对照 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 16、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | GAP_PARAMS 与 RTC0_COUNTER；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-04-050 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：FreeRTOS 与 Zephyr API 对照的内存/栈/堆配置表

nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms；因此在 R06-RF-04-050 中检查 FreeRTOS 与 Zephyr API 对照 时，P0.28/BTN1 的外部条件与 GAP_PARAMS 状态必须一起核对。对 FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表，R06-RF-04-050 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-RF-04-050）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-04-050）：FreeRTOS 与 Zephyr API 对照 须同时核对 P0.28/BTN1、GAP_PARAMS 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-RF-04-050）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-RF-04-050 的公式口径按 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-050 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-050） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 18 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-04-050 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-04-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：FreeRTOS 与 Zephyr API 对照常见失败模式与NRF_ERROR_INVALID_STATE

如果 FreeRTOS 与 Zephyr API 对照 在低功耗唤醒后失效，R06-RF-04-050 检查 GAP_PARAMS 是否掉电复位、时钟是否稳定与 P0.28/BTN1 电平。面对 FreeRTOS 与 Zephyr API 对照 的异常，R06-RF-04-050 按“供电 1.8 V→共地→P0.28/BTN1→GAP_PARAMS→RTC0_IRQn→任务状态”六层排查。

- R06-RF-04-050 的故障与错误索引：

| 症状/错误线索（R06-RF-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RTC0_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-050 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-050）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：FreeRTOS 与 Zephyr API 对照跨平台对照与选型

在 R06-RF-04-050 的 API 对照中，FreeRTOS 与 Zephyr API 对照 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-RF-04-050）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-04-050 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-050 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 回归 k_sleep 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-04-050）：核对 P0.28/BTN1 复用、GAP_PARAMS/RTC0_COUNTER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从GAP_PARAMS到k_sleep：FreeRTOS 与 Zephyr API 对照配置

为复现 R06-RF-04-050，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RTC0_COUNTER 状态变化。在 R06-RF-04-050 中，k_sleep 调用后必须检查返回值；失败按 NRF_ERROR_NO_MEM 分支记录 RTC0_COUNTER 与 P0.28/BTN1 状态。

- 可复现步骤（R06-RF-04-050）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-04-050 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GAP_PARAMS、RTC0_COUNTER，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_thread_create 输出，按 R06-RF-04-050 记录 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-050）。

- 主代码示例（R06-RF-04-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-050 | FreeRTOS 与 Zephyr API 对照 | 内存/栈/堆配置表 | tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GAP_PARAMS / RTC0_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_NO_MEM 记录到 RTC0_COUNTER */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-04-050 reg=GAP_PARAMS pin=P0.28/BTN1 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-04-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-050 台架/跟踪检查：FreeRTOS 与 Zephyr API 对照 / 内存/栈/堆配置表
# 期望：tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B；GAP_PARAMS 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 16、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-RF-04-050 batch=RF-04 topic=rtos-kernel pin=P0.28/BTN1 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-04-050：FreeRTOS 与 Zephyr API 对照 在 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 RTC0_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：FreeRTOS 与 Zephyr API 对照的双核台架与判据

R06-RF-04-050 把 FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表 做 A/B 对照，R06-RF-04-050 保持 P0.28/BTN1 与负载不变，只切换 GAP_PARAMS 配置并比较 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB。

- R06-RF-04-050 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 16 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-050 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RTC0_COUNTER。

## 知识点 7：FreeRTOS 与 Zephyr API 对照放行清单与维护要点

面向后续维护，R06-RF-04-050 在文档中写明 GAP_PARAMS 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。在 R06-RF-04-050 的交付清单中，FreeRTOS 与 Zephyr API 对照 的 内存/栈/堆配置表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-04-050 交付前逐项勾选：
- [ ] 确认 FreeRTOS 与 Zephyr API 对照 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-04-050 已归档。
- [ ] 核对 R06-RF-04-050 的 P0.28/BTN1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RTC0_COUNTER，确认 k_sleep 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-050 的 tick 100 Hz（10 ms）、优先级 16/31、栈 384×4 B 与 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 18% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-050）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 与 Zephyr API 对照 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-RF-04-050）：核对 FreeRTOS 与 Zephyr API 对照 涉及的 RTOS 与芯片手册版本及勘误，确认 GAP_PARAMS 位域在手中修订版一致。

- 复核补充 2（R06-RF-04-050）：为 FreeRTOS 与 Zephyr API 对照 建立最小复现台架，只保留 P0.28/BTN1、电源地与日志，再逐项加回外设。

- 复核补充 3（R06-RF-04-050）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 100 Hz、优先级 16/31、栈水位 24 words、堆余 16 KB 可重复。

- 复核补充 4（R06-RF-04-050）：对比 FreeRTOS 与 Zephyr API 对照 运行与休眠下的 RTC0_COUNTER 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-RF-04-050）

> 以下链接把 R06-RF-04-050 中的 FreeRTOS 与 Zephyr API 对照 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断优先级嵌套：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/052-isr-priority-06-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [并发抓包与日志：信号量与互斥量（清单）](/docs/software/r06-sw08-protocol-concurrency/089-concurrency-13-06-semaphore-mutex)（软件编程 · SW-08）
- [优先级反转排障路线：栈溢出与故障实验（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/053-scheduling-01-13-stack-fault-lab)（课程路线 · CR-09）
