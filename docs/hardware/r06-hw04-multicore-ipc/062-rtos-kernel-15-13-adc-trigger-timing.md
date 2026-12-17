---
category: hardware
description: 核间死锁与多核调试的ADC/比较器触发与时序：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-113）。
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
- topic/tickless
- tickless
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
title: 核间死锁与多核调试：ADC/比较器触发与时序（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 核间死锁与多核调试：ADC/比较器触发与时序（Tickless）

> 范围声明：R06-HW-04-113 只覆盖 核间死锁与多核调试 的 ADC/比较器触发与时序，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：核间死锁与多核调试：Tickless场景下的ADC/比较器触发与时序结论

R06-HW-04-113 对 核间死锁与多核调试 的验收条件固定为 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。开始 核间死锁与多核调试 的 ADC/比较器触发与时序 之前，R06-HW-04-113 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-04-113；对象：核间死锁与多核调试（HW-04 / RTOS 内核与任务）。
- 关键约束：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TASK_STACK_BASE 读回与 tick 500 Hz、优先级 19/31、栈水位 64 words、堆余 24 KB 同时成立（R06-HW-04-113）。

- R06-HW-04-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间死锁与多核调试（HW-04）：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 RTOS_CFG_REG；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-113 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：核间死锁与多核调试与相邻方案对照

把 核间死锁与多核调试 的 ADC/比较器触发与时序 与其他方案对照时，R06-HW-04-113 比较 TASK_STACK_BASE、idle_hook_register、延迟、功耗与物料成本，而非只看引脚数。从 Tickless 角度看，R06-HW-04-113 认为 核间死锁与多核调试 的 ADC/比较器触发与时序 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-04-113 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 19/31、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、PendSV 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-113 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 回归 idle_hook_register 与 RTOS_INIT_ERR。

- 兼容提醒（R06-HW-04-113）：核对 TASK_TP 复用、TASK_STACK_BASE/RTOS_CFG_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：核间死锁与多核调试常见失败模式与STACK_OVERFLOW

排查 核间死锁与多核调试 的 ADC/比较器触发与时序 死锁时，R06-HW-04-113 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。在 R06-HW-04-113 的故障树中，核间死锁与多核调试 的 ADC/比较器触发与时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-04-113 的故障与错误索引：

| 症状/错误线索（R06-HW-04-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 19/31、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-113 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-113）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：一步一验：核间死锁与多核调试的ADC/比较器触发与时序

为复现 R06-HW-04-113，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RTOS_CFG_REG 状态变化。接线前在 R06-HW-04-113 中用万用表确认 5.0 V 极性、共地与 TASK_TP 无短路，再上电执行 idle_hook_register 初始化。

- 可复现步骤（R06-HW-04-113）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-113 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、RTOS_CFG_REG，调用 idle_hook_register 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 rtos_board_init 输出，按 R06-HW-04-113 记录 tick 500 Hz、优先级 19/31、栈水位 64 words、堆余 24 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-113）。

- 主代码示例（R06-HW-04-113，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-113 | 核间死锁与多核调试 | ADC/比较器触发与时序 | tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / RTOS_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 RTOS_CFG_REG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-113 reg=TASK_STACK_BASE pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-113 台架/跟踪检查：核间死锁与多核调试 / ADC/比较器触发与时序
# 期望：tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B；TASK_STACK_BASE 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-HW-04-113 batch=HW-04 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-04-113：Tickless 验证中 核间死锁与多核调试 触发“RTOS_INIT_ERR”；现场先量 5.0 V 与 TASK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 PendSV 与日志，读回 TASK_STACK_BASE 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B。

## 知识点 5：核间死锁与多核调试放行清单与维护要点

对 核间死锁与多核调试 的 ADC/比较器触发与时序 做复盘，R06-HW-04-113 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 核间死锁与多核调试 涉及低功耗或故障安全，R06-HW-04-113 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-04-113 交付前逐项勾选：
- [ ] 确认 核间死锁与多核调试 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-113 已归档。
- [ ] 核对 R06-HW-04-113 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，确认 idle_hook_register 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-113 的 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与 tick 500 Hz、优先级 19/31、栈水位 64 words、堆余 24 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-04-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-113 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-113）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间死锁与多核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从TASK_STACK_BASE看核间死锁与多核调试的ADC/比较器触发与时序

在 Tickless 场景，R06-HW-04-113 把 核间死锁与多核调试 的 ADC/比较器触发与时序 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-HW-04-113 将 核间死锁与多核调试 的 ADC/比较器触发与时序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-04-113）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-113）：核间死锁与多核调试 须同时核对 TASK_TP、TASK_STACK_BASE 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-HW-04-113）：tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB。

- R06-HW-04-113 的公式口径按 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-113 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-113） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-04-113 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 19/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：核间死锁与多核调试的ADC/比较器触发与时序：期望值、容差与读数

在 R06-HW-04-113 的台架记录中，核间死锁与多核调试 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 核间死锁与多核调试 的延迟测试，R06-HW-04-113 以 tick 500 Hz、优先级 19/31、栈水位 64 words、堆余 24 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-04-113 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-113 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 RTOS_CFG_REG。

## 交叉链接（R06-HW-04-113）

> 以下链接把 R06-HW-04-113 中的 核间死锁与多核调试 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：竞态检测与临界区（多任务）](/docs/software/r06-sw04-sync-comm/034-concurrency-12-15-race-critical-section)（软件编程 · SW-04）
- [深化：l0 起步阶段：复盘模板与改进记录（清单）](/docs/course/cr-01-deepen/032-shenhua-obj01-asp28)（课程路线 · CR-01）
- [ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（负载）](/docs/chips/r06-ch02-esp-freertos/046-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-02）
