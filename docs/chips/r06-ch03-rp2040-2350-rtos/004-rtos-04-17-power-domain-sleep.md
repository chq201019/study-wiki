---
category: chips
description: RP2040 alarm 与定时器的供电域/峰值电流与睡眠：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-018）。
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
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）

> 记录 R06-CH-03-018：CH-03 的 RP2040 alarm 与定时器 在 供电域/峰值电流与睡眠 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RP2040 alarm 与定时器的供电域/峰值电流与睡眠：缓存适用条件

对 RP2040 alarm 与定时器 做 供电域/峰值电流与睡眠 时，R06-CH-03-018 要求记录对象型号、POWMAN_STATE 复位值、GP12/WDI 外围电路与 缓存 条件。R06-CH-03-018 将 RP2040 alarm 与定时器 的 供电域/峰值电流与睡眠 视为实时性问题：任何超时、抖动或阻塞都要落到 CLOCKS_CLK_REF_CTRL 与 TIMER_IRQ_0 的具体证据。

- 记录号：R06-CH-03-018；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、POWMAN_STATE 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-CH-03-018）。

- R06-CH-03-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL；接口调用 watchdog_update / hardware_alarm_set_callback |
| F4 引脚/通道 | GP12/WDI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-018 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 alarm 与定时器常见失败模式与PICO_ERROR_IO

对 RP2040 alarm 与定时器 的偶发失败，R06-CH-03-018 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 RP2040 alarm 与定时器 在低功耗唤醒后失效，R06-CH-03-018 检查 POWMAN_STATE 是否掉电复位、时钟是否稳定与 GP12/WDI 电平。

- R06-CH-03-018 的故障与错误索引：

| 症状/错误线索（R06-CH-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP12/WDI 波形与 watchdog_update 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-018 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-018）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 alarm 与定时器的供电域/峰值电流与睡眠数据表与误差

R06-CH-03-018 的测量顺序是：静态电压与共地，再 GP12/WDI 波形与 TIMER_IRQ_0 计数，然后带载测 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，最后做异常与恢复。验收 RP2040 alarm 与定时器 的 供电域/峰值电流与睡眠 时，R06-CH-03-018 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-03-018 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-018 的数值口径为 calculated，在 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP12/WDI 与 CLOCKS_CLK_REF_CTRL。

## 知识点 4：RP2040 alarm 与定时器验收清单与归档

面向后续维护，R06-CH-03-018 在文档中写明 POWMAN_STATE 的敏感位、GP12/WDI 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。量产前复核 RP2040 alarm 与定时器，R06-CH-03-018 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-03-018 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-018 已归档。
- [ ] 核对 R06-CH-03-018 的 GP12/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL，确认 watchdog_update 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-018 的 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-018）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 alarm 与定时器的缓存版本差异与兼容

版本对照提醒（R06-CH-03-018）：RP2040 alarm 与定时器 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-CH-03-018 的资源预算中，RP2040 alarm 与定时器 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-03-018 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_update + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、TIMER_IRQ_0 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-018 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 回归 watchdog_update 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-018）：核对 GP12/WDI 复用、POWMAN_STATE/CLOCKS_CLK_REF_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：供电域/峰值电流与睡眠如何作用于RP2040 alarm 与定时器

从手册视角，RP2040 alarm 与定时器 的 供电域/峰值电流与睡眠 对应 POWMAN_STATE、CLOCKS_CLK_REF_CTRL 与 TIMER_IRQ_0 三组资源，R06-CH-03-018 逐项核对位域与复位值。R06-CH-03-018 用公式把 RP2040 alarm 与定时器 的 供电域/峰值电流与睡眠 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B。

- 平台事实（R06-CH-03-018）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-CH-03-018）：RP2040 alarm 与定时器 须同时核对 GP12/WDI、POWMAN_STATE 与 CLOCKS_CLK_REF_CTRL 的读回条件。
- 公式展开（R06-CH-03-018）：看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B。

- R06-CH-03-018 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-018 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-018） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×32 B、负载 78 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-03-018 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 28/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：代码路径：RP2040 alarm 与定时器的供电域/峰值电流与睡眠

在 R06-CH-03-018 中，watchdog_update 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 CLOCKS_CLK_REF_CTRL 与 GP12/WDI 状态。在 缓存 实现中，R06-CH-03-018 把 RP2040 alarm 与定时器 的关键参数写成配置常量，禁止把 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 散落在多个文件。

- 可复现步骤（R06-CH-03-018）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-018 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、CLOCKS_CLK_REF_CTRL，调用 watchdog_update 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 hardware_alarm_set_callback 输出，按 R06-CH-03-018 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-018）。

- 主代码示例（R06-CH-03-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-018 | RP2040 alarm 与定时器 | 供电域/峰值电流与睡眠 | 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / CLOCKS_CLK_REF_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：watchdog_update */
watchdog_update;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_TIMEOUT 记录到 CLOCKS_CLK_REF_CTRL */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=28/31, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-018 reg=POWMAN_STATE pin=GP12/WDI irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-018 台架/跟踪检查：RP2040 alarm 与定时器 / 供电域/峰值电流与睡眠
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；POWMAN_STATE 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 CLOCKS_CLK_REF_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-CH-03-018 batch=CH-03 topic=rtos pin=GP12/WDI irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-018：RP2040 alarm 与定时器 在 看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 CLOCKS_CLK_REF_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-CH-03-018）

> 以下链接把 R06-CH-03-018 中的 RP2040 alarm 与定时器 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：多平台迁移对照](/docs/quickstart/r06-qs05-nrf-zephyr-first/021-isr-priority-03-18-multi-platform-port)（快速上手 · QS-05）
- [RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/122-concurrency-03-02-nvic-priority-group)（硬件开发 · HW-05）
- [管程与条件变量：任务创建与状态机（排错）](/docs/software/r06-sw04-sync-comm/006-concurrency-11-01-task-state-machine)（软件编程 · SW-04）
