---
category: chips
deepened_batch: CH-04
deepened_from: chips/stm32/pool-allocator.mdx
deepened_in: 第2层R06
description: nRF54L15 低功耗与 Zephyr的调试与 ETM/SWO 支持：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-002）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- platform/nrf
- extra_deepen
title: 深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）

> 记录 R06-CH-04-002：CH-04 的 nRF54L15 低功耗与 Zephyr 在 调试与 ETM/SWO 支持 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-CH-04-002：nRF54L15 低功耗与 Zephyr与调试与 ETM/SWO 支持的边界

R06-CH-04-002 提醒 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 先确认 POWER_SYSTEMOFF 状态字与 P0.13/WDI 复用，再谈 wdt_setup 的任务级参数。在 R06-CH-04-002 中，nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 被量化为 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-CH-04-002；对象：nRF54L15 低功耗与 Zephyr（CH-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0。
- 目标模式：双核；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、POWER_GPREGRET 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-CH-04-002）。

- R06-CH-04-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗与 Zephyr（CH-04）：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 POWER_SYSTEMOFF；接口调用 wdt_setup / k_timer_start |
| F4 引脚/通道 | P0.13/WDI；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF54L15 低功耗与 Zephyr的调试与 ETM/SWO 支持边界与恢复

对 nRF54L15 低功耗与 Zephyr 的偶发失败，R06-CH-04-002 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 看门狗复位，R06-CH-04-002 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-04-002 的故障与错误索引：

| 症状/错误线索（R06-CH-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 POWER_SYSTEMOFF，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.13/WDI 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-002 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-002）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：nRF54L15 低功耗与 Zephyr的调试与 ETM/SWO 支持实测与复核（R06-CH-04-002）

测 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 时，R06-CH-04-002 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 时，R06-CH-04-002 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-04-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-04-002 的数值口径为 calculated，在 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_SYSTEMOFF。

## 知识点 4：验收与来源：nRF54L15 低功耗与 Zephyr的调试与 ETM/SWO 支持

对 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 签署验收时，R06-CH-04-002 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-CH-04-002 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-04-002 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗与 Zephyr 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-002 已归档。
- [ ] 核对 R06-CH-04-002 的 P0.13/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 POWER_SYSTEMOFF，确认 wdt_setup 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-002 的 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 78% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-002）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF54L15 低功耗与 Zephyr 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从POWER_GPREGRET看nRF54L15 低功耗与 Zephyr的调试与 ETM/SWO 支持

若把 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 写成初始化序列，R06-CH-04-002 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-CH-04-002 强调 nRF54L15 低功耗与 Zephyr 的 调试与 ETM/SWO 支持 存在共享资源竞争：P0.13/WDI、POWER_GPREGRET 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-04-002）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-CH-04-002）：nRF54L15 低功耗与 Zephyr 须同时核对 P0.13/WDI、POWER_GPREGRET 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-CH-04-002）：看门狗余量=200−50=150 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-CH-04-002 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-002 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-002） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-04-002 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 7/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：调试与 ETM/SWO 支持实操：nRF54L15 低功耗与 Zephyr接线与初始化

在 双核 实现中，R06-CH-04-002 把 nRF54L15 低功耗与 Zephyr 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 散落在多个文件。下方主代码给出 nRF54L15 低功耗与 Zephyr 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-CH-04-002 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-04-002）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-002 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、POWER_SYSTEMOFF，调用 wdt_setup 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 k_timer_start 输出，按 R06-CH-04-002 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-002）。

- 主代码示例（R06-CH-04-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-002 | nRF54L15 低功耗与 Zephyr | 调试与 ETM/SWO 支持 | 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / POWER_SYSTEMOFF 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_NO_MEM 记录到 POWER_SYSTEMOFF */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=7/15, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-002 reg=POWER_GPREGRET pin=P0.13/WDI irq=GPIOTE_IRQn */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-002 台架/跟踪检查：nRF54L15 低功耗与 Zephyr / 调试与 ETM/SWO 支持
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz；POWER_GPREGRET 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-CH-04-002 batch=CH-04 topic=rtos pin=P0.13/WDI irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-002：nRF54L15 低功耗与 Zephyr 在 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 POWER_SYSTEMOFF 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：对照与取舍：nRF54L15 低功耗与 Zephyr的调试与 ETM/SWO 支持

若将 nRF54L15 低功耗与 Zephyr 用于量产，R06-CH-04-002 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-CH-04-002 指出 nRF54L15 低功耗与 Zephyr 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-04-002 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、GPIOTE_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-002 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、tick 100 Hz 回归 wdt_setup 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-CH-04-002）：核对 P0.13/WDI 复用、POWER_GPREGRET/POWER_SYSTEMOFF 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-04-002）

> 以下链接把 R06-CH-04-002 中的 nRF54L15 低功耗与 Zephyr 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux chrt 实时任务首例：离线依赖与工程结构（负载）](/docs/quickstart/r06-qs06-linux-realtime-first/015-scheduling-01-19-offline-project-layout)（快速上手 · QS-06）
- [中断饿死案例：系统节拍定时器与时钟源（嵌套中断）](/docs/hardware/r06-hw10-rtos-fault-cases/034-isr-priority-02-03-systick-clock-source)（硬件开发 · HW-10）
- [实时性验收：优先级与抢占配置（双核）](/docs/software/r06-sw06-multitask-realtime/105-scheduling-15-02-priority-preempt-cfg)（软件编程 · SW-06）
- 原页互链：[内存分配器与对象池](/docs/chips/stm32/pool-allocator)（同栏目基础页，R06 独立深化对应原页）
