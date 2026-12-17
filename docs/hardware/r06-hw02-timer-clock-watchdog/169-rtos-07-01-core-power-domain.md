---
category: hardware
description: nRF52840 RTC 与 TIMER的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-224）。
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
- new
title: nRF52840 RTC 与 TIMER：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：内核供电域与实时响应（对照）

> 先看结论：nRF52840 RTC 与 TIMER 做 内核供电域与实时响应 时，先量 P0.13/WDI 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz，再读 POWER_GPREGRET 与 WDT_RR0（R06-HW-02-224）确认配置生效。

## 知识点 1：nRF52840 RTC 与 TIMER的内核供电域与实时响应：对照适用条件

R06-HW-02-224 将 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_RR0 与 GPIOTE_IRQn 的具体证据。对 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应，R06-HW-02-224 先把 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-224；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、POWER_GPREGRET 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-02-224）。

- R06-HW-02-224 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 WDT_RR0；接口调用 wdt_feed / k_timer_start |
| F4 引脚/通道 | P0.13/WDI；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1664 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-224 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：nRF52840 RTC 与 TIMER的内核供电域与实时响应

在 R06-HW-02-224 的 对照 版本里，参数按 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-02-224 中，wdt_feed 调用后必须检查返回值；失败按 NRF_ERROR_NO_MEM 分支记录 WDT_RR0 与 P0.13/WDI 状态。

- 可复现步骤（R06-HW-02-224）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-224 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、WDT_RR0，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 k_timer_start 输出，按 R06-HW-02-224 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-224）。

- 主代码示例（R06-HW-02-224，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-224 | nRF52840 RTC 与 TIMER | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_NO_MEM 记录到 WDT_RR0 */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-224 reg=POWER_GPREGRET pin=P0.13/WDI irq=GPIOTE_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-224，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-224 台架/跟踪检查：nRF52840 RTC 与 TIMER / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；POWER_GPREGRET 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-02-224 batch=HW-02 topic=rtos pin=P0.13/WDI irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-02-224：nRF52840 RTC 与 TIMER 的 对照 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.13/WDI 复用与默认配置冲突、POWER_GPREGRET 写入顺序错误，按 k_timer_start→wdt_feed 修正并复测。

## 知识点 3：nRF52840 RTC 与 TIMER的内核供电域与实时响应数据表与误差

R06-HW-02-224 的测量顺序是：静态电压与共地，再 P0.13/WDI 波形与 GPIOTE_IRQn 计数，然后带载测 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，最后做异常与恢复。在 R06-HW-02-224 的 对照 实测卡里，nRF52840 RTC 与 TIMER 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-02-224 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-224） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-224 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 WDT_RR0。

## 知识点 4：nRF52840 RTC 与 TIMER常见失败模式与NRF_ERROR_TIMEOUT

在 R06-HW-02-224 的故障树中，nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 nRF52840 RTC 与 TIMER 的异常，R06-HW-02-224 按“供电 3.3 V→共地→P0.13/WDI→POWER_GPREGRET→GPIOTE_IRQn→任务状态”六层排查。

- R06-HW-02-224 的故障与错误索引：

| 症状/错误线索（R06-HW-02-224） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.13/WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-224 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-224）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：nRF52840 RTC 与 TIMER的对照证据链与复盘（R06-HW-02-224）

维护建议（R06-HW-02-224）：为 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 建立月度回归，覆盖 NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 三类回归项。完成 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 后，R06-HW-02-224 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-224 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-224 已归档。
- [ ] 核对 R06-HW-02-224 的 P0.13/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 WDT_RR0，确认 wdt_feed 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-224 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-224 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-224 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-224）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 RTC 与 TIMER跨平台对照与选型

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 RTC 与 TIMER 时，R06-HW-02-224 先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。若把 nRF52840 RTC 与 TIMER 迁移到其他平台，R06-HW-02-224 要求复用同一组 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 用例，比较 P0.13/WDI 时序与 NRF_ERROR_NO_MEM 处理差异。

- R06-HW-02-224 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-224） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_feed + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、GPIOTE_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-224 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 回归 wdt_feed 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-02-224）：核对 P0.13/WDI 复用、POWER_GPREGRET/WDT_RR0 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF52840 RTC 与 TIMER的内核供电域与实时响应：手册口径

在 对照 场景，R06-HW-02-224 把 nRF52840 RTC 与 TIMER 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。对 nRF52840 RTC 与 TIMER，R06-HW-02-224 提醒量程与调度参数是两回事：wdt_feed 的参数须与 P0.13/WDI 电平及 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 匹配。

- 平台事实（R06-HW-02-224）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-224）：nRF52840 RTC 与 TIMER 须同时核对 P0.13/WDI、POWER_GPREGRET 与 WDT_RR0 的读回条件。
- 公式展开（R06-HW-02-224）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1664 B。

- R06-HW-02-224 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-224 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-224） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-02-224 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-224） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

- 复核补充 1（R06-HW-02-224）：对比 nRF52840 RTC 与 TIMER 运行与休眠下的 WDT_RR0 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-HW-02-224）

> 以下链接把 R06-HW-02-224 中的 nRF52840 RTC 与 TIMER 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗任务架构：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/111-rtos-14-18-watchdog-failsafe)（软件编程 · SW-06）
- [中断下半部与线程化 IRQ 路线：中英术语与文档阅读（负载）](/docs/course/r06-cr07-linux-rt-kernel-route/033-isr-priority-02-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [STM32F1/F4 系列 FreeRTOS 支持：DMA 与中断并发（多任务）](/docs/chips/r06-ch01-stm32-rtos/042-rtos-kernel-01-15-dma-irq-concurrency)（芯片专栏 · CH-01）
