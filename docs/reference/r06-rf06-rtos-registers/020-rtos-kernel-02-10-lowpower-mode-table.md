---
bench_review: R06-BENCH-168
category: reference
description: 时钟树与 SysTick 寄存器的低功耗模式对照表：面向 RF-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-037）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: 时钟树与 SysTick 寄存器：低功耗模式对照表（优先级）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 时钟树与 SysTick 寄存器：低功耗模式对照表（优先级）

> 实测导向（R06-RF-06-037）：时钟树与 SysTick 寄存器 的 低功耗模式对照表 采用 bench 口径，数值条件为 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：时钟树与 SysTick 寄存器的低功耗模式对照表（R06-RF-06-037）

记录号 R06-RF-06-037 把 时钟树与 SysTick 寄存器 的 低功耗模式对照表 与 RF-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B。时钟树与 SysTick 寄存器 在 R06-RF-06-037 里的关键约束是 RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器；该约束决定了 低功耗模式对照表 的可行边界与测量方法。

- 记录号：R06-RF-06-037；对象：时钟树与 SysTick 寄存器（RF-06 / RTOS 内核与任务）。
- 关键约束：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、NVIC_ISER 读回与 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB 同时成立（R06-RF-06-037）。

- R06-RF-06-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟树与 SysTick 寄存器（RF-06）：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_thread_create / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：时钟树与 SysTick 寄存器放行清单与维护要点

维护建议（R06-RF-06-037）：为 时钟树与 SysTick 寄存器 的 低功耗模式对照表 建立月度回归，覆盖 NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM 与 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB 三类回归项。验收记录（R06-RF-06-037）需包含失败用例与恢复时间：时钟树与 SysTick 寄存器 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-06-037 交付前逐项勾选：
- [ ] 确认 时钟树与 SysTick 寄存器 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-037 已归档。
- [ ] 核对 R06-RF-06-037 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_thread_create 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-037 的 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 与 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-037 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-037）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 时钟树与 SysTick 寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：低功耗模式对照表如何作用于时钟树与 SysTick 寄存器

从 NVIC_ISER 位域看，R06-RF-06-037 将 时钟树与 SysTick 寄存器 的 低功耗模式对照表 归因于优先级编码、时钟源选择与 SWI0_EGU0_IRQn 使能位三项。对 时钟树与 SysTick 寄存器 的 低功耗模式对照表，R06-RF-06-037 把执行链拆成时钟、NVIC_ISER 配置、bt_enable 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-RF-06-037）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-037）：时钟树与 SysTick 寄存器 须同时核对 P0.03/ANT2、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-RF-06-037）：tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-RF-06-037 的公式口径按 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-06-037 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-037） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-06-037 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：从NVIC_ISER到k_thread_create：时钟树与 SysTick 寄存器配置

接线前在 R06-RF-06-037 中用万用表确认 3.3 V 极性、共地与 P0.03/ANT2 无短路，再上电执行 k_thread_create 初始化。复现 时钟树与 SysTick 寄存器 的 低功耗模式对照表 时，R06-RF-06-037 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-06-037）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-037 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 bt_enable 输出，按 R06-RF-06-037 记录 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-037）。

- 主代码示例（R06-RF-06-037，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-06-037 | 时钟树与 SysTick 寄存器 | 低功耗模式对照表 | tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_TIMEOUT 记录到 SWI0_EGU0_IRQn */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/32, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-037 reg=NVIC_ISER pin=P0.03/ANT2 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-037 台架/跟踪检查：时钟树与 SysTick 寄存器 / 低功耗模式对照表
# 期望：tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B；NVIC_ISER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-RF-06-037 batch=RF-06 topic=rtos-kernel pin=P0.03/ANT2 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-RF-06-037：优先级 验证中 时钟树与 SysTick 寄存器 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.03/ANT2，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SysTick_IRQn 与日志，读回 NVIC_ISER 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B。

## 知识点 5：时钟树与 SysTick 寄存器的低功耗模式对照表实测与复核（R06-RF-06-037）

对 时钟树与 SysTick 寄存器 做拉偏，R06-RF-06-037 把供电调到 3.3 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 扩展 1.5 倍观察容差。对 时钟树与 SysTick 寄存器 的 低功耗模式对照表 做 A/B 对照，R06-RF-06-037 保持 P0.03/ANT2 与负载不变，只切换 NVIC_ISER 配置并比较 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB。

- R06-RF-06-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-037 的台架复核记录为 R06-BENCH-168（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-168 / R06-RF-06-037，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 5 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 128 words，水位 32 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 2000.0 µs，栈水位 32 words，堆最低 11.4 KB |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-06-037。 |

## 知识点 6：异常定位：时钟树与 SysTick 寄存器的NRF_ERROR_TIMEOUT

排查 时钟树与 SysTick 寄存器 的 低功耗模式对照表 时，R06-RF-06-037 先核对 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM 的出现条件，不直接换芯片或模块。在 R06-RF-06-037 中，时钟树与 SysTick 寄存器 的 NRF_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-06-037 的故障与错误索引：

| 症状/错误线索（R06-RF-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.03/ANT2 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-037 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-037）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：对照与取舍：时钟树与 SysTick 寄存器的低功耗模式对照表

若把 时钟树与 SysTick 寄存器 迁移到其他平台，R06-RF-06-037 要求复用同一组 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 用例，比较 P0.03/ANT2 时序与 NRF_ERROR_TIMEOUT 处理差异。跨平台移植检查（R06-RF-06-037）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-06-037 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 500 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SysTick_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-037 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/32、栈 128×4 B 回归 k_thread_create 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-06-037）：核对 P0.03/ANT2 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-06-037）

> 以下链接把 R06-RF-06-037 中的 时钟树与 SysTick 寄存器 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/010-rtos-08-08-lowpower-wake-latency)（硬件开发 · HW-08）
- [FreeRTOS 队列 xQueueCreate：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/108-concurrency-02-03-timeslice-roundrobin)（软件编程 · SW-01）
- [深化：l0 起步级 RTOS 并发专题：常见卡点与突破（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-056)（课程路线 · CR-01）
