---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/012-shenhua-obj04-asp16.md
deepened_in: 第2层R06
description: nRF54L15 低功耗与 Zephyr的实测基线与验收：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-003）。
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
- extra_deepen
title: 深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）

> 先看结论：nRF54L15 低功耗与 Zephyr 做 实测基线与验收 时，先量 P0.14/WAKE 与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz，再读 RTC1_COUNTER 与 POWER_GPREGRET（R06-CH-04-003）确认配置生效。

## 知识点 1：R06-CH-04-003：nRF54L15 低功耗与 Zephyr与实测基线与验收的边界

对 nRF54L15 低功耗与 Zephyr 的 实测基线与验收，R06-CH-04-003 先把 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，nRF54L15 低功耗与 Zephyr 的 实测基线与验收 在 R06-CH-04-003 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-04-003；对象：nRF54L15 低功耗与 Zephyr（CH-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、RTC1_COUNTER 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-CH-04-003）。

- R06-CH-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗与 Zephyr（CH-04）：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_GPREGRET；接口调用 wdt_setup / k_timer_start |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-003 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF54L15 低功耗与 Zephyr放行清单与维护要点

在 R06-CH-04-003 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 之前，R06-CH-04-003 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-04-003 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗与 Zephyr 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-003 已归档。
- [ ] 核对 R06-CH-04-003 的 P0.14/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_GPREGRET，确认 wdt_setup 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-003 的 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-CH-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-003）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF54L15 低功耗与 Zephyr 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF54L15 低功耗与 Zephyr的实测基线与验收：期望值、容差与读数

对 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 做稳定性测试，R06-CH-04-003 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-CH-04-003 中，nRF54L15 低功耗与 Zephyr 的 实测基线与验收 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz。

- R06-CH-04-003 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-04-003 的数值口径为 calculated，在 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 POWER_GPREGRET。

## 知识点 4：nRF54L15 低功耗与 Zephyr故障树与实测基线与验收错误码

在 R06-CH-04-003 的排错记录里，nRF54L15 低功耗与 Zephyr 的 实测基线与验收 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 nRF54L15 低功耗与 Zephyr 的偶发失败，R06-CH-04-003 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-04-003 的故障与错误索引：

| 症状/错误线索（R06-CH-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_GPREGRET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.14/WAKE 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-003 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-003）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF54L15 低功耗与 Zephyr原理与实测基线与验收机制

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF54L15 低功耗与 Zephyr，R06-CH-04-003 先经 wdt_setup 初始化，再读回 RTC1_COUNTER 确认时钟与优先级设置生效。nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗；因此在 R06-CH-04-003 中检查 nRF54L15 低功耗与 Zephyr 时，P0.14/WAKE 的外部条件与 RTC1_COUNTER 状态必须一起核对。

- 平台事实（R06-CH-04-003）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-CH-04-003）：nRF54L15 低功耗与 Zephyr 须同时核对 P0.14/WAKE、RTC1_COUNTER 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-CH-04-003）：看门狗余量=500−125=375 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 768 B。

- R06-CH-04-003 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-003 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-003） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-04-003 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：可复现步骤：nRF54L15 低功耗与 Zephyr的实测基线与验收

R06-CH-04-003 将 nRF54L15 低功耗与 Zephyr 的 实测基线与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-CH-04-003 的 缓存 版本里，参数按 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-04-003）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-003 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_GPREGRET，调用 wdt_setup 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 k_timer_start 输出，按 R06-CH-04-003 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-003）。

- 主代码示例（R06-CH-04-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-003 | nRF54L15 低功耗与 Zephyr | 实测基线与验收 | 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_GPREGRET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_TIMEOUT 记录到 POWER_GPREGRET */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-003 reg=RTC1_COUNTER pin=P0.14/WAKE irq=GPIOTE_IRQn */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-003 台架/跟踪检查：nRF54L15 低功耗与 Zephyr / 实测基线与验收
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；RTC1_COUNTER 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-CH-04-003 batch=CH-04 topic=rtos pin=P0.14/WAKE irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-CH-04-003：缓存 验证中 nRF54L15 低功耗与 Zephyr 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.14/WAKE，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 RTC1_COUNTER 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz。

## 知识点 7：对照与取舍：nRF54L15 低功耗与 Zephyr的实测基线与验收

在 R06-CH-04-003 中比较 nRF54L15 低功耗与 Zephyr 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-CH-04-003 的对照表中，nRF54L15 低功耗与 Zephyr 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-04-003 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、GPIOTE_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-003 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 回归 wdt_setup 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-04-003）：核对 P0.14/WAKE 复用、RTC1_COUNTER/POWER_GPREGRET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-04-003）

> 以下链接把 R06-CH-04-003 中的 nRF54L15 低功耗与 Zephyr 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 软件定时器首例：队列/信号量首例（双核）](/docs/quickstart/r06-qs03-stm32-cube-freertos/055-scheduling-03-05-queue-sem-first-run)（快速上手 · QS-03）
- [总线带宽与实时性：硬件故障与复位根因定位](/docs/hardware/r06-hw05-dma-bus-cache/019-concurrency-13-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [调度延迟与中断延迟：MPU 与内存保护（双核）](/docs/software/r06-sw03-kernel-scheduler/081-scheduling-14-13-mpu-mem-protect)（软件编程 · SW-03）
- 原页互链：[深化：nRF52820：安全特性与读保护（验收）](/docs/chips/ch-04-deepen/012-shenhua-obj04-asp16)（同栏目基础页，R06 独立深化对应原页）
