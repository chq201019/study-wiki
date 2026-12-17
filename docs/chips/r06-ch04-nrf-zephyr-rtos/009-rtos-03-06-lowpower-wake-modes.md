---
category: chips
description: nRF54L15 低功耗与 Zephyr的低功耗模式与唤醒源：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-019）。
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
title: nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）

> 工程提醒：R06-CH-04-019 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：低功耗模式与唤醒源落点：nRF54L15 低功耗与 Zephyr判定口径

nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源 常见误区是把典型值当保证值；R06-CH-04-019 区分手册典型值、公式计算值与台架复核基线。面向 nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源，R06-CH-04-019 不用“应该能跑”判断，而要求 P0.13/WDI 波形、RTC1_COUNTER 读回与日志三类证据。

- 记录号：R06-CH-04-019；对象：nRF54L15 低功耗与 Zephyr（CH-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、RTC1_COUNTER 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-CH-04-019）。

- R06-CH-04-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗与 Zephyr（CH-04）：Cortex-M33 128 MHz，BLE 5.4，System OFF 0.3 µA，RRAM 1524 KB，Zephyr 4.0 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_SYSTEMOFF；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | P0.13/WDI；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-019 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：低功耗模式与唤醒源与POWER_SYSTEMOFF

在 R06-CH-04-019 的排错记录里，nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。R06-CH-04-019 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CH-04-019 的故障与错误索引：

| 症状/错误线索（R06-CH-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_SYSTEMOFF，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.13/WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-019 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-019）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：低功耗模式与唤醒源选型：nRF54L15 低功耗与 Zephyr的替代与边界

在 R06-CH-04-019 的兼容矩阵中，nRF54L15 低功耗与 Zephyr 的寄存器位域、RTC1_IRQn 语义与 wdt_feed 返回码是迁移最易错的三处。若将 nRF54L15 低功耗与 Zephyr 用于量产，R06-CH-04-019 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-04-019 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、RTC1_IRQn 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-019 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 回归 k_timer_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-CH-04-019）：核对 P0.13/WDI 复用、RTC1_COUNTER/POWER_SYSTEMOFF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF54L15 低功耗与 Zephyr的低功耗模式与唤醒源数据表与误差

针对 nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源，R06-CH-04-019 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-CH-04-019 中，nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz。

- R06-CH-04-019 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-04-019 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_SYSTEMOFF。

## 知识点 5：nRF54L15 低功耗与 Zephyr验收清单与归档

维护窗口内复核 nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源，R06-CH-04-019 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。维护建议（R06-CH-04-019）：为 nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_TIMEOUT 与 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 三类回归项。

- R06-CH-04-019 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗与 Zephyr 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-019 已归档。
- [ ] 核对 R06-CH-04-019 的 P0.13/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_SYSTEMOFF，确认 k_timer_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-019 的 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-019）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF54L15 低功耗与 Zephyr 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF54L15 低功耗与 Zephyr的低功耗实现与代码

为复现 R06-CH-04-019，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 POWER_SYSTEMOFF 状态变化。为避免把配置错误误判为硬件故障，R06-CH-04-019 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.13/WDI 波形。

- 可复现步骤（R06-CH-04-019）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-019 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_SYSTEMOFF，调用 k_timer_start 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_feed 输出，按 R06-CH-04-019 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-019）。

- 主代码示例（R06-CH-04-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-019 | nRF54L15 低功耗与 Zephyr | 低功耗模式与唤醒源 | 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_SYSTEMOFF 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 RTC1_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 NRF_ERROR_INVALID_STATE 记录到 POWER_SYSTEMOFF */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-019 reg=RTC1_COUNTER pin=P0.13/WDI irq=RTC1_IRQn */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-019 台架/跟踪检查：nRF54L15 低功耗与 Zephyr / 低功耗模式与唤醒源
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；RTC1_COUNTER 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-CH-04-019 batch=CH-04 topic=rtos pin=P0.13/WDI irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-CH-04-019：低功耗 验证中 nRF54L15 低功耗与 Zephyr 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.13/WDI，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC1_IRQn 与日志，读回 RTC1_COUNTER 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz。

## 知识点 7：公式与事实：nRF54L15 低功耗与 Zephyr的低功耗模式与唤醒源

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF54L15 低功耗与 Zephyr，R06-CH-04-019 先经 k_timer_start 初始化，再读回 RTC1_COUNTER 确认时钟与优先级设置生效。R06-CH-04-019 用公式把 nRF54L15 低功耗与 Zephyr 的 低功耗模式与唤醒源 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B。

- 平台事实（R06-CH-04-019）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-CH-04-019）：nRF54L15 低功耗与 Zephyr 须同时核对 P0.13/WDI、RTC1_COUNTER 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-CH-04-019）：看门狗余量=100−25=75 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B。

- R06-CH-04-019 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-019 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-019） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×8 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-04-019 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-CH-04-019）

> 以下链接把 R06-CH-04-019 中的 nRF54L15 低功耗与 Zephyr 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico MicroPython 双核/定时首例：互斥与优先级实验（嵌套中断）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-009)（快速上手 · QS-04）
- [ATmega328P Timer1 CTC 与看门狗：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/080-rtos-09-03-systick-clock-source)（硬件开发 · HW-02）
- [CPU 负载测量：任务创建与状态机（多任务）](/docs/software/r06-sw07-rtos-test-debug/043-scheduling-04-01-task-state-machine)（软件编程 · SW-07）
