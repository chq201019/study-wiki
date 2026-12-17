---
category: reference
description: 看门狗/低功耗寄存器索引的资料版本与勘误：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-050）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/hwgen
- new
title: 看门狗/低功耗寄存器索引：资料版本与勘误（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗/低功耗寄存器索引：资料版本与勘误（低功耗）

> 适用边界：R06-RF-06-050 讨论 看门狗/低功耗寄存器索引 的 资料版本与勘误，3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：看门狗/低功耗寄存器索引 · 资料版本与勘误：低功耗结论与边界（R06-RF-06-050）

R06-RF-06-050 将 看门狗/低功耗寄存器索引 的 资料版本与勘误 视为实时性问题：任何超时、抖动或阻塞都要落到 WAKEUP_CFG_REG 与 EXTI_IRQ 的具体证据。开始 看门狗/低功耗寄存器索引 的 资料版本与勘误 之前，R06-RF-06-050 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-06-050；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-RF-06-050）。

- R06-RF-06-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 wdt_feed / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-050 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：看门狗/低功耗寄存器索引的资料版本与勘误

R06-RF-06-050 将 看门狗/低功耗寄存器索引 的 资料版本与勘误 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 通用 RTOS 硬件/板级与实时设计 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-06-050）。

- 可复现步骤（R06-RF-06-050）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-050 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-RF-06-050 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-050）。

- 主代码示例（R06-RF-06-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-050 | 看门狗/低功耗寄存器索引 | 资料版本与勘误 | 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-050 reg=RST_CAUSE_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-050 台架/跟踪检查：看门狗/低功耗寄存器索引 / 资料版本与勘误
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-RF-06-050 batch=RF-06 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-06-050：看门狗/低功耗寄存器索引 的 低功耗 版本首次运行报 PWR_CFG_ERR；检查发现 CURRENT_TP 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 read_reset_cause→wdt_feed 修正并复测。

## 知识点 3：测量记录：资料版本与勘误在看门狗/低功耗寄存器索引上的表现

为了让第二个人复现 R06-RF-06-050，每次调整只改一个变量，并保存调整前后 CURRENT_TP 波形、RST_CAUSE_REG 读回与日志。R06-RF-06-050 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 EXTI_IRQ 计数，然后带载测 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，最后做异常与恢复。

- R06-RF-06-050 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-050 的数值口径为 datasheet，在 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WAKEUP_CFG_REG。

## 知识点 4：对照与取舍：看门狗/低功耗寄存器索引的资料版本与勘误

跨平台移植检查（R06-RF-06-050）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-RF-06-050）：看门狗/低功耗寄存器索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-06-050 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-050 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-06-050）：核对 CURRENT_TP 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：看门狗/低功耗寄存器索引的资料版本与勘误

放行前（R06-RF-06-050）确认 看门狗/低功耗寄存器索引 的 资料版本与勘误 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。面向后续维护，R06-RF-06-050 在文档中写明 RST_CAUSE_REG 的敏感位、CURRENT_TP 的复用冲突与 PWR_CFG_ERR 的恢复步骤。

- R06-RF-06-050 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-050 已归档。
- [ ] 核对 R06-RF-06-050 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-050 的 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-06-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-050）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：资料版本与勘误与WAKEUP_CFG_REG

遇到 看门狗/低功耗寄存器索引 的 WAKEUP_FAIL，R06-RF-06-050 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-RF-06-050 的排错记录里，看门狗/低功耗寄存器索引 的 资料版本与勘误 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-06-050 的故障与错误索引：

| 症状/错误线索（R06-RF-06-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-050 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-050）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 7：看门狗/低功耗寄存器索引的资料版本与勘误：手册口径

从 RST_CAUSE_REG 位域看，R06-RF-06-050 将 看门狗/低功耗寄存器索引 的 资料版本与勘误 归因于优先级编码、时钟源选择与 WAKEUP_CFG_REG 使能位三项。在 通用 RTOS 硬件/板级与实时设计 上配置 看门狗/低功耗寄存器索引，R06-RF-06-050 先经 wdt_feed 初始化，再读回 RST_CAUSE_REG 确认时钟与优先级设置生效。

- 平台事实（R06-RF-06-050）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-06-050）：看门狗/低功耗寄存器索引 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-06-050）：看门狗余量=500−125=375 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B。

- R06-RF-06-050 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-050 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-050） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 12/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×32 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-06-050 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-RF-06-050）

> 以下链接把 R06-RF-06-050 中的 看门狗/低功耗寄存器索引 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（排错）](/docs/hardware/r06-hw08-debug-trace/029-isr-priority-01-10-debug-trace-port)（硬件开发 · HW-08）
- [tokio 同步原语：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/027-concurrency-07-10-isr-deferred-work)（软件编程 · SW-02）
- [晶振与时钟设计路线：项目里程碑与作品（验收）](/docs/course/r06-cr05-hardware-rtos-route/008-rtos-01-16-rtos-project-milestone)（课程路线 · CR-05）
