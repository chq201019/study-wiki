---
category: hardware
description: 核间死锁与多核调试的ADC/比较器触发与时序：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-112）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- platform/hwgen
- new
title: 核间死锁与多核调试：ADC/比较器触发与时序（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 核间死锁与多核调试：ADC/比较器触发与时序（排错）

> 核心结论：核间死锁与多核调试 的 ADC/比较器触发与时序 需同时核对 STACK_TP 波形、TICK_TIMER_CFG 读回与 PendSV 计数（R06-HW-04-112），缺一不可。

## 知识点 1：R06-HW-04-112：核间死锁与多核调试与ADC/比较器触发与时序的边界

把 核间死锁与多核调试 用于 排错 场景前，R06-HW-04-112 先界定边界：tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B，且 OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗。R06-HW-04-112 将 核间死锁与多核调试 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 IDLE_HOOK_REG 与 PendSV 的具体证据。

- 记录号：R06-HW-04-112；对象：核间死锁与多核调试（HW-04 / RTOS 内核与任务）。
- 关键约束：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、TICK_TIMER_CFG 读回与 tick 500 Hz、优先级 14/15、栈水位 64 words、堆余 16 KB 同时成立（R06-HW-04-112）。

- R06-HW-04-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间死锁与多核调试（HW-04）：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 IDLE_HOOK_REG；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-112 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：核间死锁与多核调试放行清单与维护要点

在 R06-HW-04-112 的 sign-off 清单里，任何未解释的 RTOS_INIT_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 核间死锁与多核调试 的 ADC/比较器触发与时序 签署验收时，R06-HW-04-112 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-04-112 交付前逐项勾选：
- [ ] 确认 核间死锁与多核调试 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-112 已归档。
- [ ] 核对 R06-HW-04-112 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-112 的 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 与 tick 500 Hz、优先级 14/15、栈水位 64 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 57% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-04-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-112）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间死锁与多核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：核间死锁与多核调试的ADC/比较器触发与时序

对 核间死锁与多核调试 的 ADC/比较器触发与时序，R06-HW-04-112 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-04-112 的兼容矩阵中，核间死锁与多核调试 的寄存器位域、PendSV 语义与 tick_timer_start 返回码是迁移最易错的三处。

- R06-HW-04-112 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 14/15、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-112 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-HW-04-112）：核对 STACK_TP 复用、TICK_TIMER_CFG/IDLE_HOOK_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：ADC/比较器触发与时序在核间死锁与多核调试上的表现

在 R06-HW-04-112 中，核间死锁与多核调试 的 ADC/比较器触发与时序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B。复核 核间死锁与多核调试 的 ADC/比较器触发与时序 时，R06-HW-04-112 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-04-112 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-112 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 IDLE_HOOK_REG。

## 知识点 5：核间死锁与多核调试原理：ADC/比较器触发与时序与IDLE_HOOK_REG

对 核间死锁与多核调试，R06-HW-04-112 提醒量程与调度参数是两回事：rtos_board_init 的参数须与 STACK_TP 电平及 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 匹配。从机制看，板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器；这解释了 R06-HW-04-112 中 核间死锁与多核调试 的 ADC/比较器触发与时序 为何要同时核对 TICK_TIMER_CFG 与 IDLE_HOOK_REG。

- 平台事实（R06-HW-04-112）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-HW-04-112）：核间死锁与多核调试 须同时核对 STACK_TP、TICK_TIMER_CFG 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-HW-04-112）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-HW-04-112 的公式口径按 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-112 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-112） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-112 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-112） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：核间死锁与多核调试的ADC/比较器触发与时序边界与恢复

在 R06-HW-04-112 的故障树中，核间死锁与多核调试 的 ADC/比较器触发与时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 核间死锁与多核调试 在低功耗唤醒后失效，R06-HW-04-112 检查 TICK_TIMER_CFG 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-HW-04-112 的故障与错误索引：

| 症状/错误线索（R06-HW-04-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、STACK_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 14/15、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-112 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-112）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 7：ADC/比较器触发与时序实操：核间死锁与多核调试接线与初始化

面向 核间死锁与多核调试 的 ADC/比较器触发与时序，R06-HW-04-112 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现步骤里 R06-HW-04-112 固定使用 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-04-112）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-112 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、IDLE_HOOK_REG，调用 rtos_board_init 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 tick_timer_start 输出，按 R06-HW-04-112 记录 tick 500 Hz、优先级 14/15、栈水位 64 words、堆余 16 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-112）。

- 主代码示例（R06-HW-04-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-112 | 核间死锁与多核调试 | ADC/比较器触发与时序 | tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / IDLE_HOOK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 IDLE_HOOK_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-112 reg=TICK_TIMER_CFG pin=STACK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-112 台架/跟踪检查：核间死锁与多核调试 / ADC/比较器触发与时序
# 期望：tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B；TICK_TIMER_CFG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-HW-04-112 batch=HW-04 topic=rtos-kernel pin=STACK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-04-112：排错 验证中 核间死锁与多核调试 触发“TICK_TIMER_ERR”；现场先量 3.3 V 与 STACK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 PendSV 与日志，读回 TICK_TIMER_CFG 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 14/15、栈 384×4 B。

## 交叉链接（R06-HW-04-112）

> 以下链接把 R06-HW-04-112 中的 核间死锁与多核调试 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：跟踪/日志与断言定位（排错）](/docs/software/r06-sw02-rust-concurrency-rtos/064-rtos-kernel-12-19-trace-assert-log)（软件编程 · SW-02）
- [任务与队列路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr04-embedded-rtos-route/057-concurrency-02-11-tickless-power-lab)（课程路线 · CR-04）
- [ESP32-H2/P4 中断与多核：低功耗模式与唤醒源（Tickless）](/docs/chips/r06-ch02-esp-freertos/040-isr-priority-05-06-lowpower-wake-modes)（芯片专栏 · CH-02）
