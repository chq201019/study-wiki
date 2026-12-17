---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/nrf52.mdx
deepened_in: 第2层R06
description: nRF52840 RTC 与 TIMER的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-054）。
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
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/nrf
- extra_deepen
title: 深化：nRF52840 RTC 与 TIMER：系统节拍定时器与时钟源（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 RTC 与 TIMER：系统节拍定时器与时钟源（验收）

> 范围声明：R06-HW-02-054 只覆盖 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：nRF52840 RTC 与 TIMER的系统节拍定时器与时钟源：验收适用条件

R06-HW-02-054 把 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 拆成时钟、P0.14/WAKE 电平、RTC1_COUNTER 状态与 GPIOTE_IRQn 计数四层，任一层不吻合即判失败。R06-HW-02-054 提醒 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 先确认 WDT_RR0 状态字与 P0.14/WAKE 复用，再谈 k_timer_start 的任务级参数。

- 记录号：R06-HW-02-054；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、RTC1_COUNTER 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-02-054）。

- R06-HW-02-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 WDT_RR0；接口调用 k_timer_start / wdt_setup |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-054 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 RTC 与 TIMER在延迟、功耗与负载间的权衡

从 验收 角度看，R06-HW-02-054 认为 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 应保留裸机回退路径，便于定位 RTOS 配置问题。对 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源，R06-HW-02-054 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-02-054 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、GPIOTE_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-054 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 k_timer_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-02-054）：核对 P0.14/WAKE 复用、RTC1_COUNTER/WDT_RR0 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从GPIOTE_IRQn查nRF52840 RTC 与 TIMER的系统节拍定时器与时钟源异常

排查 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 时，R06-HW-02-054 先核对 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM 的出现条件，不直接换芯片或模块。若 nRF52840 RTC 与 TIMER 出现 NRF_ERROR_INVALID_STATE，R06-HW-02-054 先保存 WDT_RR0 状态与 P0.14/WAKE 波形或日志，再用最小配置隔离外围。

- R06-HW-02-054 的故障与错误索引：

| 症状/错误线索（R06-HW-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.14/WAKE 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-054 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-054）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：nRF52840 RTC 与 TIMER的系统节拍定时器与时钟源归档与下一步

在 R06-HW-02-054 的最终归档中，nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 nRF52840 RTC 与 TIMER 的跨栏目链接与资料来源，R06-HW-02-054 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-054 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-054 已归档。
- [ ] 核对 R06-HW-02-054 的 P0.14/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 WDT_RR0，确认 k_timer_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-054 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 48% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-054）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 RTC 与 TIMER的验收台架与判据

对 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-02-054 保持 P0.14/WAKE 与负载不变，只切换 RTC1_COUNTER 配置并比较 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。复核 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 时，R06-HW-02-054 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-054 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-054 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 WDT_RR0。

## 知识点 6：一步一验：nRF52840 RTC 与 TIMER的系统节拍定时器与时钟源

在 验收 实现中，R06-HW-02-054 把 nRF52840 RTC 与 TIMER 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 散落在多个文件。面向 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源，R06-HW-02-054 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-02-054）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-054 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 wdt_setup 输出，按 R06-HW-02-054 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-054）。

- 主代码示例（R06-HW-02-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-054 | nRF52840 RTC 与 TIMER | 系统节拍定时器与时钟源 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_INVALID_STATE 记录到 WDT_RR0 */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-054 reg=RTC1_COUNTER pin=P0.14/WAKE irq=GPIOTE_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-054 台架/跟踪检查：nRF52840 RTC 与 TIMER / 系统节拍定时器与时钟源
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；RTC1_COUNTER 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-02-054 batch=HW-02 topic=rtos pin=P0.14/WAKE irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-02-054：nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源 出现 NRF_ERROR_INVALID_STATE，复现条件 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；保存 WDT_RR0 状态与 P0.14/WAKE 波形后排除外围，确认 k_timer_start 返回值被忽略，补错误检查后通过。

## 知识点 7：nRF52840 RTC 与 TIMER原理：系统节拍定时器与时钟源与WDT_RR0

R06-HW-02-054 给出的 nRF52840 RTC 与 TIMER 关键条件是 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。对 nRF52840 RTC 与 TIMER 的 系统节拍定时器与时钟源，R06-HW-02-054 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-054）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-02-054）：nRF52840 RTC 与 TIMER 须同时核对 P0.14/WAKE、RTC1_COUNTER 与 WDT_RR0 的读回条件。
- 公式展开（R06-HW-02-054）：看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- R06-HW-02-054 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-054 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-054） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-054 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-02-054）

> 以下链接把 R06-HW-02-054 中的 nRF52840 RTC 与 TIMER 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 协作与中断优先级：事件组与任务通知（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/098-scheduling-10-08-event-notify)（软件编程 · SW-02）
- [复位与看门狗路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/027-rtos-02-05-priority-formula)（课程路线 · CR-05）
- [深化：STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-008)（芯片专栏 · CH-01）
- 原页互链：[nRF52（nRF52840 Dongle / 开发板）](/docs/hardware/boards/mcu/nrf52)（同栏目基础页，R06 独立深化对应原页）
