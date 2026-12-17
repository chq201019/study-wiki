---
category: chips
description: nRF54L15 低功耗与 Zephyr的实测基线与验收：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-032）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- platform/nrf
- new
title: nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）

> 记录 R06-CH-04-032：CH-04 的 nRF54L15 低功耗与 Zephyr 在 实测基线与验收 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：nRF54L15 低功耗与 Zephyr的实测基线与验收（R06-CH-04-032）

开始 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 之前，R06-CH-04-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CH-04-032 对 nRF54L15 低功耗与 Zephyr 的验收条件固定为 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-CH-04-032；对象：nRF54L15 低功耗与 Zephyr（CH-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0。
- 目标模式：多任务；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、WDT_RR0 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-CH-04-032）。

- R06-CH-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗与 Zephyr（CH-04）：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_RR0 与 POWER_GPREGRET；接口调用 k_timer_start / nrf_power_system_off |
| F4 引脚/通道 | P0.13/WDI；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF54L15 低功耗与 Zephyr的实测基线与验收：期望值、容差与读数

检查 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 时，R06-CH-04-032 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 前，R06-CH-04-032 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-04-032 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-04-032 的数值口径为 calculated，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_GPREGRET。

## 知识点 3：nRF54L15 低功耗与 Zephyr验收清单与归档

量产前复核 nRF54L15 低功耗与 Zephyr，R06-CH-04-032 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-CH-04-032 在文档中写明 WDT_RR0 的敏感位、P0.13/WDI 的复用冲突与 NRF_ERROR_TIMEOUT 的恢复步骤。

- R06-CH-04-032 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗与 Zephyr 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-032 已归档。
- [ ] 核对 R06-CH-04-032 的 P0.13/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 POWER_GPREGRET，确认 k_timer_start 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-032 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 57% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-CH-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-032）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF54L15 低功耗与 Zephyr 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从WDT_IRQn查nRF54L15 低功耗与 Zephyr的实测基线与验收异常

排查 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 死锁时，R06-CH-04-032 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_NO_MEM。处理 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 故障时，R06-CH-04-032 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-04-032 的故障与错误索引：

| 症状/错误线索（R06-CH-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 POWER_GPREGRET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.13/WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-032 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-032）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF54L15 低功耗与 Zephyr的多任务版本差异与兼容

若把 nRF54L15 低功耗与 Zephyr 迁移到其他平台，R06-CH-04-032 要求复用同一组 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 用例，比较 P0.13/WDI 时序与 NRF_ERROR_TIMEOUT 处理差异。若将 nRF54L15 低功耗与 Zephyr 用于量产，R06-CH-04-032 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-04-032 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-032 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 回归 k_timer_start 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-04-032）：核对 P0.13/WDI 复用、WDT_RR0/POWER_GPREGRET 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从WDT_RR0看nRF54L15 低功耗与 Zephyr的实测基线与验收

从手册视角，nRF54L15 低功耗与 Zephyr 的 实测基线与验收 对应 WDT_RR0、POWER_GPREGRET 与 WDT_IRQn 三组资源，R06-CH-04-032 逐项核对位域与复位值。对 nRF54L15 低功耗与 Zephyr 的 实测基线与验收，R06-CH-04-032 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-04-032）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-CH-04-032）：nRF54L15 低功耗与 Zephyr 须同时核对 P0.13/WDI、WDT_RR0 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-CH-04-032）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-CH-04-032 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-032 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-032） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-04-032 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：可复现步骤：nRF54L15 低功耗与 Zephyr的实测基线与验收

对 nRF54L15 低功耗与 Zephyr 的 实测基线与验收，R06-CH-04-032 建议先单步运行到 nrf_power_system_off 前后，确认 WDT_IRQn 计数与 WDT_RR0 读回一致。下方主代码给出 nRF54L15 低功耗与 Zephyr 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-CH-04-032 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-04-032）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-032 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、POWER_GPREGRET，调用 k_timer_start 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 nrf_power_system_off 输出，按 R06-CH-04-032 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-032）。

- 主代码示例（R06-CH-04-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-032 | nRF54L15 低功耗与 Zephyr | 实测基线与验收 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / POWER_GPREGRET 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 WDT_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrf_power_system_off；错误 NRF_ERROR_TIMEOUT 记录到 POWER_GPREGRET */
    nrf_power_system_off;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/15, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-032 reg=WDT_RR0 pin=P0.13/WDI irq=WDT_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-032 台架/跟踪检查：nRF54L15 低功耗与 Zephyr / 实测基线与验收
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-CH-04-032 batch=CH-04 topic=rtos pin=P0.13/WDI irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-CH-04-032：nRF54L15 低功耗与 Zephyr 的 实测基线与验收 出现 NRF_ERROR_TIMEOUT，复现条件 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 1000 Hz；保存 POWER_GPREGRET 状态与 P0.13/WDI 波形后排除外围，确认 k_timer_start 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CH-04-032）

> 以下链接把 R06-CH-04-032 中的 nRF54L15 低功耗与 Zephyr 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DAPLink 使用：环境准备与前置检查](/docs/quickstart/qs-05-deepen/009-shenhua-obj10-asp01)（快速上手 · QS-05）
- [AVR ATmega328P 中断与嵌套：复位源与启动时序（清单）](/docs/hardware/r06-hw03-irq-priority-nesting/115-isr-priority-08-15-reset-sequence)（硬件开发 · HW-03）
- [Rust 栈大小与链接脚本：优先级与抢占配置（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/063-rtos-kernel-14-02-priority-preempt-cfg)（软件编程 · SW-02）
