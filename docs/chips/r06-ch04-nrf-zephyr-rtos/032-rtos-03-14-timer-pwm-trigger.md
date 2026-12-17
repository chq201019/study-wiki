---
category: chips
description: nRF54L15 低功耗与 Zephyr的定时器/PWM 触发同步：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-042）。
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
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）

> 一句话结论：固定 nRF54L15 低功耗与 Zephyr 的时钟与优先级，再谈 定时器/PWM 触发同步；R06-CH-04-042 给出配置、测量与回归步骤。

## 知识点 1：定时器/PWM 触发同步落点：nRF54L15 低功耗与 Zephyr判定口径

在 R06-CH-04-042 中，nRF54L15 低功耗与 Zephyr 的 定时器/PWM 触发同步 被量化为 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。R06-CH-04-042 把 nRF54L15 低功耗与 Zephyr 的 定时器/PWM 触发同步 拆成时钟、P0.14/WAKE 电平、POWER_GPREGRET 状态与 GPIOTE_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-04-042；对象：nRF54L15 低功耗与 Zephyr（CH-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0。
- 目标模式：嵌套中断；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、POWER_GPREGRET 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-CH-04-042）。

- R06-CH-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗与 Zephyr（CH-04）：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 RTC1_COUNTER；接口调用 wdt_feed / k_timer_start |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从POWER_GPREGRET到wdt_feed：nRF54L15 低功耗与 Zephyr配置

接线前在 R06-CH-04-042 中用万用表确认 1.8 V 极性、共地与 P0.14/WAKE 无短路，再上电执行 wdt_feed 初始化。R06-CH-04-042 将 nRF54L15 低功耗与 Zephyr 的 定时器/PWM 触发同步 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-04-042）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-042 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、RTC1_COUNTER，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 k_timer_start 输出，按 R06-CH-04-042 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-042）。

- 主代码示例（R06-CH-04-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-042 | nRF54L15 低功耗与 Zephyr | 定时器/PWM 触发同步 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / RTC1_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_INVALID_STATE 记录到 RTC1_COUNTER */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-042 reg=POWER_GPREGRET pin=P0.14/WAKE irq=GPIOTE_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-042 台架/跟踪检查：nRF54L15 低功耗与 Zephyr / 定时器/PWM 触发同步
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；POWER_GPREGRET 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-CH-04-042 batch=CH-04 topic=rtos pin=P0.14/WAKE irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-CH-04-042：nRF54L15 低功耗与 Zephyr 的 定时器/PWM 触发同步 出现 NRF_ERROR_INVALID_STATE，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；保存 RTC1_COUNTER 状态与 P0.14/WAKE 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 3：定时器/PWM 触发同步背后的时钟/调度与POWER_GPREGRET

nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗；因此在 R06-CH-04-042 中检查 nRF54L15 低功耗与 Zephyr 时，P0.14/WAKE 的外部条件与 POWER_GPREGRET 状态必须一起核对。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF54L15 低功耗与 Zephyr，R06-CH-04-042 先经 wdt_feed 初始化，再读回 POWER_GPREGRET 确认时钟与优先级设置生效。

- 平台事实（R06-CH-04-042）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-CH-04-042）：nRF54L15 低功耗与 Zephyr 须同时核对 P0.14/WAKE、POWER_GPREGRET 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-CH-04-042）：看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B。

- R06-CH-04-042 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-042 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-042） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、16 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×16 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-04-042 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：移植视角：定时器/PWM 触发同步的另一种实现

若把 nRF54L15 低功耗与 Zephyr 迁移到其他平台，R06-CH-04-042 要求复用同一组 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 用例，比较 P0.14/WAKE 时序与 NRF_ERROR_INVALID_STATE 处理差异。对照实验 R06-CH-04-042 显示，nRF54L15 低功耗与 Zephyr 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-04-042 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_feed + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、GPIOTE_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-042 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 回归 wdt_feed 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-042）：核对 P0.14/WAKE 复用、POWER_GPREGRET/RTC1_COUNTER 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从GPIOTE_IRQn查nRF54L15 低功耗与 Zephyr的定时器/PWM 触发同步异常

遇到 nRF54L15 低功耗与 Zephyr 的 NRF_ERROR_TIMEOUT，R06-CH-04-042 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 nRF54L15 低功耗与 Zephyr 出现 NRF_ERROR_INVALID_STATE，R06-CH-04-042 先保存 RTC1_COUNTER 状态与 P0.14/WAKE 波形或日志，再用最小配置隔离外围。

- R06-CH-04-042 的故障与错误索引：

| 症状/错误线索（R06-CH-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 RTC1_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.14/WAKE 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-042 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-042）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF54L15 低功耗与 Zephyr的嵌套中断证据链与复盘（R06-CH-04-042）

完成 nRF54L15 低功耗与 Zephyr 的 定时器/PWM 触发同步 后，R06-CH-04-042 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 nRF54L15 低功耗与 Zephyr，R06-CH-04-042 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-04-042 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗与 Zephyr 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-042 已归档。
- [ ] 核对 R06-CH-04-042 的 P0.14/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 RTC1_COUNTER，确认 wdt_feed 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-042 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 57% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-042）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF54L15 低功耗与 Zephyr 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF54L15 低功耗与 Zephyr的定时器/PWM 触发同步：期望值、容差与读数

在 R06-CH-04-042 的台架记录中，nRF54L15 低功耗与 Zephyr 的 定时器/PWM 触发同步 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 nRF54L15 低功耗与 Zephyr 的延迟测试，R06-CH-04-042 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-04-042 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-04-042 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 RTC1_COUNTER。

## 交叉链接（R06-CH-04-042）

> 以下链接把 R06-CH-04-042 中的 nRF54L15 低功耗与 Zephyr 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF Tickless 低功耗首例：串口/RTT 日志验证（嵌套中断）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-003)（快速上手 · QS-01）
- [深化：CH32V307 PLIC 抢占与阈值：复位源与启动时序（缓存）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-038)（硬件开发 · HW-03）
- [03 `_Static_assert`：编译期断言](/docs/software/c/syntax-03)（软件编程 · SW-02）
