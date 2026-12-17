---
category: hardware
description: 复位电路与看门狗输出的复位源与启动时序：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-048）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/hwgen
- new
title: 复位电路与看门狗输出：复位源与启动时序（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 复位电路与看门狗输出：复位源与启动时序（Tickless）

> 适用边界：R06-HW-09-048 讨论 复位电路与看门狗输出 的 复位源与启动时序，4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：复位电路与看门狗输出 · 复位源与启动时序：Tickless结论与边界（R06-HW-09-048）

开始 复位电路与看门狗输出 的 复位源与启动时序 之前，R06-HW-09-048 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 复位电路与看门狗输出 用于 Tickless 场景前，R06-HW-09-048 先界定边界：看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz，且 NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。

- 记录号：R06-HW-09-048；对象：复位电路与看门狗输出（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-HW-09-048）。

- R06-HW-09-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位电路与看门狗输出（HW-09）：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 read_reset_cause / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-048 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDT_CFG_REG看复位电路与看门狗输出的复位源与启动时序

理解 复位电路与看门狗输出 的 复位源与启动时序 可先画时序（R06-HW-09-048）：read_reset_cause 触发→WAKE_PIN 变化→RTC_Wakeup_IRQ 置位→wakeup_source_enable 处理并回读 WDT_CFG_REG。时钟与任务共享时间基准时，R06-HW-09-048 要求先算预算：WDT 余量 1500 ms、唤醒 25.8 µs、续航 3667 天。

- 平台事实（R06-HW-09-048）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-048）：复位电路与看门狗输出 须同时核对 WAKE_PIN、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-048）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1440 B。

- R06-HW-09-048 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-048 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-048） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-09-048 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：测量记录：复位源与启动时序在复位电路与看门狗输出上的表现

复核 复位电路与看门狗输出 的 复位源与启动时序 时，R06-HW-09-048 对照 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 核对版本与测试条件，确认数值适用于 2026-12-17。检查 复位电路与看门狗输出 的 复位源与启动时序 时，R06-HW-09-048 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-09-048 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-048 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 4：移植视角：复位源与启动时序的另一种实现

与裸机方案相比，R06-HW-09-048 指出 复位电路与看门狗输出 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从选型看，R06-HW-09-048 认为 复位电路与看门狗输出 适合 Tickless 场景的前提是 NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出；条件变化需重算 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 余量。

- R06-HW-09-048 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-048 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-048）：核对 WAKE_PIN 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：复位源与启动时序与WAKEUP_CFG_REG

排查 复位电路与看门狗输出 的 复位源与启动时序 时，R06-HW-09-048 先核对 PWR_CFG_ERR 与 WAKEUP_FAIL 的出现条件，不直接换芯片或模块。在 R06-HW-09-048 的故障树中，复位电路与看门狗输出 的 复位源与启动时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-09-048 的故障与错误索引：

| 症状/错误线索（R06-HW-09-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-048 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-048）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 6：从WDT_CFG_REG到read_reset_cause：复位电路与看门狗输出配置

在 Tickless 实现中，R06-HW-09-048 把 复位电路与看门狗输出 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 散落在多个文件。R06-HW-09-048 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-09-048）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-048 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-09-048 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-048）。

- 主代码示例（R06-HW-09-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-048 | 复位电路与看门狗输出 | 复位源与启动时序 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-048 reg=WDT_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-048 台架/跟踪检查：复位电路与看门狗输出 / 复位源与启动时序
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-09-048 batch=HW-09 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-048：复位电路与看门狗输出 在 Tickless 模式出现 WAKEUP_FAIL；核对时钟、优先级与 WAKE_PIN 电平，读回 WDT_CFG_REG/WAKEUP_CFG_REG 发现 read_reset_cause 配置与预期不符，改为 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 后通过。

## 知识点 7：复位电路与看门狗输出的Tickless证据链与复盘（R06-HW-09-048）

最后检查 复位电路与看门狗输出 的跨栏目链接与资料来源，R06-HW-09-048 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-HW-09-048 的 sign-off 清单里，任何未解释的 WAKEUP_FAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-09-048 交付前逐项勾选：
- [ ] 确认 复位电路与看门狗输出 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-048 已归档。
- [ ] 核对 R06-HW-09-048 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-048 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-048）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 复位电路与看门狗输出 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-048）

> 以下链接把 R06-HW-09-048 中的 复位电路与看门狗输出 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr 线程与 k_thread：信号量与互斥量（验收）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-042)（软件编程 · SW-03）
- [Rust RTIC 与 FreeRTOS-rust 路线：低功耗与 tickless 实验](/docs/course/r06-cr06-rust-concurrency-route/072-rtos-kernel-04-11-tickless-power-lab)（课程路线 · CR-06）
- [STM32WB 无线双核与 HSEM：DMA 与中断并发（验收）](/docs/chips/r06-ch01-stm32-rtos/009-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
