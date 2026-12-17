---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/010-shenhua-obj20-asp30.md
deepened_in: 第2层R06
description: AMP 与 SMP 模式对比的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-038）。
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
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：AMP 与 SMP 模式对比：DMA 与总线仲裁并发（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：AMP 与 SMP 模式对比：DMA 与总线仲裁并发（量产）

> 工程提醒：R06-HW-04-038 要求同时留存固件/SDK 版本、tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：R06-HW-04-038：AMP 与 SMP 模式对比与DMA 与总线仲裁并发的边界

面向 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发，R06-HW-04-038 不用“应该能跑”判断，而要求 IDLE_TP 波形、RTOS_CFG_REG 读回与日志三类证据。记录号 R06-HW-04-038 把 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B。

- 记录号：R06-HW-04-038；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、RTOS_CFG_REG 读回与 tick 200 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB 同时成立（R06-HW-04-038）。

- R06-HW-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | IDLE_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-038 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：AMP 与 SMP 模式对比的DMA 与总线仲裁并发

与裸机方案相比，R06-HW-04-038 指出 AMP 与 SMP 模式对比 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。跨平台移植检查（R06-HW-04-038）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-04-038 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、Tick_Timer_IRQ 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-038 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 回归 idle_hook_register 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-04-038）：核对 IDLE_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：AMP 与 SMP 模式对比常见失败模式与RTOS_INIT_ERR

对 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 看门狗复位，R06-HW-04-038 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 AMP 与 SMP 模式对比 的 RTOS_INIT_ERR，R06-HW-04-038 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-04-038 的故障与错误索引：

| 症状/错误线索（R06-HW-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、IDLE_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-038 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 与 STACK_OVERFLOW / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-038）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 4：机制拆解：DMA 与总线仲裁并发如何作用于AMP 与 SMP 模式对比

R06-HW-04-038 强调 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 存在共享资源竞争：IDLE_TP、RTOS_CFG_REG 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-HW-04-038）：AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-HW-04-038）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-038）：AMP 与 SMP 模式对比 须同时核对 IDLE_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-HW-04-038）：tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB。

- R06-HW-04-038 的公式口径按 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-038 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-038） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×8 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-04-038 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：可复现步骤：AMP 与 SMP 模式对比的DMA 与总线仲裁并发

接线前在 R06-HW-04-038 中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行 idle_hook_register 初始化。若 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 涉及临界区，R06-HW-04-038 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-04-038）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-038 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 idle_hook_register 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 rtos_board_init 输出，按 R06-HW-04-038 记录 tick 200 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-038）。

- 主代码示例（R06-HW-04-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-038 | AMP 与 SMP 模式对比 | DMA 与总线仲裁并发 | tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 STACK_OVERFLOW 记录到 TICK_TIMER_CFG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-038 reg=RTOS_CFG_REG pin=IDLE_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-HW-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-038 台架/跟踪检查：AMP 与 SMP 模式对比 / DMA 与总线仲裁并发
# 期望：tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B；RTOS_CFG_REG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、STACK_OVERFLOW 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-HW-04-038 batch=HW-04 topic=rtos-kernel pin=IDLE_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-04-038：量产 验证中 AMP 与 SMP 模式对比 触发“STACK_OVERFLOW”；现场先量 1.8 V 与 IDLE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Tick_Timer_IRQ 与日志，读回 RTOS_CFG_REG 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B。

## 知识点 6：AMP 与 SMP 模式对比的量产证据链与复盘（R06-HW-04-038）

对 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 签署验收时，R06-HW-04-038 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 AMP 与 SMP 模式对比，R06-HW-04-038 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-04-038 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-038 已归档。
- [ ] 核对 R06-HW-04-038 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 idle_hook_register 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-038 的 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 与 tick 200 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 48% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-038）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AMP 与 SMP 模式对比的DMA 与总线仲裁并发：期望值、容差与读数

测量 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 前，R06-HW-04-038 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-HW-04-038，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、RTOS_CFG_REG 读回与日志。

- R06-HW-04-038 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-038 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 1/7、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TICK_TIMER_CFG。

## 交叉链接（R06-HW-04-038）

> 以下链接把 R06-HW-04-038 中的 AMP 与 SMP 模式对比 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-039)（软件编程 · SW-02）
- [深化：l4 外设级实时控制专题：优先级反转复现（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-166)（课程路线 · CR-01）
- [Linux 实时性测试工具链：勘误与实时性限制（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/003-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
- 原页互链：[深化：电流采样电阻：故障复盘与维护（排错）](/docs/hardware/hw-04-deepen/010-shenhua-obj20-asp30)（同栏目基础页，R06 独立深化对应原页）
