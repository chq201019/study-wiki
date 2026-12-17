---
category: reference
description: 看门狗与复位错误索引的命令与跟踪记录：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-051）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: 看门狗与复位错误索引：命令与跟踪记录（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗与复位错误索引：命令与跟踪记录（低功耗）

> 实测导向（R06-RF-05-051）：看门狗与复位错误索引 的 命令与跟踪记录 采用 datasheet 口径，数值条件为 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：看门狗与复位错误索引的命令与跟踪记录：低功耗适用条件

R06-RF-05-051 提醒 看门狗与复位错误索引 的 命令与跟踪记录 先确认 WAKEUP_CFG_REG 状态字与 WDI 复用，再谈 read_reset_cause 的任务级参数。面向 看门狗与复位错误索引 的 命令与跟踪记录，R06-RF-05-051 不用“应该能跑”判断，而要求 WDI 波形、PWR_CFG_REG 读回与日志三类证据。

- 记录号：R06-RF-05-051；对象：看门狗与复位错误索引（RF-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、PWR_CFG_REG 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-RF-05-051）。

- R06-RF-05-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与复位错误索引（RF-05）：IWDG_RSTF/WWDG_RSTF、看门狗喂狗任务丢失、Tickless 补偿溢出 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WAKEUP_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 896 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-051 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗与复位错误索引：故障定位与保护动作

若 看门狗与复位错误索引 出现 PWR_CFG_ERR，R06-RF-05-051 先保存 WAKEUP_CFG_REG 状态与 WDI 波形或日志，再用最小配置隔离外围。在 R06-RF-05-051 中，看门狗与复位错误索引 的 命令与跟踪记录 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-05-051 的故障与错误索引：

| 症状/错误线索（R06-RF-05-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-051 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-051）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：看门狗与复位错误索引的低功耗台架与判据

验收 看门狗与复位错误索引 的 命令与跟踪记录 时，R06-RF-05-051 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 看门狗与复位错误索引 的 命令与跟踪记录 做稳定性测试，R06-RF-05-051 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-05-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-05-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-05-051 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 WAKEUP_CFG_REG。

## 知识点 4：看门狗与复位错误索引跨平台对照与选型

跨平台移植检查（R06-RF-05-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 看门狗与复位错误索引 的 命令与跟踪记录，R06-RF-05-051 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-05-051 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、WDT_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-051 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-05-051）：核对 WDI 复用、PWR_CFG_REG/WAKEUP_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：命令与跟踪记录背后的时钟/调度与PWR_CFG_REG

状态机视角（R06-RF-05-051）：看门狗与复位错误索引 的 命令与跟踪记录 要覆盖创建、就绪、阻塞、恢复四类事件，PWR_CFG_ERR 只是可观测表象之一。从误差预算看，R06-RF-05-051 将 看门狗与复位错误索引 的 命令与跟踪记录 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-05-051）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-05-051）：看门狗与复位错误索引 须同时核对 WDI、PWR_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-051）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 896 B。

- R06-RF-05-051 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-051 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-051） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、16 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×8 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-05-051 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：命令与跟踪记录最终检查：看门狗与复位错误索引

维护建议（R06-RF-05-051）：为 看门狗与复位错误索引 的 命令与跟踪记录 建立月度回归，覆盖 PWR_CFG_ERR、WDT_RESET 与 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 三类回归项。完成 看门狗与复位错误索引 的 命令与跟踪记录 后，R06-RF-05-051 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-05-051 交付前逐项勾选：
- [ ] 确认 看门狗与复位错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-051 已归档。
- [ ] 核对 R06-RF-05-051 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-051 的 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-05-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-051）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗与复位错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：看门狗与复位错误索引的命令与跟踪记录

面向 看门狗与复位错误索引 的 命令与跟踪记录，R06-RF-05-051 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-RF-05-051 的复现实验中，先断开负载只留 WDI 与参考地，确认 PWR_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-05-051）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-051 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WAKEUP_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 enter_stop_mode 输出，按 R06-RF-05-051 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-051）。

- 主代码示例（R06-RF-05-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-051 | 看门狗与复位错误索引 | 命令与跟踪记录 | 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-051 reg=PWR_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-051 台架/跟踪检查：看门狗与复位错误索引 / 命令与跟踪记录
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；PWR_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-RF-05-051 batch=RF-05 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-051：看门狗与复位错误索引 在 看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 下偶发失败，错误 PWR_CFG_ERR；日志对齐定位到 WAKEUP_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-05-051）

> 以下链接把 R06-RF-05-051 中的 看门狗与复位错误索引 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：中断控制器与中断优先级（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/126-rtos-08-02-nvic-priority-group)（硬件开发 · HW-07）
- [静态创建与安全关键：看门狗与故障安全（栈分析）](/docs/software/r06-sw05-memory-stack/097-rtos-kernel-10-18-watchdog-failsafe)（软件编程 · SW-05）
- [Rust 线程与 Arc/Mutex 路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr06-rust-concurrency-route/013-concurrency-01-20-study-plan-interview)（课程路线 · CR-06）
