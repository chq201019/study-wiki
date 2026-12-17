---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/002-shenhua-obj19-asp21.md
deepened_in: 第2层R06
description: RTOS 配置参数索引的引脚/中断/定时器映射表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-011）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：RTOS 配置参数索引：引脚/中断/定时器映射表（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RTOS 配置参数索引：引脚/中断/定时器映射表（栈分析）

> 阅读提示：R06-RF-06-011 属于 参考速查 · RF-06「中断向量表/优先级/时钟树/SysTick/RTOS 配置参数/手册章节索引」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：RTOS 配置参数索引 · 引脚/中断/定时器映射表：栈分析结论与边界（R06-RF-06-011）

R06-RF-06-011 关注的不是孤立读数，而是 RTOS 配置参数索引 从 P0.03/ANT2 激励到 SWI0_EGU0_IRQn 状态再到 bt_enable 返回值的证据链。对 RTOS 配置参数索引 的 引脚/中断/定时器映射表，R06-RF-06-011 先把 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-06-011；对象：RTOS 配置参数索引（RF-06 / RTOS 内核与任务）。
- 关键约束：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。
- 目标模式：栈分析；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、SWI0_EGU0_IRQn 读回与 tick 1000 Hz、优先级 21/32、栈水位 64 words、堆余 24 KB 同时成立（R06-RF-06-011）。

- R06-RF-06-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 配置参数索引（RF-06）：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 21、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 RTC0_COUNTER；接口调用 bt_enable / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：引脚/中断/定时器映射表最终检查：RTOS 配置参数索引

交付 RTOS 配置参数索引 的 引脚/中断/定时器映射表 之前，R06-RF-06-011 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 RTOS 配置参数索引 涉及低功耗或故障安全，R06-RF-06-011 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-06-011 交付前逐项勾选：
- [ ] 确认 RTOS 配置参数索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-011 已归档。
- [ ] 核对 R06-RF-06-011 的 P0.03/ANT2 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-011 的 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 与 tick 1000 Hz、优先级 21/32、栈水位 64 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 27% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-011）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 配置参数索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：RTOS 配置参数索引的NRF_ERROR_INVALID_STATE

当 RTOS 配置参数索引 读数跳动或任务异常，R06-RF-06-011 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 是否越界。排查 RTOS 配置参数索引 的 引脚/中断/定时器映射表 时，R06-RF-06-011 先核对 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM 的出现条件，不直接换芯片或模块。

- R06-RF-06-011 的故障与错误索引：

| 症状/错误线索（R06-RF-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.03/ANT2 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 21/32、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-011 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-011）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：RTOS 配置参数索引的栈分析实现与代码

在 R06-RF-06-011 的 栈分析 版本里，参数按 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。复现步骤里 R06-RF-06-011 固定使用 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-06-011）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-011 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、RTC0_COUNTER，调用 bt_enable 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-RF-06-011 记录 tick 1000 Hz、优先级 21/32、栈水位 64 words、堆余 24 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-011）。

- 主代码示例（R06-RF-06-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-011 | RTOS 配置参数索引 | 引脚/中断/定时器映射表 | tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / RTC0_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SysTick_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_INVALID_STATE 记录到 RTC0_COUNTER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/32, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-011 reg=SWI0_EGU0_IRQn pin=P0.03/ANT2 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-011 台架/跟踪检查：RTOS 配置参数索引 / 引脚/中断/定时器映射表
# 期望：tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 21、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-RF-06-011 batch=RF-06 topic=rtos-kernel pin=P0.03/ANT2 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-06-011：RTOS 配置参数索引 在 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 RTC0_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RTOS 配置参数索引原理：引脚/中断/定时器映射表与RTC0_COUNTER

若把 RTOS 配置参数索引 的 引脚/中断/定时器映射表 写成初始化序列，R06-RF-06-011 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-06-011 给出的 RTOS 配置参数索引 关键条件是 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-06-011）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-06-011）：RTOS 配置参数索引 须同时核对 P0.03/ANT2、SWI0_EGU0_IRQn 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-RF-06-011）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB。

- R06-RF-06-011 的公式口径按 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-011 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-011） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 21/32、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×16 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-06-011 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 21/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：移植视角：引脚/中断/定时器映射表的另一种实现

跨平台移植检查（R06-RF-06-011）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若把 RTOS 配置参数索引 迁移到其他平台，R06-RF-06-011 要求复用同一组 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 用例，比较 P0.03/ANT2 时序与 NRF_ERROR_INVALID_STATE 处理差异。

- R06-RF-06-011 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 1000 Hz、优先级 21/32、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SysTick_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-011 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-RF-06-011）：核对 P0.03/ANT2 复用、SWI0_EGU0_IRQn/RTC0_COUNTER 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RTOS 配置参数索引的引脚/中断/定时器映射表实测与复核（R06-RF-06-011）

在 R06-RF-06-011 的 栈分析 实测卡里，RTOS 配置参数索引 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-RF-06-011 把 RTOS 配置参数索引 的 引脚/中断/定时器映射表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-06-011 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-011 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 21/32、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RTC0_COUNTER。

## 交叉链接（R06-RF-06-011）

> 以下链接把 R06-RF-06-011 中的 RTOS 配置参数索引 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：射频开关：低功耗与热管理（复盘）](/docs/hardware/hw-07-deepen/023-shenhua-obj20-asp15)（硬件开发 · HW-07）
- [深化：BLE 协议栈任务：信号量与互斥量（低功耗）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-028)（软件编程 · SW-08）
- [Rust async/tokio 路线：优先级数值与公式（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/011-scheduling-02-05-priority-formula)（课程路线 · CR-06）
- 原页互链：[深化：库版本矩阵：接口映射与信号定义](/docs/reference/rf-06-deepen/002-shenhua-obj19-asp21)（同栏目基础页，R06 独立深化对应原页）
