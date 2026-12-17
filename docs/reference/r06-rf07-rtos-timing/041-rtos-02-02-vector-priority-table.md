---
category: reference
description: PWM/看门狗/低功耗唤醒时序的中断向量与优先级表：面向 RF-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-052）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: PWM/看门狗/低功耗唤醒时序：中断向量与优先级表（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PWM/看门狗/低功耗唤醒时序：中断向量与优先级表（栈分析）

> 适用边界：R06-RF-07-052 讨论 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表，5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：R06-RF-07-052：PWM/看门狗/低功耗唤醒时序与中断向量与优先级表的边界

在 R06-RF-07-052 中，PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 被量化为 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA，并按 calculated 口径分开记录。开始 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 之前，R06-RF-07-052 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-07-052；对象：PWM/看门狗/低功耗唤醒时序（RF-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-RF-07-052）。

- R06-RF-07-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM/看门狗/低功耗唤醒时序（RF-07）：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 PWR_CFG_REG；接口调用 read_reset_cause / wakeup_source_enable |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-052 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PWM/看门狗/低功耗唤醒时序在延迟、功耗与负载间的权衡

在 R06-RF-07-052 中比较 PWM/看门狗/低功耗唤醒时序 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-RF-07-052 的 API 对照中，PWM/看门狗/低功耗唤醒时序 的 read_reset_cause 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-07-052 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-052 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-07-052）：核对 WDI 复用、WAKEUP_CFG_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：PWM/看门狗/低功耗唤醒时序放行清单与维护要点

归档 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 时，R06-RF-07-052 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 做复盘，R06-RF-07-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-07-052 交付前逐项勾选：
- [ ] 确认 PWM/看门狗/低功耗唤醒时序 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-052 已归档。
- [ ] 核对 R06-RF-07-052 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-052 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-052）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 PWM/看门狗/低功耗唤醒时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PWM/看门狗/低功耗唤醒时序故障树与中断向量与优先级表错误码

排查 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 死锁时，R06-RF-07-052 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。在 R06-RF-07-052 的故障树中，PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-07-052 的故障与错误索引：

| 症状/错误线索（R06-RF-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-052 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-052）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：测量记录：中断向量与优先级表在PWM/看门狗/低功耗唤醒时序上的表现

对 PWM/看门狗/低功耗唤醒时序 的延迟测试，R06-RF-07-052 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 时，R06-RF-07-052 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-07-052 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-07-052 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 6：PWM/看门狗/低功耗唤醒时序接线、配置与代码

在 栈分析 实现中，R06-RF-07-052 把 PWM/看门狗/低功耗唤醒时序 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 散落在多个文件。在 R06-RF-07-052 中，read_reset_cause 调用后必须检查返回值；失败按 PWR_CFG_ERR 分支记录 PWR_CFG_REG 与 WDI 状态。

- 可复现步骤（R06-RF-07-052）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-052 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、PWR_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 wakeup_source_enable 输出，按 R06-RF-07-052 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-052）。

- 主代码示例（R06-RF-07-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-07-052 | PWM/看门狗/低功耗唤醒时序 | 中断向量与优先级表 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 PWR_CFG_ERR 记录到 PWR_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=16/32, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-052 reg=WAKEUP_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-07-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-052 台架/跟踪检查：PWM/看门狗/低功耗唤醒时序 / 中断向量与优先级表
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；WAKEUP_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-RF-07-052 batch=RF-07 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-07-052：PWM/看门狗/低功耗唤醒时序 的 栈分析 版本首次运行报 PWR_CFG_ERR；检查发现 WDI 复用与默认配置冲突、WAKEUP_CFG_REG 写入顺序错误，按 wakeup_source_enable→read_reset_cause 修正并复测。

## 知识点 7：机制拆解：中断向量与优先级表如何作用于PWM/看门狗/低功耗唤醒时序

在 R06-RF-07-052 中，PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 依赖 read_reset_cause 与 wakeup_source_enable 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 偏离预期。R06-RF-07-052 用公式把 PWM/看门狗/低功耗唤醒时序 的 中断向量与优先级表 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B。

- 平台事实（R06-RF-07-052）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-07-052）：PWM/看门狗/低功耗唤醒时序 须同时核对 WDI、WAKEUP_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-07-052）：看门狗余量=1000−250=750 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B。

- R06-RF-07-052 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-07-052 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-052） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、168 MHz、tick 250 Hz（4000 µs）、优先级 16/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×16 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-07-052 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 16/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-RF-07-052）

> 以下链接把 R06-RF-07-052 中的 PWM/看门狗/低功耗唤醒时序 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 GIC 与中断亲和：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-043)（硬件开发 · HW-03）
- [串口协议调试工具：就绪队列与调度器钩子](/docs/software/r06-sw09-host-gui-sim/060-concurrency-09-04-readyq-hooks)（软件编程 · SW-09）
- [深化：l5 无线级并发协议栈专题：优先级反转复现（缓存）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-077)（课程路线 · CR-01）
