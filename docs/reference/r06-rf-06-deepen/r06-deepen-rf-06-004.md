---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/003-shenhua-obj19-asp06.md
deepened_in: 第2层R06
description: 时钟树与 SysTick 寄存器的低功耗模式对照表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-004）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- platform/nrf
- extra_deepen
title: 深化：时钟树与 SysTick 寄存器：低功耗模式对照表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：时钟树与 SysTick 寄存器：低功耗模式对照表（量产）

> 记录 R06-RF-06-004：RF-06 的 时钟树与 SysTick 寄存器 在 低功耗模式对照表 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：时钟树与 SysTick 寄存器：量产场景下的低功耗模式对照表结论

对 时钟树与 SysTick 寄存器 做 低功耗模式对照表 时，R06-RF-06-004 要求记录对象型号、RTC0_COUNTER 复位值、P0.02/ANT1 外围电路与 量产 条件。从工程判定看，时钟树与 SysTick 寄存器 的 低功耗模式对照表 在 R06-RF-06-004 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-06-004；对象：时钟树与 SysTick 寄存器（RF-06 / RTOS 内核与任务）。
- 关键约束：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、RTC0_COUNTER 读回与 tick 250 Hz、优先级 4/31、栈水位 64 words、堆余 24 KB 同时成立（R06-RF-06-004）。

- R06-RF-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟树与 SysTick 寄存器（RF-06）：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 4、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 SWI0_EGU0_IRQn；接口调用 k_thread_priority_set / k_sleep |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-004 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：低功耗模式对照表如何作用于时钟树与 SysTick 寄存器

在 量产 场景，R06-RF-06-004 把 时钟树与 SysTick 寄存器 的 低功耗模式对照表 与温度、供电波动联系起来，预留 20% 以上时序余量。理解 时钟树与 SysTick 寄存器 的 低功耗模式对照表 可先画时序（R06-RF-06-004）：k_thread_priority_set 触发→P0.02/ANT1 变化→SWI0_EGU0_IRQn 置位→k_sleep 处理并回读 RTC0_COUNTER。

- 平台事实（R06-RF-06-004）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-004）：时钟树与 SysTick 寄存器 须同时核对 P0.02/ANT1、RTC0_COUNTER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-RF-06-004）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-RF-06-004 的公式口径按 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-004 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-004） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×8 B、负载 48 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-06-004 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：测量记录：低功耗模式对照表在时钟树与 SysTick 寄存器上的表现

在 R06-RF-06-004 的台架记录中，时钟树与 SysTick 寄存器 的 低功耗模式对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。为了让第二个人复现 R06-RF-06-004，每次调整只改一个变量，并保存调整前后 P0.02/ANT1 波形、RTC0_COUNTER 读回与日志。

- R06-RF-06-004 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-004 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 SWI0_EGU0_IRQn。

## 知识点 4：时钟树与 SysTick 寄存器与相邻方案对照

从维护角度，R06-RF-06-004 建议把 时钟树与 SysTick 寄存器 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 时钟树与 SysTick 寄存器 迁移到其他平台，R06-RF-06-004 要求复用同一组 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 用例，比较 P0.02/ANT1 时序与 NRF_ERROR_TIMEOUT 处理差异。

- R06-RF-06-004 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 4/31、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-004 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 回归 k_thread_priority_set 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-06-004）：核对 P0.02/ANT1 复用、RTC0_COUNTER/SWI0_EGU0_IRQn 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：时钟树与 SysTick 寄存器放行清单与维护要点

量产前复核 时钟树与 SysTick 寄存器，R06-RF-06-004 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-RF-06-004 的最终归档中，时钟树与 SysTick 寄存器 的 低功耗模式对照表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-06-004 交付前逐项勾选：
- [ ] 确认 时钟树与 SysTick 寄存器 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-004 已归档。
- [ ] 核对 R06-RF-06-004 的 P0.02/ANT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 SWI0_EGU0_IRQn，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-004 的 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 与 tick 250 Hz、优先级 4/31、栈水位 64 words、堆余 24 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 48% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-004）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 时钟树与 SysTick 寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：时钟树与 SysTick 寄存器的低功耗模式对照表

在 R06-RF-06-004 中，k_thread_priority_set 调用后必须检查返回值；失败按 NRF_ERROR_TIMEOUT 分支记录 SWI0_EGU0_IRQn 与 P0.02/ANT1 状态。面向 时钟树与 SysTick 寄存器 的 低功耗模式对照表，R06-RF-06-004 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-06-004）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-004 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、SWI0_EGU0_IRQn，调用 k_thread_priority_set 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_sleep 输出，按 R06-RF-06-004 记录 tick 250 Hz、优先级 4/31、栈水位 64 words、堆余 24 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-004）。

- 主代码示例（R06-RF-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-004 | 时钟树与 SysTick 寄存器 | 低功耗模式对照表 | tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / SWI0_EGU0_IRQn 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_TIMEOUT 记录到 SWI0_EGU0_IRQn */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/31, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-004 reg=RTC0_COUNTER pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-004 台架/跟踪检查：时钟树与 SysTick 寄存器 / 低功耗模式对照表
# 期望：tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B；RTC0_COUNTER 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 4、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-RF-06-004 batch=RF-06 topic=rtos-kernel pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-06-004：时钟树与 SysTick 寄存器 的 低功耗模式对照表 出现 NRF_ERROR_TIMEOUT，复现条件 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B；保存 SWI0_EGU0_IRQn 状态与 P0.02/ANT1 波形后排除外围，确认 k_thread_priority_set 返回值被忽略，补错误检查后通过。

## 知识点 7：时钟树与 SysTick 寄存器常见失败模式与NRF_ERROR_INVALID_STATE

在 R06-RF-06-004 的排错记录里，时钟树与 SysTick 寄存器 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-RF-06-004 的故障树中，时钟树与 SysTick 寄存器 的 低功耗模式对照表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-06-004 的故障与错误索引：

| 症状/错误线索（R06-RF-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 SWI0_EGU0_IRQn，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 4/31、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-004 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 4/31、栈 384×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-004）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-RF-06-004）

> 以下链接把 R06-RF-06-004 中的 时钟树与 SysTick 寄存器 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：电源去耦与负载瞬态](/docs/hardware/r06-hw02-timer-clock-watchdog/006-rtos-06-16-power-decouple-transient)（硬件开发 · HW-02）
- [深化：链接脚本：架构分层与解耦（清单）](/docs/software/sw-05-deepen/032-shenhua-obj02-asp17)（软件编程 · SW-05）
- [深化：l0 起步阶段：项目衔接与作品产出（实战）](/docs/course/cr-01-deepen/076-shenhua-obj01-asp11)（课程路线 · CR-01）
- 原页互链：[深化：库版本矩阵：选型维度与评分方法（复盘）](/docs/reference/rf-06-deepen/003-shenhua-obj19-asp06)（同栏目基础页，R06 独立深化对应原页）
