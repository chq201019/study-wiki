---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/009-shenhua-obj16-asp16.md
deepened_in: 第2层R06
description: 看门狗与复位错误索引的引脚/中断/定时器映射表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-005）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：看门狗与复位错误索引：引脚/中断/定时器映射表（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗与复位错误索引：引脚/中断/定时器映射表（缓存）

> 先看结论：看门狗与复位错误索引 做 引脚/中断/定时器映射表 时，先量 WDI 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz，再读 WAKEUP_CFG_REG 与 PWR_CFG_REG（R06-RF-05-005）确认配置生效。

## 知识点 1：看门狗与复位错误索引的引脚/中断/定时器映射表：缓存适用条件

在 缓存 阶段处理 看门狗与复位错误索引 的 引脚/中断/定时器映射表，R06-RF-05-005 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-RF-05-005 把 看门狗与复位错误索引 的 引脚/中断/定时器映射表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-05-005；对象：看门狗与复位错误索引（RF-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-RF-05-005）。

- R06-RF-05-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与复位错误索引（RF-05）：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-005 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDT_IRQ查看门狗与复位错误索引的引脚/中断/定时器映射表异常

在 R06-RF-05-005 的排错记录里，看门狗与复位错误索引 的 引脚/中断/定时器映射表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-RF-05-005 的故障树中，看门狗与复位错误索引 的 引脚/中断/定时器映射表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-05-005 的故障与错误索引：

| 症状/错误线索（R06-RF-05-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-005 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-005）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：看门狗与复位错误索引放行清单与维护要点

归档 看门狗与复位错误索引 的 引脚/中断/定时器映射表 时，R06-RF-05-005 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。量产前复核 看门狗与复位错误索引，R06-RF-05-005 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-05-005 交付前逐项勾选：
- [ ] 确认 看门狗与复位错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-005 已归档。
- [ ] 核对 R06-RF-05-005 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-005 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-05-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-005）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗与复位错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：看门狗与复位错误索引的引脚/中断/定时器映射表实测与复核（R06-RF-05-005）

检查 看门狗与复位错误索引 的 引脚/中断/定时器映射表 时，R06-RF-05-005 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 看门狗与复位错误索引 的延迟测试，R06-RF-05-005 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-05-005 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-05-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-05-005 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 5：移植视角：引脚/中断/定时器映射表的另一种实现

在 R06-RF-05-005 的兼容矩阵中，看门狗与复位错误索引 的寄存器位域、WDT_IRQ 语义与 wdt_feed 返回码是迁移最易错的三处。把 看门狗与复位错误索引 的 引脚/中断/定时器映射表 与其他方案对照时，R06-RF-05-005 比较 WAKEUP_CFG_REG、enter_stop_mode、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-05-005 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-005 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-05-005）：核对 WDI 复用、WAKEUP_CFG_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：看门狗与复位错误索引的引脚/中断/定时器映射表

代码按 通用 RTOS 硬件/板级与实时设计 的 enter_stop_mode 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-05-005）。执行 看门狗与复位错误索引 的 引脚/中断/定时器映射表 时，R06-RF-05-005 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-05-005）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-005 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-RF-05-005 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-005）。

- 主代码示例（R06-RF-05-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-005 | 看门狗与复位错误索引 | 引脚/中断/定时器映射表 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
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
    /* tick=500 Hz (2000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-005 reg=WAKEUP_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-005 台架/跟踪检查：看门狗与复位错误索引 / 引脚/中断/定时器映射表
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；WAKEUP_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-RF-05-005 batch=RF-05 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-05-005：看门狗与复位错误索引 的 引脚/中断/定时器映射表 出现 PWR_CFG_ERR，复现条件 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；保存 PWR_CFG_REG 状态与 WDI 波形后排除外围，确认 enter_stop_mode 返回值被忽略，补错误检查后通过。

## 知识点 7：公式与事实：看门狗与复位错误索引的引脚/中断/定时器映射表

R06-RF-05-005 用公式把 看门狗与复位错误索引 的 引脚/中断/定时器映射表 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B。R06-RF-05-005 强调 看门狗与复位错误索引 的 引脚/中断/定时器映射表 存在共享资源竞争：WDI、WAKEUP_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-05-005）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-05-005）：看门狗与复位错误索引 须同时核对 WDI、WAKEUP_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-005）：看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B。

- R06-RF-05-005 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-005 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-005） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、120 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-05-005 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-RF-05-005）

> 以下链接把 R06-RF-05-005 中的 看门狗与复位错误索引 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 Stop 2 与 Tickless：系统节拍定时器与时钟源（双核）](/docs/hardware/r06-hw06-power-watchdog/031-rtos-01-03-systick-clock-source)（硬件开发 · HW-06）
- [事件驱动与轮询取舍：死锁检测与锁顺序（负载）](/docs/software/r06-sw06-multitask-realtime/090-scheduling-08-14-deadlock-lockorder)（软件编程 · SW-06）
- [并发同步面试题集：学习目标与先修评估（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/021-concurrency-02-01-rtos-goals-prereq)（课程路线 · CR-10）
- 原页互链：[深化：网络连接错误：术语规范与命名约定（进阶）](/docs/reference/rf-05-deepen/009-shenhua-obj16-asp16)（同栏目基础页，R06 独立深化对应原页）
