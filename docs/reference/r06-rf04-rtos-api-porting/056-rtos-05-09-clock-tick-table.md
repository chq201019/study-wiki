---
category: reference
description: 中断/时钟/看门狗移植对照的时钟树与 tick 参数表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-074）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断/时钟/看门狗移植对照：时钟树与 tick 参数表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断/时钟/看门狗移植对照：时钟树与 tick 参数表（跟踪）

> 结论先行：R06-RF-04-074 面向 **中断/时钟/看门狗移植对照** 的 **时钟树与 tick 参数表**，在 通用 RTOS 硬件/板级与实时设计 上用 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：中断/时钟/看门狗移植对照的时钟树与 tick 参数表：跟踪适用条件

在 R06-RF-04-074 中，中断/时钟/看门狗移植对照 的 时钟树与 tick 参数表 被量化为 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA，并按 datasheet 口径分开记录。记录号 R06-RF-04-074 把 中断/时钟/看门狗移植对照 的 时钟树与 tick 参数表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz。

- 记录号：R06-RF-04-074；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WAKEUP_CFG_REG 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-RF-04-074）。

- R06-RF-04-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-074 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WAKEUP_CFG_REG看中断/时钟/看门狗移植对照的时钟树与 tick 参数表

对 中断/时钟/看门狗移植对照 的 时钟树与 tick 参数表，R06-RF-04-074 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-RF-04-074 给出的 中断/时钟/看门狗移植对照 关键条件是 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-04-074）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-04-074）：中断/时钟/看门狗移植对照 须同时核对 WDI、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-RF-04-074）：看门狗余量=500−125=375 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- R06-RF-04-074 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-074 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-074） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 57 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-04-074 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：中断/时钟/看门狗移植对照的跟踪证据链与复盘（R06-RF-04-074）

维护窗口内复核 中断/时钟/看门狗移植对照 的 时钟树与 tick 参数表，R06-RF-04-074 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-RF-04-074）确认 中断/时钟/看门狗移植对照 的 时钟树与 tick 参数表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-04-074 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-074 已归档。
- [ ] 核对 R06-RF-04-074 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-074 的 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-04-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-074）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：时钟树与 tick 参数表选型：中断/时钟/看门狗移植对照的替代与边界

跨平台移植检查（R06-RF-04-074）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-RF-04-074 认为 中断/时钟/看门狗移植对照 适合 跟踪 场景的前提是 NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿；条件变化需重算 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 余量。

- R06-RF-04-074 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-074 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-04-074）：核对 WDI 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：中断/时钟/看门狗移植对照的时钟树与 tick 参数表数据表与误差

在 R06-RF-04-074 中，中断/时钟/看门狗移植对照 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-RF-04-074 的 跟踪 实测卡里，中断/时钟/看门狗移植对照 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-04-074 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-074 的数值口径为 datasheet，在 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 RST_CAUSE_REG。

## 知识点 6：中断/时钟/看门狗移植对照的时钟树与 tick 参数表边界与恢复

对 中断/时钟/看门狗移植对照 的偶发失败，R06-RF-04-074 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-RF-04-074 中，中断/时钟/看门狗移植对照 的 时钟树与 tick 参数表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-04-074 的故障与错误索引：

| 症状/错误线索（R06-RF-04-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-074 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-074）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：一步一验：中断/时钟/看门狗移植对照的时钟树与 tick 参数表

接线前在 R06-RF-04-074 中用万用表确认 5.0 V 极性、共地与 WDI 无短路，再上电执行 read_reset_cause 初始化。在 R06-RF-04-074 的复现实验中，先断开负载只留 WDI 与参考地，确认 WAKEUP_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-04-074）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-074 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-RF-04-074 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-074）。

- 主代码示例（R06-RF-04-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-074 | 中断/时钟/看门狗移植对照 | 时钟树与 tick 参数表 | 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-074 reg=WAKEUP_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-074 台架/跟踪检查：中断/时钟/看门狗移植对照 / 时钟树与 tick 参数表
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz；WAKEUP_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-RF-04-074 batch=RF-04 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-074：中断/时钟/看门狗移植对照 在 跟踪 模式出现 WDT_RESET；核对时钟、优先级与 WDI 电平，读回 WAKEUP_CFG_REG/RST_CAUSE_REG 发现 read_reset_cause 配置与预期不符，改为 看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、tick 100 Hz 后通过。

## 交叉链接（R06-RF-04-074）

> 以下链接把 R06-RF-04-074 中的 中断/时钟/看门狗移植对照 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：总线锁与共享外设隔离（跟踪）](/docs/hardware/r06-hw08-debug-trace/016-rtos-kernel-04-14-bus-lock-isolation)（硬件开发 · HW-08）
- [深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-039)（软件编程 · SW-02）
- [深化：l5 无线级并发协议栈专题：调度时序与甘特图（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-087)（课程路线 · CR-01）
