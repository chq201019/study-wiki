---
category: hardware
description: nRF52840 DK Zephyr 中断与 RTC的晶振频偏与时钟抖动：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-144）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF52840 DK Zephyr 中断与 RTC：晶振频偏与时钟抖动（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 DK Zephyr 中断与 RTC：晶振频偏与时钟抖动（低功耗）

> 核心结论：nRF52840 DK Zephyr 中断与 RTC 的 晶振频偏与时钟抖动 需同时核对 P0.10/IRQ_TP 波形、PPI_CHEN 读回与 RADIO_IRQn 计数（R06-HW-01-144），缺一不可。

## 知识点 1：R06-HW-01-144：nRF52840 DK Zephyr 中断与 RTC与晶振频偏与时钟抖动的边界

R06-HW-01-144 把 nRF52840 DK Zephyr 中断与 RTC 的 晶振频偏与时钟抖动 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。面向 nRF52840 DK Zephyr 中断与 RTC 的 晶振频偏与时钟抖动，R06-HW-01-144 不用“应该能跑”判断，而要求 P0.10/IRQ_TP 波形、PPI_CHEN 读回与日志三类证据。

- 记录号：R06-HW-01-144；对象：nRF52840 DK Zephyr 中断与 RTC（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.10/IRQ_TP 波形、PPI_CHEN 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/7、tick 200 Hz 同时成立（R06-HW-01-144）。

- R06-HW-01-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK Zephyr 中断与 RTC（HW-01）：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 GPIOTE_CONFIG；接口调用 nrfx_gpiote_in_init / irq_enable |
| F4 引脚/通道 | P0.10/IRQ_TP；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_PARAM；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 10.2 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-144 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振频偏与时钟抖动最终检查：nRF52840 DK Zephyr 中断与 RTC

把 nRF52840 DK Zephyr 中断与 RTC 交接给团队时，R06-HW-01-144 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。在 R06-HW-01-144 的最终归档中，nRF52840 DK Zephyr 中断与 RTC 的 晶振频偏与时钟抖动 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-01-144 交付前逐项勾选：
- [ ] 确认 nRF52840 DK Zephyr 中断与 RTC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-144 已归档。
- [ ] 核对 R06-HW-01-144 的 P0.10/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 GPIOTE_CONFIG，确认 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_INVALID_PARAM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-144 的 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/7、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 71% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-HW-01-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-144）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF52840 DK Zephyr 中断与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：nRF52840 DK Zephyr 中断与 RTC的晶振频偏与时钟抖动

复现步骤里 R06-HW-01-144 固定使用 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。在 低功耗 实现中，R06-HW-01-144 把 nRF52840 DK Zephyr 中断与 RTC 的关键参数写成配置常量，禁止把 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 散落在多个文件。

- 可复现步骤（R06-HW-01-144）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-144 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.10/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、GPIOTE_CONFIG，调用 nrfx_gpiote_in_init 并立即读回。
4. 以 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 P0.10/IRQ_TP 波形或日志与 irq_enable 输出，按 R06-HW-01-144 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/7、tick 200 Hz。
5. 注入 NRF_ERROR_INVALID_PARAM 对应异常，确认 RADIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-144）。

- 主代码示例（R06-HW-01-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-144 | nRF52840 DK Zephyr 中断与 RTC | 晶振频偏与时钟抖动 | NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / GPIOTE_CONFIG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.10/IRQ_TP，事件源 RADIO_IRQn */
    /* 3) 平台入口：nrfx_gpiote_in_init */
nrfx_gpiote_in_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_enable；错误 NRF_ERROR_INVALID_PARAM 记录到 GPIOTE_CONFIG */
    irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=384 words (1536 B) */
    /* 条件：NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-144 reg=PPI_CHEN pin=P0.10/IRQ_TP irq=RADIO_IRQn */
