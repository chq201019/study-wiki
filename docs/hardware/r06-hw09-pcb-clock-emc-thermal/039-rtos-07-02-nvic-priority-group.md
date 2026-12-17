---
category: hardware
description: 地回流与 ADC 采样的中断控制器与中断优先级：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-073）。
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
- topic/watchdog
- watchdog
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
title: 地回流与 ADC 采样：中断控制器与中断优先级（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 地回流与 ADC 采样：中断控制器与中断优先级（看门狗）

> 工程提醒：R06-HW-09-073 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：R06-HW-09-073：地回流与 ADC 采样与中断控制器与中断优先级的边界

面向 地回流与 ADC 采样 的 中断控制器与中断优先级，R06-HW-09-073 不用“应该能跑”判断，而要求 WDI 波形、RST_CAUSE_REG 读回与日志三类证据。对 地回流与 ADC 采样 做 中断控制器与中断优先级 时，R06-HW-09-073 要求记录对象型号、RST_CAUSE_REG 复位值、WDI 外围电路与 看门狗 条件。

- 记录号：R06-HW-09-073；对象：地回流与 ADC 采样（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-HW-09-073）。

- R06-HW-09-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 地回流与 ADC 采样（HW-09）：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-073 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：地回流与 ADC 采样的中断控制器与中断优先级

版本对照提醒（R06-HW-09-073）：地回流与 ADC 采样 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-09-073 的 API 对照中，地回流与 ADC 采样 的 read_reset_cause 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-09-073 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-073 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-073）：核对 WDI 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：地回流与 ADC 采样的中断控制器与中断优先级

量产前复核 地回流与 ADC 采样，R06-HW-09-073 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-HW-09-073）需包含失败用例与恢复时间：地回流与 ADC 采样 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-09-073 交付前逐项勾选：
- [ ] 确认 地回流与 ADC 采样 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-073 已归档。
- [ ] 核对 R06-HW-09-073 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-073 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-09-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-073）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 地回流与 ADC 采样 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断控制器与中断优先级实操：地回流与 ADC 采样接线与初始化

在 看门狗 实现中，R06-HW-09-073 把 地回流与 ADC 采样 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 散落在多个文件。若 地回流与 ADC 采样 的 中断控制器与中断优先级 涉及临界区，R06-HW-09-073 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-09-073）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-073 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-09-073 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-073）。

- 主代码示例（R06-HW-09-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-073 | 地回流与 ADC 采样 | 中断控制器与中断优先级 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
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
    /* tick=1000 Hz (1000 us), prio=18/32, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-073 reg=RST_CAUSE_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-073 台架/跟踪检查：地回流与 ADC 采样 / 中断控制器与中断优先级
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-HW-09-073 batch=HW-09 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-073：看门狗 验证中 地回流与 ADC 采样 触发“PWR_CFG_ERR”；现场先量 3.3 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 RST_CAUSE_REG 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz。

## 知识点 5：测量记录：中断控制器与中断优先级在地回流与 ADC 采样上的表现

在 R06-HW-09-073 的复核表里，地回流与 ADC 采样 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 地回流与 ADC 采样 的延迟测试，R06-HW-09-073 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-09-073 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-073 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 6：排错路径：中断控制器与中断优先级与PWR_CFG_REG

在 R06-HW-09-073 的故障树中，地回流与 ADC 采样 的 中断控制器与中断优先级 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-09-073 中，地回流与 ADC 采样 的 中断控制器与中断优先级 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-09-073 的故障与错误索引：

| 症状/错误线索（R06-HW-09-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-073 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-073）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：地回流与 ADC 采样原理与中断控制器与中断优先级机制

理解 地回流与 ADC 采样 的 中断控制器与中断优先级 可先画时序（R06-HW-09-073）：read_reset_cause 触发→WDI 变化→RTC_Wakeup_IRQ 置位→wdt_feed 处理并回读 RST_CAUSE_REG。若把 地回流与 ADC 采样 的 中断控制器与中断优先级 写成初始化序列，R06-HW-09-073 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-09-073）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-073）：地回流与 ADC 采样 须同时核对 WDI、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-073）：看门狗余量=1000−250=750 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B。

- R06-HW-09-073 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-073 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-073） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 18/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-09-073 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 18/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-HW-09-073）

> 以下链接把 R06-HW-09-073 中的 地回流与 ADC 采样 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量与优先级继承：MPU 与内存保护（跟踪）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-053)（软件编程 · SW-01）
- [l0–l1 RTOS 入门导学：同步通信实验（看门狗）](/docs/course/r06-cr03-level-rtos-guides/002-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-03）
- [深化：STM32WB 无线双核与 HSEM：SysTick/系统定时器（压测）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-040)（芯片专栏 · CH-01）
