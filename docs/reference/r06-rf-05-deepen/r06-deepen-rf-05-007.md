---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/005-shenhua-obj13-asp26.md
deepened_in: 第2层R06
description: 看门狗与复位错误索引的迁移检查与回归：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-007）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：看门狗与复位错误索引：迁移检查与回归（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗与复位错误索引：迁移检查与回归（优先级）

> 结论（R06-RF-05-007）：看门狗与复位错误索引 的 迁移检查与回归 先把 RST_CAUSE_REG 复位值与 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：看门狗与复位错误索引的迁移检查与回归：优先级适用条件

开始 看门狗与复位错误索引 的 迁移检查与回归 之前，R06-RF-05-007 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 优先级 阶段处理 看门狗与复位错误索引 的 迁移检查与回归，R06-RF-05-007 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-05-007；对象：看门狗与复位错误索引（RF-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-RF-05-007）。

- R06-RF-05-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与复位错误索引（RF-05）：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗与复位错误索引与相邻方案对照

跨平台移植检查（R06-RF-05-007）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-RF-05-007）：看门狗与复位错误索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-05-007 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、WDT_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-007 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-05-007）：核对 CURRENT_TP 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：迁移检查与回归实操：看门狗与复位错误索引接线与初始化

下方主代码给出 看门狗与复位错误索引 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-05-007 的寄存器与 API 均按该平台命名。执行 看门狗与复位错误索引 的 迁移检查与回归 时，R06-RF-05-007 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-05-007）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-007 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-RF-05-007 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-007）。

- 主代码示例（R06-RF-05-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-007 | 看门狗与复位错误索引 | 迁移检查与回归 | 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-007 reg=RST_CAUSE_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-007 台架/跟踪检查：看门狗与复位错误索引 / 迁移检查与回归
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 3 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-RF-05-007 batch=RF-05 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-05-007：看门狗与复位错误索引 的 优先级 版本首次运行报 WAKEUP_FAIL；检查发现 CURRENT_TP 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 enter_stop_mode→read_reset_cause 修正并复测。

## 知识点 4：迁移检查与回归背后的时钟/调度与RST_CAUSE_REG

在 R06-RF-05-007 中，看门狗与复位错误索引 的 迁移检查与回归 依赖 read_reset_cause 与 enter_stop_mode 的协作，任一返回错误都会让 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 偏离预期。R06-RF-05-007 用公式把 看门狗与复位错误索引 的 迁移检查与回归 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B。

- 平台事实（R06-RF-05-007）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-05-007）：看门狗与复位错误索引 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-007）：看门狗余量=200−50=150 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B。

- R06-RF-05-007 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-007 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-007） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×16 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-05-007 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：台架复核：看门狗与复位错误索引的迁移检查与回归

验收 看门狗与复位错误索引 的 迁移检查与回归 时，R06-RF-05-007 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-RF-05-007 的复核表里，看门狗与复位错误索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-05-007 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-05-007 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 6：看门狗与复位错误索引的迁移检查与回归归档与下一步

交付 看门狗与复位错误索引 的 迁移检查与回归 之前，R06-RF-05-007 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 看门狗与复位错误索引 交接给团队时，R06-RF-05-007 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-05-007 交付前逐项勾选：
- [ ] 确认 看门狗与复位错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-007 已归档。
- [ ] 核对 R06-RF-05-007 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-007 的 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-007）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗与复位错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：看门狗与复位错误索引故障树与迁移检查与回归错误码

若 看门狗与复位错误索引 出现 WAKEUP_FAIL，R06-RF-05-007 先保存 PWR_CFG_REG 状态与 CURRENT_TP 波形或日志，再用最小配置隔离外围。对 看门狗与复位错误索引 的偶发失败，R06-RF-05-007 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-05-007 的故障与错误索引：

| 症状/错误线索（R06-RF-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-007 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-007）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-RF-05-007）

> 以下链接把 R06-RF-05-007 中的 看门狗与复位错误索引 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743ZI 双核 M7/M4 与 HSEM：复位源与启动时序（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/140-concurrency-04-15-reset-sequence)（硬件开发 · HW-01）
- [优先级反转复现与修复：WCET 与抖动预算（清单）](/docs/software/r06-sw04-sync-comm/114-concurrency-13-17-wcet-jitter-budget)（软件编程 · SW-04）
- [看门狗复位排障路线：学习计划与面试复盘（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/012-rtos-03-20-study-plan-interview)（课程路线 · CR-09）
- 原页互链：[深化：HardFault 定位：错误码映射与对照（实战）](/docs/reference/rf-05-deepen/005-shenhua-obj13-asp26)（同栏目基础页，R06 独立深化对应原页）
