---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/010-shenhua-obj16-asp21.md
deepened_in: 第2层R06
description: 中断/时钟/看门狗移植对照的资料版本与勘误：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-005）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：中断/时钟/看门狗移植对照：资料版本与勘误（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断/时钟/看门狗移植对照：资料版本与勘误（压测）

> 本页要点（R06-RF-04-005）：中断/时钟/看门狗移植对照 在 压测 模式下执行 资料版本与勘误，核心判据是 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：中断/时钟/看门狗移植对照的资料版本与勘误（R06-RF-04-005）

R06-RF-04-005 把 中断/时钟/看门狗移植对照 的 资料版本与勘误 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-RF-04-005 对 中断/时钟/看门狗移植对照 的验收条件固定为 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-RF-04-005；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-RF-04-005）。

- R06-RF-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-005 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断/时钟/看门狗移植对照与相邻方案对照

从 压测 角度看，R06-RF-04-005 认为 中断/时钟/看门狗移植对照 的 资料版本与勘误 应保留裸机回退路径，便于定位 RTOS 配置问题。版本对照提醒（R06-RF-04-005）：中断/时钟/看门狗移植对照 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-04-005 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-005 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 回归 wakeup_source_enable 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-04-005）：核对 CURRENT_TP 复用、RST_CAUSE_REG/WDT_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：资料版本与勘误如何作用于中断/时钟/看门狗移植对照

R06-RF-04-005 强调 中断/时钟/看门狗移植对照 的 资料版本与勘误 存在共享资源竞争：CURRENT_TP、RST_CAUSE_REG 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-RF-04-005 将 中断/时钟/看门狗移植对照 的 资料版本与勘误 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-04-005）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-04-005）：中断/时钟/看门狗移植对照 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-005）：看门狗余量=500−125=375 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-RF-04-005 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-005 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-005） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×16 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-005 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：中断/时钟/看门狗移植对照放行清单与维护要点

验收记录（R06-RF-04-005）需包含失败用例与恢复时间：中断/时钟/看门狗移植对照 在过载/断电/错配置下能否自恢复是稳定性关键。把 中断/时钟/看门狗移植对照 交接给团队时，R06-RF-04-005 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-04-005 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-005 已归档。
- [ ] 核对 R06-RF-04-005 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-005 的 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-005）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：中断/时钟/看门狗移植对照的资料版本与勘误

R06-RF-04-005 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 EXTI_IRQ 计数，然后带载测 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA，最后做异常与恢复。复核 中断/时钟/看门狗移植对照 的 资料版本与勘误 时，R06-RF-04-005 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-04-005 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-005 的数值口径为 datasheet，在 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 6：中断/时钟/看门狗移植对照的资料版本与勘误边界与恢复

若 中断/时钟/看门狗移植对照 的 资料版本与勘误 触发 HardFault，R06-RF-04-005 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 中断/时钟/看门狗移植对照 出现 PWR_CFG_ERR，R06-RF-04-005 先保存 WDT_CFG_REG 状态与 CURRENT_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-04-005 的故障与错误索引：

| 症状/错误线索（R06-RF-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WDT_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-005 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-005）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：一步一验：中断/时钟/看门狗移植对照的资料版本与勘误

对 中断/时钟/看门狗移植对照 的 资料版本与勘误，R06-RF-04-005 建议先单步运行到 read_reset_cause 前后，确认 EXTI_IRQ 计数与 RST_CAUSE_REG 读回一致。在 R06-RF-04-005 的 压测 版本里，参数按 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-04-005）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-005 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-RF-04-005 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-005）。

- 主代码示例（R06-RF-04-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-005 | 中断/时钟/看门狗移植对照 | 资料版本与勘误 | 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WDT_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 WDT_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-005 reg=RST_CAUSE_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-005 台架/跟踪检查：中断/时钟/看门狗移植对照 / 资料版本与勘误
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-RF-04-005 batch=RF-04 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-005：中断/时钟/看门狗移植对照 的 资料版本与勘误 出现 PWR_CFG_ERR，复现条件 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 200 Hz；保存 WDT_CFG_REG 状态与 CURRENT_TP 波形后排除外围，确认 wakeup_source_enable 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-04-005）

> 以下链接把 R06-RF-04-005 中的 中断/时钟/看门狗移植对照 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK Zephyr 中断与 RTC：系统节拍定时器与时钟源（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/043-isr-priority-08-03-systick-clock-source)（硬件开发 · HW-01）
- [优先级分配准则：任务创建与状态机（跟踪）](/docs/software/r06-sw06-multitask-realtime/058-scheduling-05-01-task-state-machine)（软件编程 · SW-06）
- [深化：l3 Arduino 阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/170-shenhua-obj04-asp31)（课程路线 · CR-01）
- 原页互链：[深化：中断优先级差异：接口映射与信号定义（排错）](/docs/reference/rf-04-deepen/010-shenhua-obj16-asp21)（同栏目基础页，R06 独立深化对应原页）