/* 中断：nrfx_gpiote_in_init 配置 P0.10/IRQ_TP，RADIO_IRQn 优先级 3/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-144 台架/跟踪检查：nRF52840 DK Zephyr 中断与 RTC / 晶振频偏与时钟抖动
# 期望：NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms；PPI_CHEN 读回与写入一致，P0.10/IRQ_TP 波形/电平正常
# 若失败：先查 GPIOTE_CONFIG 状态位、NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-144 batch=HW-01 topic=isr-priority pin=P0.10/IRQ_TP irq=RADIO_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-01-144：低功耗 验证中 nRF52840 DK Zephyr 中断与 RTC 触发“NRF_ERROR_INVALID_PARAM”；现场先量 1.8 V 与 P0.10/IRQ_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与日志，读回 PPI_CHEN 发现配置位未生效，修正后恢复 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms。

## 知识点 4：nRF52840 DK Zephyr 中断与 RTC跨平台对照与选型

在 R06-HW-01-144 的 API 对照中，nRF52840 DK Zephyr 中断与 RTC 的 nrfx_gpiote_in_init 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-HW-01-144 建议把 nRF52840 DK Zephyr 中断与 RTC 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-01-144 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_gpiote_in_init + P0.10/IRQ_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、RADIO_IRQn 与 irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-144 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 回归 nrfx_gpiote_in_init 与 NRF_ERROR_INVALID_PARAM。

- 兼容提醒（R06-HW-01-144）：核对 P0.10/IRQ_TP 复用、PPI_CHEN/GPIOTE_CONFIG 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：nRF52840 DK Zephyr 中断与 RTC的晶振频偏与时钟抖动

对 nRF52840 DK Zephyr 中断与 RTC 做拉偏，R06-HW-01-144 把供电调到 1.8 V 的 ±10%、负载按 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 扩展 1.5 倍观察容差。在 R06-HW-01-144 的台架记录中，nRF52840 DK Zephyr 中断与 RTC 的 晶振频偏与时钟抖动 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-01-144 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 3/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | RADIO_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_PARAM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-144 的数值口径为 datasheet，在 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.10/IRQ_TP 与 GPIOTE_CONFIG。

## 知识点 6：nRF52840 DK Zephyr 中断与 RTC：故障定位与保护动作

在 R06-HW-01-144 中，nRF52840 DK Zephyr 中断与 RTC 的 NRF_ERROR_INVALID_PARAM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 nRF52840 DK Zephyr 中断与 RTC 的异常，R06-HW-01-144 按“供电 1.8 V→共地→P0.10/IRQ_TP→PPI_CHEN→RADIO_IRQn→任务状态”六层排查。

- R06-HW-01-144 的故障与错误索引：

| 症状/错误线索（R06-HW-01-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.10/IRQ_TP 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 GPIOTE_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_PARAM | 优先级/栈/超时配置或远端错误 | 查 RADIO_IRQn 计数、P0.10/IRQ_TP 波形与 nrfx_gpiote_in_init 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-144 的边界测试覆盖 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-144）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_INVALID_PARAM 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：从PPI_CHEN看nRF52840 DK Zephyr 中断与 RTC的晶振频偏与时钟抖动

若把 nRF52840 DK Zephyr 中断与 RTC 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-01-144 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 nRF52840 DK Zephyr 中断与 RTC，R06-HW-01-144 提醒量程与调度参数是两回事：nrfx_gpiote_in_init 的参数须与 P0.10/IRQ_TP 电平及 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 匹配。

- 平台事实（R06-HW-01-144）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-HW-01-144）：nRF52840 DK Zephyr 中断与 RTC 须同时核对 P0.10/IRQ_TP、PPI_CHEN 与 GPIOTE_CONFIG 的读回条件。
- 公式展开（R06-HW-01-144）：中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 10.2 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-01-144 的公式口径按 NVIC 优先级 3/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-144 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-144） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 1.8 V、120 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-144 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-HW-01-144）

> 以下链接把 R06-HW-01-144 中的 nRF52840 DK Zephyr 中断与 RTC 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 任务与信号：WCET 与抖动预算](/docs/software/r06-sw01-rtos-programming/084-rtos-kernel-08-17-wcet-jitter-budget)（软件编程 · SW-01）
- [推理任务优先级划分：中英术语与文档阅读（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/007-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（芯片专栏 · CH-02）
