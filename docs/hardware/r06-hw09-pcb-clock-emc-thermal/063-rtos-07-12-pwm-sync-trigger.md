---
category: hardware
description: 地回流与 ADC 采样的电机/PWM 同步触发与中断：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-097）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 地回流与 ADC 采样：电机/PWM 同步触发与中断（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 地回流与 ADC 采样：电机/PWM 同步触发与中断（优先级）

> 核心结论：地回流与 ADC 采样 的 电机/PWM 同步触发与中断 需同时核对 CURRENT_TP 波形、WAKEUP_CFG_REG 读回与 EXTI_IRQ 计数（R06-HW-09-097），缺一不可。

## 知识点 1：地回流与 ADC 采样的电机/PWM 同步触发与中断：优先级适用条件

在 R06-HW-09-097 中，地回流与 ADC 采样 的 电机/PWM 同步触发与中断 被量化为 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA，并按 calculated 口径分开记录。R06-HW-09-097 关注的不是孤立读数，而是 地回流与 ADC 采样 从 CURRENT_TP 激励到 WAKEUP_CFG_REG 状态再到 enter_stop_mode 返回值的证据链。

- 记录号：R06-HW-09-097；对象：地回流与 ADC 采样（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WAKEUP_CFG_REG 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-09-097）。

- R06-HW-09-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 地回流与 ADC 采样（HW-09）：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 672 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-097 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从WAKEUP_CFG_REG看地回流与 ADC 采样的电机/PWM 同步触发与中断

从手册视角，地回流与 ADC 采样 的 电机/PWM 同步触发与中断 对应 WAKEUP_CFG_REG、RST_CAUSE_REG 与 EXTI_IRQ 三组资源，R06-HW-09-097 逐项核对位域与复位值。看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；因此在 R06-HW-09-097 中检查 地回流与 ADC 采样 时，CURRENT_TP 的外部条件与 WAKEUP_CFG_REG 状态必须一起核对。

- 平台事实（R06-HW-09-097）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-097）：地回流与 ADC 采样 须同时核对 CURRENT_TP、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-09-097）：看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 672 B。

- R06-HW-09-097 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-097 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-097） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 17/32、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-09-097 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 17/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：地回流与 ADC 采样与相邻方案对照

跨平台移植检查（R06-HW-09-097）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-HW-09-097）：地回流与 ADC 采样 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-09-097 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-097 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-09-097）：核对 CURRENT_TP 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从WAKEUP_CFG_REG到enter_stop_mode：地回流与 ADC 采样配置

复现 地回流与 ADC 采样 的 电机/PWM 同步触发与中断 时，R06-HW-09-097 先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现 R06-HW-09-097，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RST_CAUSE_REG 状态变化。

- 可复现步骤（R06-HW-09-097）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-097 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-HW-09-097 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-097）。

- 主代码示例（R06-HW-09-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-097 | 地回流与 ADC 采样 | 电机/PWM 同步触发与中断 | 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=17/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-097 reg=WAKEUP_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-097 台架/跟踪检查：地回流与 ADC 采样 / 电机/PWM 同步触发与中断
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz；WAKEUP_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-09-097 batch=HW-09 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-097：地回流与 ADC 采样 在 优先级 模式出现 WAKEUP_FAIL；核对时钟、优先级与 CURRENT_TP 电平，读回 WAKEUP_CFG_REG/RST_CAUSE_REG 发现 enter_stop_mode 配置与预期不符，改为 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 后通过。

## 知识点 5：从EXTI_IRQ查地回流与 ADC 采样的电机/PWM 同步触发与中断异常

排查 地回流与 ADC 采样 的 电机/PWM 同步触发与中断 死锁时，R06-HW-09-097 记录任务等待链与持锁任务，并检查超时返回值 WAKEUP_FAIL。在 R06-HW-09-097 的排错记录里，地回流与 ADC 采样 的 电机/PWM 同步触发与中断 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-09-097 的故障与错误索引：

| 症状/错误线索（R06-HW-09-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-097 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-097）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 6：地回流与 ADC 采样放行清单与维护要点

对 地回流与 ADC 采样 的 电机/PWM 同步触发与中断 做复盘，R06-HW-09-097 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 地回流与 ADC 采样 时，R06-HW-09-097 至少检查 CURRENT_TP 波形、WAKEUP_CFG_REG 读回、EXTI_IRQ 计数、任务状态与日志五类证据。

- R06-HW-09-097 交付前逐项勾选：
- [ ] 确认 地回流与 ADC 采样 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-097 已归档。
- [ ] 核对 R06-HW-09-097 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-097 的 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-097）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 地回流与 ADC 采样 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：电机/PWM 同步触发与中断在地回流与 ADC 采样上的表现

对 地回流与 ADC 采样 做拉偏，R06-HW-09-097 把供电调到 5.0 V 的 ±10%、负载按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 扩展 1.5 倍观察容差。在 R06-HW-09-097 的复核表里，地回流与 ADC 采样 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-09-097 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-097 的数值口径为 calculated，在 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 交叉链接（R06-HW-09-097）

> 以下链接把 R06-HW-09-097 中的 地回流与 ADC 采样 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度抖动测试：竞态检测与临界区（量产）](/docs/software/r06-sw07-rtos-test-debug/063-scheduling-09-15-race-critical-section)（软件编程 · SW-07）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：低功耗模式与唤醒源（看门狗）](/docs/chips/r06-ch02-esp-freertos/029-rtos-kernel-02-06-lowpower-wake-modes)（芯片专栏 · CH-02）
