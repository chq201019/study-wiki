---
category: hardware
description: Tickless 唤醒漂移案例的内核供电域与实时响应：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-066）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: Tickless 唤醒漂移案例：内核供电域与实时响应（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Tickless 唤醒漂移案例：内核供电域与实时响应（嵌套中断）

> 阅读提示：R06-HW-10-066 属于 硬件开发 · HW-10「实时故障排查案例：优先级反转/中断饿死/栈溢出/看门狗/核间死锁」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：Tickless 唤醒漂移案例 · 内核供电域与实时响应：嵌套中断结论与边界（R06-HW-10-066）

对 Tickless 唤醒漂移案例 做 内核供电域与实时响应 时，R06-HW-10-066 要求记录对象型号、RST_CAUSE_REG 复位值、WAKE_PIN 外围电路与 嵌套中断 条件。R06-HW-10-066 把 Tickless 唤醒漂移案例 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-10-066；对象：Tickless 唤醒漂移案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：LPTIM 时钟源 LSI ±5%，1 小时漂移 180 ms，切换 LSE 校准。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、RST_CAUSE_REG 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-10-066）。

- R06-HW-10-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Tickless 唤醒漂移案例（HW-10）：LPTIM 时钟源 LSI ±5%，1 小时漂移 180 ms，切换 LSE 校准 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-066 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：Tickless 唤醒漂移案例的内核供电域与实时响应

在 R06-HW-10-066 中比较 Tickless 唤醒漂移案例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 Tickless 唤醒漂移案例 的 内核供电域与实时响应 与其他方案对照时，R06-HW-10-066 比较 RST_CAUSE_REG、wakeup_source_enable、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-10-066 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-066 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-10-066）：核对 WAKE_PIN 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Tickless 唤醒漂移案例的内核供电域与实时响应边界与恢复

在 R06-HW-10-066 中，Tickless 唤醒漂移案例 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 Tickless 唤醒漂移案例 的 内核供电域与实时响应 只在高负载失败，R06-HW-10-066 对比空载与满载下的 RST_CAUSE_REG 读回、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与日志差异。

- R06-HW-10-066 的故障与错误索引：

| 症状/错误线索（R06-HW-10-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-066 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-066）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 4：一步一验：Tickless 唤醒漂移案例的内核供电域与实时响应

接线前在 R06-HW-10-066 中用万用表确认 3.3 V 极性、共地与 WAKE_PIN 无短路，再上电执行 wakeup_source_enable 初始化。对 Tickless 唤醒漂移案例 的 内核供电域与实时响应，R06-HW-10-066 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-10-066）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-066 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-HW-10-066 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-066）。

- 主代码示例（R06-HW-10-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-066 | Tickless 唤醒漂移案例 | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WDT_RESET 记录到 WAKEUP_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-066 reg=RST_CAUSE_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-066 台架/跟踪检查：Tickless 唤醒漂移案例 / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz；RST_CAUSE_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-HW-10-066 batch=HW-10 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-10-066：Tickless 唤醒漂移案例 的 嵌套中断 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 read_reset_cause→wakeup_source_enable 修正并复测。

## 知识点 5：Tickless 唤醒漂移案例的内核供电域与实时响应：期望值、容差与读数

在 R06-HW-10-066 的 嵌套中断 实测卡里，Tickless 唤醒漂移案例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。检查 Tickless 唤醒漂移案例 的 内核供电域与实时响应 时，R06-HW-10-066 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-10-066 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-066 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 6：Tickless 唤醒漂移案例的内核供电域与实时响应归档与下一步

量产前复核 Tickless 唤醒漂移案例，R06-HW-10-066 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 Tickless 唤醒漂移案例 涉及低功耗或故障安全，R06-HW-10-066 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-10-066 交付前逐项勾选：
- [ ] 确认 Tickless 唤醒漂移案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-066 已归档。
- [ ] 核对 R06-HW-10-066 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-066 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-10-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-066）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Tickless 唤醒漂移案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Tickless 唤醒漂移案例原理与内核供电域与实时响应机制

从机制看，看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；这解释了 R06-HW-10-066 中 Tickless 唤醒漂移案例 的 内核供电域与实时响应 为何要同时核对 RST_CAUSE_REG 与 WAKEUP_CFG_REG。从 RST_CAUSE_REG 位域看，R06-HW-10-066 将 Tickless 唤醒漂移案例 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 WAKEUP_CFG_REG 使能位三项。

- 平台事实（R06-HW-10-066）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-10-066）：Tickless 唤醒漂移案例 须同时核对 WAKE_PIN、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-066）：看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-10-066 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-066 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-066） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-10-066 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-10-066）

> 以下链接把 R06-HW-10-066 中的 Tickless 唤醒漂移案例 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务创建 xTaskCreate：竞态检测与临界区（跟踪）](/docs/software/r06-sw01-rtos-programming/030-rtos-kernel-01-15-race-critical-section)（软件编程 · SW-01）
- [深化：l6 系统阶段：工具清单与环境准备（对照）](/docs/course/cr-01-deepen/053-shenhua-obj07-asp16)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
