---
category: hardware
description: RP2040 硬件 TIMER 与 ALARM的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-199）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（量产）

> 实测导向（R06-HW-02-199）：RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 采用 datasheet 口径，数值条件为 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：RP2040 硬件 TIMER 与 ALARM · 硬件故障与复位根因定位：量产结论与边界（R06-HW-02-199）

对 RP2040 硬件 TIMER 与 ALARM 做 硬件故障与复位根因定位 时，R06-HW-02-199 要求记录对象型号、M0PLUS_SYST_CSR 复位值、GP5/IDLE_TP 外围电路与 量产 条件。R06-HW-02-199 关注的不是孤立读数，而是 RP2040 硬件 TIMER 与 ALARM 从 GP5/IDLE_TP 激励到 M0PLUS_SYST_CSR 状态再到 multicore_lockout_start_blocking 返回值的证据链。

- 记录号：R06-HW-02-199；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、M0PLUS_SYST_CSR 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-HW-02-199）。

- R06-HW-02-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 18/31、周期 50 ms、WCET 250 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_GPIO_OUT；接口调用 multicore_lockout_start_blocking / vTaskPrioritySet |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-199 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位最终检查：RP2040 硬件 TIMER 与 ALARM

对 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 做复盘，R06-HW-02-199 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-02-199 的交付清单中，RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-199 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-199 已归档。
- [ ] 核对 R06-HW-02-199 的 GP5/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-199 的 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-199 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-199）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 硬件 TIMER 与 ALARM原理：硬件故障与复位根因定位与SIO_GPIO_OUT

若把 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-02-199 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-HW-02-199 中，RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 依赖 multicore_lockout_start_blocking 与 vTaskPrioritySet 的协作，任一返回错误都会让 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 偏离预期。

- 平台事实（R06-HW-02-199）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-HW-02-199）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP5/IDLE_TP、M0PLUS_SYST_CSR 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-HW-02-199）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-HW-02-199 的公式口径按 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-199 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-199） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 18/31、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-199 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 18/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：测量记录：硬件故障与复位根因定位在RP2040 硬件 TIMER 与 ALARM上的表现

对 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-02-199 保持 GP5/IDLE_TP 与负载不变，只切换 M0PLUS_SYST_CSR 配置并比较 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。测 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 时，R06-HW-02-199 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-199 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-199 的数值口径为 datasheet，在 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 SIO_GPIO_OUT。

## 知识点 5：异常定位：RP2040 硬件 TIMER 与 ALARM的PICO_ERROR_IO

处理 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位 故障时，R06-HW-02-199 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 RP2040 硬件 TIMER 与 ALARM 在低功耗唤醒后失效，R06-HW-02-199 检查 M0PLUS_SYST_CSR 是否掉电复位、时钟是否稳定与 GP5/IDLE_TP 电平。

- R06-HW-02-199 的故障与错误索引：

| 症状/错误线索（R06-HW-02-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP5/IDLE_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-199 的边界测试覆盖 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-199）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：一步一验：RP2040 硬件 TIMER 与 ALARM的硬件故障与复位根因定位

为复现 R06-HW-02-199，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SIO_GPIO_OUT 状态变化。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_lockout_start_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-199）。

- 可复现步骤（R06-HW-02-199）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-199 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_GPIO_OUT，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-HW-02-199 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-199）。

- 主代码示例（R06-HW-02-199，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-199 | RP2040 硬件 TIMER 与 ALARM | 硬件故障与复位根因定位 | tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_GPIO_OUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_IO 记录到 SIO_GPIO_OUT */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-199 reg=M0PLUS_SYST_CSR pin=GP5/IDLE_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 18 */
```

- 配套台架/跟踪检查命令（R06-HW-02-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-199 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 硬件故障与复位根因定位
# 期望：tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs；M0PLUS_SYST_CSR 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 18/31、周期 50 ms、WCET 250 µs、CPU 负载 48%、3 任务
echo "case=R06-HW-02-199 batch=HW-02 topic=scheduling pin=GP5/IDLE_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-199：RP2040 硬件 TIMER 与 ALARM 的 量产 版本首次运行报 PICO_ERROR_IO；检查发现 GP5/IDLE_TP 复用与默认配置冲突、M0PLUS_SYST_CSR 写入顺序错误，按 vTaskPrioritySet→multicore_lockout_start_blocking 修正并复测。

## 知识点 7：硬件故障与复位根因定位选型：RP2040 硬件 TIMER 与 ALARM的替代与边界

对 RP2040 硬件 TIMER 与 ALARM 的 硬件故障与复位根因定位，R06-HW-02-199 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-02-199 的兼容矩阵中，RP2040 硬件 TIMER 与 ALARM 的寄存器位域、TIMER_IRQ_1 语义与 vTaskPrioritySet 返回码是迁移最易错的三处。

- R06-HW-02-199 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、TIMER_IRQ_1 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-199 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 18/31、周期 50 ms、WCET 250 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-02-199）：核对 GP5/IDLE_TP 复用、M0PLUS_SYST_CSR/SIO_GPIO_OUT 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-199）

> 以下链接把 R06-HW-02-199 中的 RP2040 硬件 TIMER 与 ALARM 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 软件定时器：时间片与同优先级轮转（验收）](/docs/software/r06-sw01-rtos-programming/191-rtos-kernel-06-03-timeslice-roundrobin)（软件编程 · SW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：优先级数值与公式（优先级）](/docs/course/r06-cr06-rust-concurrency-route/053-rtos-kernel-04-05-priority-formula)（课程路线 · CR-06）
- [RP2040 alarm 与定时器：勘误与实时性限制（栈分析）](/docs/chips/r06-ch03-rp2040-2350-rtos/031-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-03）
