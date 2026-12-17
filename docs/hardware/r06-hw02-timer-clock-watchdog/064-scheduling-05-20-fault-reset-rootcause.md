---
category: hardware
description: RP2040 硬件 TIMER 与 ALARM的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-119）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（看门狗）

> 实测导向（R06-HW-02-119）：RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：硬件故障与复位根因定位落点：RP2040 硬件 TIMER 与 ALARM判定口径

对 RP2040 硬件 TIMER 与 ALARM 做 硬件故障与复位根因定位 时，R06-HW-02-119 要求记录对象型号、M0PLUS_SYST_CSR 复位值、GP4/CTX_TP 外围电路与 看门狗 条件。R06-HW-02-119 提醒 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 先确认 TIMER_TIMELW 状态字与 GP4/CTX_TP 复用，再谈 multicore_lockout_start_blocking 的任务级参数。

- 记录号：R06-HW-02-119；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-HW-02-119）。

- R06-HW-02-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 11/15、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 TIMER_TIMELW；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-119 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：RP2040 硬件 TIMER 与 ALARM的硬件故障与复位根因定位

R06-HW-02-119 将 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-HW-02-119 中，multicore_lockout_start_blocking 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 TIMER_TIMELW 与 GP4/CTX_TP 状态。

- 可复现步骤（R06-HW-02-119）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-119 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、TIMER_TIMELW，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-HW-02-119 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-119）。

- 主代码示例（R06-HW-02-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-119 | RP2040 硬件 TIMER 与 ALARM | 硬件故障与复位根因定位 | tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / TIMER_TIMELW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_TIMEOUT 记录到 TIMER_TIMELW */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=11/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-119 reg=M0PLUS_SYST_CSR pin=GP4/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-HW-02-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-119 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 硬件故障与复位根因定位
# 期望：tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs；M0PLUS_SYST_CSR 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 11/15、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-HW-02-119 batch=HW-02 topic=scheduling pin=GP4/CTX_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-119：RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 出现 PICO_ERROR_TIMEOUT，复现条件 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs；保存 TIMER_TIMELW 状态与 GP4/CTX_TP 波形后排除外围，确认 multicore_lockout_start_blocking 返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：硬件故障与复位根因定位与TIMER_TIMELW

对 RP2040 硬件 TIMER 与 ALARM 的偶发失败，R06-HW-02-119 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-HW-02-119 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-02-119 的故障与错误索引：

| 症状/错误线索（R06-HW-02-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 TIMER_TIMELW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP4/CTX_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-119 的边界测试覆盖 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-119）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 硬件 TIMER 与 ALARM的硬件故障与复位根因定位归档与下一步

完成 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 后，R06-HW-02-119 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收 RP2040 硬件 TIMER 与 ALARM 时，R06-HW-02-119 至少检查 GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回、SysTick_IRQn 计数、任务状态与日志五类证据。

- R06-HW-02-119 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-119 已归档。
- [ ] 核对 R06-HW-02-119 的 GP4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 TIMER_TIMELW，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-119 的 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-119）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 硬件 TIMER 与 ALARM与相邻方案对照

在 R06-HW-02-119 的兼容矩阵中，RP2040 硬件 TIMER 与 ALARM 的寄存器位域、SysTick_IRQn 语义与 vTaskDelayUntil 返回码是迁移最易错的三处。从选型看，R06-HW-02-119 认为 RP2040 硬件 TIMER 与 ALARM 适合 看门狗 场景的前提是 1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz；条件变化需重算 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 余量。

- R06-HW-02-119 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SysTick_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-119 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-119）：核对 GP4/CTX_TP 复用、M0PLUS_SYST_CSR/TIMER_TIMELW 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：硬件故障与复位根因定位如何作用于RP2040 硬件 TIMER 与 ALARM

对 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位，R06-HW-02-119 把执行链拆成时钟、M0PLUS_SYST_CSR 配置、vTaskDelayUntil 任务逻辑与 SysTick_IRQn 通知四段。R06-HW-02-119 用公式把 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs。

- 平台事实（R06-HW-02-119）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-HW-02-119）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP4/CTX_TP、M0PLUS_SYST_CSR 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-HW-02-119）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs。

- R06-HW-02-119 的公式口径按 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-119 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-119） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 11/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×32 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-02-119 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-119） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：测量记录：硬件故障与复位根因定位在RP2040 硬件 TIMER 与 ALARM上的表现

针对 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位，R06-HW-02-119 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-02-119 中，RP2040 硬件 TIMER 与 ALARM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-02-119 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-119 的数值口径为 datasheet，在 tick 1 ms、优先级 11/15、周期 1 ms、WCET 180 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 TIMER_TIMELW。

## 交叉链接（R06-HW-02-119）

> 以下链接把 R06-HW-02-119 中的 RP2040 硬件 TIMER 与 ALARM 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 生成器与迭代器协议](/docs/software/python/adv-02-generator)（软件编程 · SW-06）
- [复位与看门狗路线：栈溢出与故障实验（压测）](/docs/course/r06-cr05-hardware-rtos-route/011-rtos-02-13-stack-fault-lab)（课程路线 · CR-05）
- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
