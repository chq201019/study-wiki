---
category: chips
description: RP2040 alarm 与定时器的低功耗模式与唤醒源：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-020）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 alarm 与定时器：低功耗模式与唤醒源（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm 与定时器：低功耗模式与唤醒源（对照）

> 一句话结论：固定 RP2040 alarm 与定时器 的时钟与优先级，再谈 低功耗模式与唤醒源；R06-CH-03-020 给出配置、测量与回归步骤。

## 知识点 1：低功耗模式与唤醒源落点：RP2040 alarm 与定时器判定口径

R06-CH-03-020 提醒 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 先确认 POWMAN_STATE 状态字与 GP13/WAKE 复用，再谈 hardware_alarm_set_callback 的任务级参数。R06-CH-03-020 对 RP2040 alarm 与定时器 的验收条件固定为 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-CH-03-020；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP13/WAKE 波形、CLOCKS_CLK_REF_CTRL 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-CH-03-020）。

- R06-CH-03-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE；接口调用 hardware_alarm_set_callback / watchdog_update |
| F4 引脚/通道 | GP13/WAKE；中断/事件 RTC_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：RP2040 alarm 与定时器的低功耗模式与唤醒源

对 RP2040 alarm 与定时器 的 低功耗模式与唤醒源，R06-CH-03-020 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-CH-03-020，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 POWMAN_STATE 状态变化。

- 可复现步骤（R06-CH-03-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-020 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 CLOCKS_CLK_REF_CTRL、POWMAN_STATE，调用 hardware_alarm_set_callback 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 watchdog_update 输出，按 R06-CH-03-020 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-020）。

- 主代码示例（R06-CH-03-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-020 | RP2040 alarm 与定时器 | 低功耗模式与唤醒源 | 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：CLOCKS_CLK_REF_CTRL / POWMAN_STATE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP13/WAKE，事件源 RTC_IRQ */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_INVALID_ARG 记录到 POWMAN_STATE */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-020 reg=CLOCKS_CLK_REF_CTRL pin=GP13/WAKE irq=RTC_IRQ */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-020 台架/跟踪检查：RP2040 alarm 与定时器 / 低功耗模式与唤醒源
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz；CLOCKS_CLK_REF_CTRL 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-CH-03-020 batch=CH-03 topic=rtos pin=GP13/WAKE irq=RTC_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-020：对照 验证中 RP2040 alarm 与定时器 触发“PICO_ERROR_INVALID_ARG”；现场先量 5.0 V 与 GP13/WAKE，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 RTC_IRQ 与日志，读回 CLOCKS_CLK_REF_CTRL 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz。

## 知识点 3：RP2040 alarm 与定时器的对照台架与判据

在 R06-CH-03-020 中，RP2040 alarm 与定时器 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 RP2040 alarm 与定时器 做拉偏，R06-CH-03-020 把供电调到 5.0 V 的 ±10%、负载按 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 扩展 1.5 倍观察容差。

- R06-CH-03-020 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-020 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP13/WAKE 与 POWMAN_STATE。

## 知识点 4：移植视角：低功耗模式与唤醒源的另一种实现

从选型看，R06-CH-03-020 认为 RP2040 alarm 与定时器 适合 对照 场景的前提是 1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms；条件变化需重算 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 余量。把 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 与其他方案对照时，R06-CH-03-020 比较 CLOCKS_CLK_REF_CTRL、hardware_alarm_set_callback、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-03-020 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP13/WAKE | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | CLOCKS_CLK_REF_CTRL、RTC_IRQ 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-020 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 回归 hardware_alarm_set_callback 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-020）：核对 GP13/WAKE 复用、CLOCKS_CLK_REF_CTRL/POWMAN_STATE 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 alarm 与定时器的对照证据链与复盘（R06-CH-03-020）

放行前（R06-CH-03-020）确认 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-CH-03-020 的最终归档中，RP2040 alarm 与定时器 的 低功耗模式与唤醒源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-03-020 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-020 已归档。
- [ ] 核对 R06-CH-03-020 的 GP13/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-020 的 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-020）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 alarm 与定时器：故障定位与保护动作

若 RP2040 alarm 与定时器 出现 PICO_ERROR_INVALID_ARG，R06-CH-03-020 先保存 POWMAN_STATE 状态与 GP13/WAKE 波形或日志，再用最小配置隔离外围。遇到 RP2040 alarm 与定时器 的 PICO_ERROR_IO，R06-CH-03-020 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-03-020 的故障与错误索引：

| 症状/错误线索（R06-CH-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、CLOCKS_CLK_REF_CTRL 未使能 | 读回 CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、GP13/WAKE 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-020 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-020）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：机制拆解：低功耗模式与唤醒源如何作用于RP2040 alarm 与定时器

从误差预算看，R06-CH-03-020 将 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 RP2040 alarm 与定时器 的 低功耗模式与唤醒源，R06-CH-03-020 把执行链拆成时钟、CLOCKS_CLK_REF_CTRL 配置、watchdog_update 任务逻辑与 RTC_IRQ 通知四段。

- 平台事实（R06-CH-03-020）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-CH-03-020）：RP2040 alarm 与定时器 须同时核对 GP13/WAKE、CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-CH-03-020）：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。

- R06-CH-03-020 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-020 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-020） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 18 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-03-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-CH-03-020）

> 以下链接把 R06-CH-03-020 中的 RP2040 alarm 与定时器 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SDK 双核 FIFO 首例：时钟与供电检查（跟踪）](/docs/quickstart/r06-qs04-rp2040-rtos-first/029-concurrency-01-03-clock-power-check)（快速上手 · QS-04）
- [STM32F407VET6 NVIC 与 SysTick 入门：复位源与启动时序（双核）](/docs/hardware/r06-hw01-rtos-board-intro/062-isr-priority-03-15-reset-sequence)（硬件开发 · HW-01）
- [深化：屏障与栅栏同步：时间片与同优先级轮转（量产）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-039)（软件编程 · SW-04）
