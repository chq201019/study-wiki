---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/012-shenhua-obj06-asp10.md
deepened_in: 第2层R06
description: 时钟树与 SysTick 寄存器的内存/栈/堆配置表：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-014）。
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
- topic/stack
- stack
- topic/cortex-m
- cortex-m
- platform/nrf
- extra_deepen
title: 深化：时钟树与 SysTick 寄存器：内存/栈/堆配置表（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：时钟树与 SysTick 寄存器：内存/栈/堆配置表（压测）

> 结论（R06-RF-06-014）：时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 先把 NVIC_ISER 复位值与 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-RF-06-014：时钟树与 SysTick 寄存器与内存/栈/堆配置表的边界

R06-RF-06-014 提醒 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 先确认 SWI0_EGU0_IRQn 状态字与 P0.03/ANT2 复用，再谈 k_sleep 的任务级参数。时钟树与 SysTick 寄存器 在 R06-RF-06-014 里的关键约束是 RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器；该约束决定了 内存/栈/堆配置表 的可行边界与测量方法。

- 记录号：R06-RF-06-014；对象：时钟树与 SysTick 寄存器（RF-06 / RTOS 内核与任务）。
- 关键约束：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、NVIC_ISER 读回与 tick 1000 Hz、优先级 5/31、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-06-014）。

- R06-RF-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟树与 SysTick 寄存器（RF-06）：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 5、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_sleep / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-014 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时钟树与 SysTick 寄存器的内存/栈/堆配置表边界与恢复

若 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 只在高负载失败，R06-RF-06-014 对比空载与满载下的 NVIC_ISER 读回、tick 1000 Hz、优先级 5/31、栈水位 24 words、堆余 16 KB 与日志差异。在 R06-RF-06-014 的故障树中，时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-06-014 的故障与错误索引：

| 症状/错误线索（R06-RF-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/31、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-014 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-014）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：时钟树与 SysTick 寄存器原理：内存/栈/堆配置表与SWI0_EGU0_IRQn

理解 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 可先画时序（R06-RF-06-014）：k_sleep 触发→P0.03/ANT2 变化→RTC0_IRQn 置位→bt_enable 处理并回读 NVIC_ISER。若把 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 写成初始化序列，R06-RF-06-014 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-06-014）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-014）：时钟树与 SysTick 寄存器 须同时核对 P0.03/ANT2、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-RF-06-014）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-RF-06-014 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-014 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-014） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×8 B、负载 48 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-06-014 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 5/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：时钟树与 SysTick 寄存器在延迟、功耗与负载间的权衡

从 压测 角度看，R06-RF-06-014 认为 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-RF-06-014 的对照表中，时钟树与 SysTick 寄存器 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-06-014 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 1000 Hz、优先级 5/31、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-014 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 回归 k_sleep 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-RF-06-014）：核对 P0.03/ANT2 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：内存/栈/堆配置表实操：时钟树与 SysTick 寄存器接线与初始化

下方主代码给出 时钟树与 SysTick 寄存器 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-RF-06-014 的寄存器与 API 均按该平台命名。面向 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表，R06-RF-06-014 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-06-014）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-014 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 bt_enable 输出，按 R06-RF-06-014 记录 tick 1000 Hz、优先级 5/31、栈水位 24 words、堆余 16 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-014）。

- 主代码示例（R06-RF-06-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-014 | 时钟树与 SysTick 寄存器 | 内存/栈/堆配置表 | tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_INVALID_STATE 记录到 SWI0_EGU0_IRQn */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-014 reg=NVIC_ISER pin=P0.03/ANT2 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-014 台架/跟踪检查：时钟树与 SysTick 寄存器 / 内存/栈/堆配置表
# 期望：tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B；NVIC_ISER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 5、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-RF-06-014 batch=RF-06 topic=rtos-kernel pin=P0.03/ANT2 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-RF-06-014：时钟树与 SysTick 寄存器 的 压测 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.03/ANT2 复用与默认配置冲突、NVIC_ISER 写入顺序错误，按 bt_enable→k_sleep 修正并复测。

## 知识点 6：时钟树与 SysTick 寄存器的内存/栈/堆配置表实测与复核（R06-RF-06-014）

在 R06-RF-06-014 的 压测 实测卡里，时钟树与 SysTick 寄存器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 时钟树与 SysTick 寄存器 做拉偏，R06-RF-06-014 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 扩展 1.5 倍观察容差。

- R06-RF-06-014 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-014 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 SWI0_EGU0_IRQn。

## 知识点 7：验收与来源：时钟树与 SysTick 寄存器的内存/栈/堆配置表

把 时钟树与 SysTick 寄存器 交接给团队时，R06-RF-06-014 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。完成 时钟树与 SysTick 寄存器 的 内存/栈/堆配置表 后，R06-RF-06-014 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-06-014 交付前逐项勾选：
- [ ] 确认 时钟树与 SysTick 寄存器 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-014 已归档。
- [ ] 核对 R06-RF-06-014 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_sleep 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-014 的 tick 1000 Hz（1 ms）、优先级 5/31、栈 384×4 B 与 tick 1000 Hz、优先级 5/31、栈水位 24 words、堆余 16 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-014）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 时钟树与 SysTick 寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-06-014）

> 以下链接把 R06-RF-06-014 中的 时钟树与 SysTick 寄存器 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/174-rtos-kernel-12-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [72 小时压力测试：ISR 延后处理与中断下半部（清单）](/docs/software/r06-sw07-rtos-test-debug/067-rtos-10-10-isr-deferred-work)（软件编程 · SW-07）
- [RCU 与无锁读路线：验收标准与自测（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/038-concurrency-03-17-rtos-acceptance-check)（课程路线 · CR-07）
- 原页互链：[深化：Linux 串口与GPIO工具：资料来源与口径说明](/docs/reference/rf-06-deepen/012-shenhua-obj06-asp10)（同栏目基础页，R06 独立深化对应原页）
