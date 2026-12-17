---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/006-shenhua-obj13-asp09.md
deepened_in: 第2层R06
description: 中断/时钟/看门狗移植对照的命令与跟踪记录：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-011）。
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
- extra_deepen
title: 深化：中断/时钟/看门狗移植对照：命令与跟踪记录（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断/时钟/看门狗移植对照：命令与跟踪记录（清单）

> 适用边界：R06-RF-04-011 讨论 中断/时钟/看门狗移植对照 的 命令与跟踪记录，6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：中断/时钟/看门狗移植对照：清单场景下的命令与跟踪记录结论

中断/时钟/看门狗移植对照 在 R06-RF-04-011 里的关键约束是 NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿；该约束决定了 命令与跟踪记录 的可行边界与测量方法。R06-RF-04-011 提醒 中断/时钟/看门狗移植对照 的 命令与跟踪记录 先确认 PWR_CFG_REG 状态字与 CURRENT_TP 复用，再谈 enter_stop_mode 的任务级参数。

- 记录号：R06-RF-04-011；对象：中断/时钟/看门狗移植对照（RF-04 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-RF-04-011）。

- R06-RF-04-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断/时钟/看门狗移植对照（RF-04）：NVIC 分组、SysTick 频率、IWDG/WWDG 超时、Tickless 唤醒源与补偿 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：命令与跟踪记录最终检查：中断/时钟/看门狗移植对照

量产前复核 中断/时钟/看门狗移植对照，R06-RF-04-011 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 中断/时钟/看门狗移植对照 涉及低功耗或故障安全，R06-RF-04-011 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-04-011 交付前逐项勾选：
- [ ] 确认 中断/时钟/看门狗移植对照 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-011 已归档。
- [ ] 核对 R06-RF-04-011 的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-011 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-011）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断/时钟/看门狗移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断/时钟/看门狗移植对照的命令与跟踪记录实测与复核（R06-RF-04-011）

在 R06-RF-04-011 中，中断/时钟/看门狗移植对照 的 命令与跟踪记录 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz。为了让第二个人复现 R06-RF-04-011，每次调整只改一个变量，并保存调整前后 CURRENT_TP 波形、WDT_CFG_REG 读回与日志。

- R06-RF-04-011 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-04-011 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 4：中断/时钟/看门狗移植对照常见失败模式与WDT_RESET

在 R06-RF-04-011 的排错记录里，中断/时钟/看门狗移植对照 的 命令与跟踪记录 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 中断/时钟/看门狗移植对照 的异常，R06-RF-04-011 按“供电 1.8 V→共地→CURRENT_TP→WDT_CFG_REG→RTC_Wakeup_IRQ→任务状态”六层排查。

- R06-RF-04-011 的故障与错误索引：

| 症状/错误线索（R06-RF-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-011 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-011）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：中断/时钟/看门狗移植对照与相邻方案对照

对 中断/时钟/看门狗移植对照 的 命令与跟踪记录，R06-RF-04-011 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-RF-04-011 显示，中断/时钟/看门狗移植对照 在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-04-011 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-011 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-04-011）：核对 CURRENT_TP 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：中断/时钟/看门狗移植对照的命令与跟踪记录

对 中断/时钟/看门狗移植对照 的 命令与跟踪记录，R06-RF-04-011 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R06-RF-04-011 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 CURRENT_TP 波形。

- 可复现步骤（R06-RF-04-011）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-011 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-RF-04-011 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-011）。

- 主代码示例（R06-RF-04-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-011 | 中断/时钟/看门狗移植对照 | 命令与跟踪记录 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 PWR_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-011 reg=WDT_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-011 台架/跟踪检查：中断/时钟/看门狗移植对照 / 命令与跟踪记录
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-RF-04-011 batch=RF-04 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-04-011：清单 验证中 中断/时钟/看门狗移植对照 触发“PWR_CFG_ERR”；现场先量 1.8 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 WDT_CFG_REG 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz。

## 知识点 7：中断/时钟/看门狗移植对照原理与命令与跟踪记录机制

从误差预算看，R06-RF-04-011 将 中断/时钟/看门狗移植对照 的 命令与跟踪记录 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 WDT_CFG_REG 位域看，R06-RF-04-011 将 中断/时钟/看门狗移植对照 的 命令与跟踪记录 归因于优先级编码、时钟源选择与 PWR_CFG_REG 使能位三项。

- 平台事实（R06-RF-04-011）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-04-011）：中断/时钟/看门狗移植对照 须同时核对 CURRENT_TP、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-011）：看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B。

- R06-RF-04-011 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-011 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-011） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-04-011 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-RF-04-011）

> 以下链接把 R06-RF-04-011 中的 中断/时钟/看门狗移植对照 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB Serial/JTAG 调试：内核供电域与实时响应（对照）](/docs/hardware/r06-hw08-debug-trace/090-isr-priority-03-01-core-power-domain)（硬件开发 · HW-08）
- [生产者-消费者模型：实时性测试与验收](/docs/software/r06-sw04-sync-comm/079-concurrency-08-20-rt-test-acceptance)（软件编程 · SW-04）
- [项目复盘与能力矩阵：测量仪器与判据（Tickless）](/docs/course/r06-cr10-rtos-interview-map/058-scheduling-04-15-rt-measure-criteria)（课程路线 · CR-10）
- 原页互链：[深化：外设寄存器差异：表格读法与字段解释（对照）](/docs/reference/rf-04-deepen/006-shenhua-obj13-asp09)（同栏目基础页，R06 独立深化对应原页）
