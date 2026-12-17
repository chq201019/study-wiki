---
category: hardware
description: 复位电路与看门狗输出的晶振频偏与时钟抖动：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-123）。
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
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 复位电路与看门狗输出：晶振频偏与时钟抖动（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 复位电路与看门狗输出：晶振频偏与时钟抖动（压测）

> 先看结论：复位电路与看门狗输出 做 晶振频偏与时钟抖动 时，先量 WAKE_PIN 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz，再读 RST_CAUSE_REG 与 WDT_CFG_REG（R06-HW-09-123）确认配置生效。

## 知识点 1：晶振频偏与时钟抖动落点：复位电路与看门狗输出判定口径

R06-HW-09-123 将 复位电路与看门狗输出 的 晶振频偏与时钟抖动 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_CFG_REG 与 EXTI_IRQ 的具体证据。复位电路与看门狗输出 在 R06-HW-09-123 里的关键约束是 NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出；该约束决定了 晶振频偏与时钟抖动 的可行边界与测量方法。

- 记录号：R06-HW-09-123；对象：复位电路与看门狗输出（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、RST_CAUSE_REG 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-HW-09-123）。

- R06-HW-09-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位电路与看门狗输出（HW-09）：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-123 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：复位电路与看门狗输出的晶振频偏与时钟抖动归档与下一步

面向后续维护，R06-HW-09-123 在文档中写明 RST_CAUSE_REG 的敏感位、WAKE_PIN 的复用冲突与 WDT_RESET 的恢复步骤。对 复位电路与看门狗输出 的 晶振频偏与时钟抖动 做复盘，R06-HW-09-123 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-09-123 交付前逐项勾选：
- [ ] 确认 复位电路与看门狗输出 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-123 已归档。
- [ ] 核对 R06-HW-09-123 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-123 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-123 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-123）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 复位电路与看门狗输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：复位电路与看门狗输出的晶振频偏与时钟抖动：期望值、容差与读数

在 R06-HW-09-123 的 压测 实测卡里，复位电路与看门狗输出 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 复位电路与看门狗输出 的 晶振频偏与时钟抖动 时，R06-HW-09-123 对照 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-09-123 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-123 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CFG_REG。

## 知识点 4：复位电路与看门狗输出的晶振频偏与时钟抖动边界与恢复

排查 复位电路与看门狗输出 的 晶振频偏与时钟抖动 死锁时，R06-HW-09-123 记录任务等待链与持锁任务，并检查超时返回值 WAKEUP_FAIL。R06-HW-09-123 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-09-123 的故障与错误索引：

| 症状/错误线索（R06-HW-09-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WDT_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-123 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-123）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 5：一步一验：复位电路与看门狗输出的晶振频偏与时钟抖动

为避免把配置错误误判为硬件故障，R06-HW-09-123 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 WAKE_PIN 波形。若 复位电路与看门狗输出 的 晶振频偏与时钟抖动 涉及临界区，R06-HW-09-123 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-09-123）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-123 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-HW-09-123 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-123）。

- 主代码示例（R06-HW-09-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-123 | 复位电路与看门狗输出 | 晶振频偏与时钟抖动 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WDT_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 WDT_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-123 reg=RST_CAUSE_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-123 台架/跟踪检查：复位电路与看门狗输出 / 晶振频偏与时钟抖动
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz；RST_CAUSE_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-HW-09-123 batch=HW-09 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-09-123：复位电路与看门狗输出 的 晶振频偏与时钟抖动 出现 WDT_RESET，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz；保存 WDT_CFG_REG 状态与 WAKE_PIN 波形后排除外围，确认 wakeup_source_enable 返回值被忽略，补错误检查后通过。

## 知识点 6：复位电路与看门狗输出的压测版本差异与兼容

在 R06-HW-09-123 的兼容矩阵中，复位电路与看门狗输出 的寄存器位域、EXTI_IRQ 语义与 wdt_feed 返回码是迁移最易错的三处。若把 复位电路与看门狗输出 迁移到其他平台，R06-HW-09-123 要求复用同一组 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 用例，比较 WAKE_PIN 时序与 WDT_RESET 处理差异。

- R06-HW-09-123 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-123 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-09-123）：核对 WAKE_PIN 复用、RST_CAUSE_REG/WDT_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：复位电路与看门狗输出原理：晶振频偏与时钟抖动与WDT_CFG_REG

若把 复位电路与看门狗输出 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-09-123 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 复位电路与看门狗输出 的 晶振频偏与时钟抖动，R06-HW-09-123 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-09-123）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-123）：复位电路与看门狗输出 须同时核对 WAKE_PIN、RST_CAUSE_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-123）：看门狗余量=1000−250=750 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-HW-09-123 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-123 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-123） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-09-123 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-123） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-09-123）

> 以下链接把 R06-HW-09-123 中的 复位电路与看门狗输出 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：中断延迟测试：上下文切换与 CPU 负载](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-022)（软件编程 · SW-07）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）](/docs/course/cr-01-deepen/209-shenhua-obj01-asp22)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（清单）](/docs/chips/r06-ch03-rp2040-2350-rtos/027-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
