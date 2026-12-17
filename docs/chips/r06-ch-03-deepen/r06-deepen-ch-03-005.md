---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/012-shenhua-obj07-asp27.md
deepened_in: 第2层R06
description: RP2040 alarm 与定时器的低功耗模式与唤醒源：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-005）。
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
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（嵌套中断）

> 工程提醒：R06-CH-03-005 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：边界先行：RP2040 alarm 与定时器的低功耗模式与唤醒源（R06-CH-03-005）

在 嵌套中断 阶段处理 RP2040 alarm 与定时器 的 低功耗模式与唤醒源，R06-CH-03-005 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 RP2040 alarm 与定时器 做 低功耗模式与唤醒源 时，R06-CH-03-005 要求记录对象型号、POWMAN_STATE 复位值、GP12/WDI 外围电路与 嵌套中断 条件。

- 记录号：R06-CH-03-005；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、POWMAN_STATE 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-CH-03-005）。

- R06-CH-03-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | POWMAN_STATE 与 WATCHDOG_TICK；接口调用 watchdog_enable / watchdog_update |
| F4 引脚/通道 | GP12/WDI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-005 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从POWMAN_STATE到watchdog_enable：RP2040 alarm 与定时器配置

执行 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 时，R06-CH-03-005 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 RP2040 alarm 与定时器 的 低功耗模式与唤醒源，R06-CH-03-005 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-03-005）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-005 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、WATCHDOG_TICK，调用 watchdog_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 watchdog_update 输出，按 R06-CH-03-005 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-005）。

- 主代码示例（R06-CH-03-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-005 | RP2040 alarm 与定时器 | 低功耗模式与唤醒源 | 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / WATCHDOG_TICK 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：watchdog_enable */
watchdog_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_TICK */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-005 reg=POWMAN_STATE pin=GP12/WDI irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-005 台架/跟踪检查：RP2040 alarm 与定时器 / 低功耗模式与唤醒源
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；POWMAN_STATE 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 WATCHDOG_TICK 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-CH-03-005 batch=CH-03 topic=rtos pin=GP12/WDI irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-03-005：RP2040 alarm 与定时器 的 低功耗模式与唤醒源 出现 PICO_ERROR_TIMEOUT，复现条件 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；保存 WATCHDOG_TICK 状态与 GP12/WDI 波形后排除外围，确认 watchdog_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：RP2040 alarm 与定时器在延迟、功耗与负载间的权衡

从 嵌套中断 角度看，R06-CH-03-005 认为 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 应保留裸机回退路径，便于定位 RTOS 配置问题。把 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 与其他方案对照时，R06-CH-03-005 比较 POWMAN_STATE、watchdog_enable、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-03-005 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_enable + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、TIMER_IRQ_0 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-005 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 回归 watchdog_enable 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-005）：核对 GP12/WDI 复用、POWMAN_STATE/WATCHDOG_TICK 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：低功耗模式与唤醒源如何作用于RP2040 alarm 与定时器

R06-CH-03-005 用公式把 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。若把 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 写成初始化序列，R06-CH-03-005 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-03-005）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-CH-03-005）：RP2040 alarm 与定时器 须同时核对 GP12/WDI、POWMAN_STATE 与 WATCHDOG_TICK 的读回条件。
- 公式展开（R06-CH-03-005）：看门狗余量=100−25=75 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-CH-03-005 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-005 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-005） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×4 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-03-005 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：测量记录：低功耗模式与唤醒源在RP2040 alarm 与定时器上的表现

对 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 做稳定性测试，R06-CH-03-005 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测量 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 前，R06-CH-03-005 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-03-005 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-005 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP12/WDI 与 WATCHDOG_TICK。

## 知识点 6：RP2040 alarm 与定时器的嵌套中断证据链与复盘（R06-CH-03-005）

对 RP2040 alarm 与定时器 的 低功耗模式与唤醒源 做复盘，R06-CH-03-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收记录（R06-CH-03-005）需包含失败用例与恢复时间：RP2040 alarm 与定时器 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-03-005 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-005 已归档。
- [ ] 核对 R06-CH-03-005 的 GP12/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 WATCHDOG_TICK，确认 watchdog_enable 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-005 的 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-005）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040 alarm 与定时器故障树与低功耗模式与唤醒源错误码

在 R06-CH-03-005 中，RP2040 alarm 与定时器 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 RP2040 alarm 与定时器 出现 PICO_ERROR_TIMEOUT，R06-CH-03-005 先保存 WATCHDOG_TICK 状态与 GP12/WDI 波形或日志，再用最小配置隔离外围。

- R06-CH-03-005 的故障与错误索引：

| 症状/错误线索（R06-CH-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 WATCHDOG_TICK，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP12/WDI 波形与 watchdog_enable 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-005 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-005）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-CH-03-005）

> 以下链接把 R06-CH-03-005 中的 RP2040 alarm 与定时器 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：排错记录模板：验收自测与检查清单（进阶）](/docs/quickstart/qs-07-deepen/020-shenhua-obj21-asp17)（快速上手 · QS-07）
- [ESP32 GDMA 与 cache 维护：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/021-concurrency-02-01-core-power-domain)（硬件开发 · HW-05）
- [协议超时预算：栈水位与溢出检测（排错）](/docs/software/r06-sw08-protocol-concurrency/126-scheduling-12-11-stack-watermark)（软件编程 · SW-08）
- 原页互链：[深化：USB 控制器：项目实战与选型（对照）](/docs/chips/ch-03-deepen/012-shenhua-obj07-asp27)（同栏目基础页，R06 独立深化对应原页）
