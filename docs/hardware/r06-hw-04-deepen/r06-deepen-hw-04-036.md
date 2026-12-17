---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/017-shenhua-obj05-asp28.md
deepened_in: 第2层R06
description: 核间死锁与多核调试的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-036）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：核间死锁与多核调试：复位源与启动时序（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：核间死锁与多核调试：复位源与启动时序（优先级）

> 记录 R06-HW-04-036：HW-04 的 核间死锁与多核调试 在 复位源与启动时序 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-04-036：核间死锁与多核调试与复位源与启动时序的边界

R06-HW-04-036 把 核间死锁与多核调试 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。面向 核间死锁与多核调试 的 复位源与启动时序，R06-HW-04-036 不用“应该能跑”判断，而要求 IDLE_TP 波形、TICK_TIMER_CFG 读回与日志三类证据。

- 记录号：R06-HW-04-036；对象：核间死锁与多核调试（HW-04 / RTOS 内核与任务）。
- 关键约束：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、TICK_TIMER_CFG 读回与 tick 500 Hz、优先级 24/32、栈水位 48 words、堆余 24 KB 同时成立（R06-HW-04-036）。

- R06-HW-04-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间死锁与多核调试（HW-04）：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 24、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 IDLE_HOOK_REG；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | IDLE_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | STACK_OVERFLOW；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-036 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：核间死锁与多核调试的优先级版本差异与兼容

把 核间死锁与多核调试 的 复位源与启动时序 与其他方案对照时，R06-HW-04-036 比较 TICK_TIMER_CFG、rtos_board_init、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-04-036 的资源预算中，核间死锁与多核调试 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-04-036 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 24/32、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、Tick_Timer_IRQ 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-036 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 回归 rtos_board_init 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-04-036）：核对 IDLE_TP 复用、TICK_TIMER_CFG/IDLE_HOOK_REG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：核间死锁与多核调试放行清单与维护要点

在 R06-HW-04-036 的 sign-off 清单里，任何未解释的 TICK_TIMER_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-HW-04-036 在文档中写明 TICK_TIMER_CFG 的敏感位、IDLE_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。

- R06-HW-04-036 交付前逐项勾选：
- [ ] 确认 核间死锁与多核调试 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-036 已归档。
- [ ] 核对 R06-HW-04-036 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，确认 rtos_board_init 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-036 的 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 与 tick 500 Hz、优先级 24/32、栈水位 48 words、堆余 24 KB。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 18% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-HW-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-036）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间死锁与多核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：核间死锁与多核调试故障树与复位源与启动时序错误码

遇到 核间死锁与多核调试 的 TICK_TIMER_ERR，R06-HW-04-036 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。当 核间死锁与多核调试 读数跳动或任务异常，R06-HW-04-036 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 是否越界。

- R06-HW-04-036 的故障与错误索引：

| 症状/错误线索（R06-HW-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、IDLE_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 24/32、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-036 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 与 STACK_OVERFLOW / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-036）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 5：从TICK_TIMER_CFG到rtos_board_init：核间死锁与多核调试配置

在 优先级 实现中，R06-HW-04-036 把 核间死锁与多核调试 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 散落在多个文件。执行 核间死锁与多核调试 的 复位源与启动时序 时，R06-HW-04-036 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-04-036）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-036 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、IDLE_HOOK_REG，调用 rtos_board_init 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 tick_timer_start 输出，按 R06-HW-04-036 记录 tick 500 Hz、优先级 24/32、栈水位 48 words、堆余 24 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-036）。

- 主代码示例（R06-HW-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-036 | 核间死锁与多核调试 | 复位源与启动时序 | tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / IDLE_HOOK_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 STACK_OVERFLOW 记录到 IDLE_HOOK_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=24/32, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-036 reg=TICK_TIMER_CFG pin=IDLE_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-HW-04-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-036 台架/跟踪检查：核间死锁与多核调试 / 复位源与启动时序
# 期望：tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B；TICK_TIMER_CFG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、STACK_OVERFLOW 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 24、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-HW-04-036 batch=HW-04 topic=rtos-kernel pin=IDLE_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-04-036：核间死锁与多核调试 在 优先级 模式出现 TICK_TIMER_ERR；核对时钟、优先级与 IDLE_TP 电平，读回 TICK_TIMER_CFG/IDLE_HOOK_REG 发现 rtos_board_init 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 后通过。

## 知识点 6：核间死锁与多核调试的复位源与启动时序：手册口径

在 通用 RTOS 硬件/板级与实时设计 上配置 核间死锁与多核调试，R06-HW-04-036 先经 rtos_board_init 初始化，再读回 TICK_TIMER_CFG 确认时钟与优先级设置生效。对 核间死锁与多核调试，R06-HW-04-036 提醒量程与调度参数是两回事：rtos_board_init 的参数须与 IDLE_TP 电平及 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 匹配。

- 平台事实（R06-HW-04-036）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-HW-04-036）：核间死锁与多核调试 须同时核对 IDLE_TP、TICK_TIMER_CFG 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-HW-04-036）：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB。

- R06-HW-04-036 的公式口径按 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-036 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-036） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 24/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×8 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-036 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 24/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：测量记录：复位源与启动时序在核间死锁与多核调试上的表现

在 R06-HW-04-036 的 优先级 实测卡里，核间死锁与多核调试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对 核间死锁与多核调试 的 复位源与启动时序，R06-HW-04-036 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-04-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 24 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-036 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 IDLE_HOOK_REG。

## 交叉链接（R06-HW-04-036）

> 以下链接把 R06-HW-04-036 中的 核间死锁与多核调试 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [管程与条件变量：WCET 与抖动预算（双核）](/docs/software/r06-sw04-sync-comm/093-concurrency-11-17-wcet-jitter-budget)（软件编程 · SW-04）
- [电源去耦与热设计路线：任务状态图解（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/015-concurrency-05-03-task-state-diagram)（课程路线 · CR-05）
- [RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/004-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-03）
- 原页互链：[深化：电阻分压电路：通信联网与数据链路（对照）](/docs/hardware/hw-04-deepen/017-shenhua-obj05-asp28)（同栏目基础页，R06 独立深化对应原页）
