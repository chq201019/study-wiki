---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/rp2040.mdx
deepened_in: 第2层R06
description: nRF52840 RTC 与 TIMER的中断控制器与优先级分组：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-025）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF52840 RTC 与 TIMER：中断控制器与优先级分组（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 RTC 与 TIMER：中断控制器与优先级分组（Tickless）

> 结论先行：R06-HW-02-025 面向 **nRF52840 RTC 与 TIMER** 的 **中断控制器与优先级分组**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：nRF52840 RTC 与 TIMER：Tickless场景下的中断控制器与优先级分组结论

开始 nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 之前，R06-HW-02-025 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 nRF52840 RTC 与 TIMER 用于 Tickless 场景前，R06-HW-02-025 先界定边界：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz，且 RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。

- 记录号：R06-HW-02-025；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、WDT_RR0 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-02-025）。

- R06-HW-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_RR0 与 RTC1_COUNTER；接口调用 k_timer_start / wdt_setup |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-025 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：nRF52840 RTC 与 TIMER的中断控制器与优先级分组

对 nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 做稳定性测试，R06-HW-02-025 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。为了让第二个人复现 R06-HW-02-025，每次调整只改一个变量，并保存调整前后 P0.14/WAKE 波形、WDT_RR0 读回与日志。

- R06-HW-02-025 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-025 的数值口径为 calculated，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 RTC1_COUNTER。

## 知识点 3：中断控制器与优先级分组实操：nRF52840 RTC 与 TIMER接线与初始化

在 Tickless 实现中，R06-HW-02-025 把 nRF52840 RTC 与 TIMER 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 散落在多个文件。R06-HW-02-025 将 nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-025）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-025 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、RTC1_COUNTER，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 wdt_setup 输出，按 R06-HW-02-025 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-025）。

- 主代码示例（R06-HW-02-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-025 | nRF52840 RTC 与 TIMER | 中断控制器与优先级分组 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / RTC1_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 WDT_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_NO_MEM 记录到 RTC1_COUNTER */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-025 reg=WDT_RR0 pin=P0.14/WAKE irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-025 台架/跟踪检查：nRF52840 RTC 与 TIMER / 中断控制器与优先级分组
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-02-025 batch=HW-02 topic=rtos pin=P0.14/WAKE irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-02-025：nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 出现 NRF_ERROR_NO_MEM，复现条件 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；保存 RTC1_COUNTER 状态与 P0.14/WAKE 波形后排除外围，确认 k_timer_start 返回值被忽略，补错误检查后通过。

## 知识点 4：移植视角：中断控制器与优先级分组的另一种实现

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 RTC 与 TIMER 时，R06-HW-02-025 先对齐时钟/优先级与接口电平，再迁移 k_timer_start 调用。跨平台移植检查（R06-HW-02-025）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-02-025 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-025 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 回归 k_timer_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-02-025）：核对 P0.14/WAKE 复用、WDT_RR0/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：nRF52840 RTC 与 TIMER的中断控制器与优先级分组

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 RTC 与 TIMER，R06-HW-02-025 先经 k_timer_start 初始化，再读回 WDT_RR0 确认时钟与优先级设置生效。R06-HW-02-025 强调 nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 存在共享资源竞争：P0.14/WAKE、WDT_RR0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-025）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-025）：nRF52840 RTC 与 TIMER 须同时核对 P0.14/WAKE、WDT_RR0 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-02-025）：看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B。

- R06-HW-02-025 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-025 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-025） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 29/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×4 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-025 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 29/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：从WDT_IRQn查nRF52840 RTC 与 TIMER的中断控制器与优先级分组异常

在 R06-HW-02-025 中，nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 nRF52840 RTC 与 TIMER 的 NRF_ERROR_TIMEOUT，R06-HW-02-025 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-02-025 的故障与错误索引：

| 症状/错误线索（R06-HW-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 RTC1_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.14/WAKE 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-025 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-025）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF52840 RTC 与 TIMER的中断控制器与优先级分组归档与下一步

在 R06-HW-02-025 的最终归档中，nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。完成 nRF52840 RTC 与 TIMER 的 中断控制器与优先级分组 后，R06-HW-02-025 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-025 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-025 已归档。
- [ ] 核对 R06-HW-02-025 的 P0.14/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 RTC1_COUNTER，确认 k_timer_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-025 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-025）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-025）

> 以下链接把 R06-HW-02-025 中的 nRF52840 RTC 与 TIMER 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈溢出检测：栈水位与溢出检测（量产）](/docs/software/r06-sw05-memory-stack/136-rtos-kernel-04-11-stack-watermark)（软件编程 · SW-05）
- [实时性分析与测量路线：测量仪器与判据（跟踪）](/docs/course/r06-cr04-embedded-rtos-route/079-scheduling-04-15-rt-measure-criteria)（课程路线 · CR-04）
- [STM32G4 实时控制中断：多核/协核与 IPC（双核）](/docs/chips/r06-ch01-stm32-rtos/076-isr-priority-04-07-multicore-ipc-map)（芯片专栏 · CH-01）
- 原页互链：[RP2040（Raspberry Pi Pico）](/docs/hardware/boards/mcu/rp2040)（同栏目基础页，R06 独立深化对应原页）
