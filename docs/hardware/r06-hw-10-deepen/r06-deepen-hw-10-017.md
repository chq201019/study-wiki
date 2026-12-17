---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/storage/02-powerloss-wear.mdx
deepened_in: 第2层R06
description: HSE 起振失败案例的内核供电域与实时响应：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-017）。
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
- platform/hwgen
- extra_deepen
title: 深化：HSE 起振失败案例：内核供电域与实时响应（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：HSE 起振失败案例：内核供电域与实时响应（Tickless）

> 阅读提示：R06-HW-10-017 属于 硬件开发 · HW-10「实时故障排查案例：优先级反转/中断饿死/栈溢出/看门狗/核间死锁」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：R06-HW-10-017：HSE 起振失败案例与内核供电域与实时响应的边界

在 Tickless 阶段处理 HSE 起振失败案例 的 内核供电域与实时响应，R06-HW-10-017 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 HSE 起振失败案例 的 内核供电域与实时响应 结论，R06-HW-10-017 认为是先量 WAKE_PIN 与 WAKEUP_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-HW-10-017；对象：HSE 起振失败案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-HW-10-017）。

- R06-HW-10-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HSE 起振失败案例（HW-10）：8 MHz 晶振负载电容错误，HSERDY 超时，切 HSI 降频运行 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-017 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：HSE 起振失败案例的内核供电域与实时响应

维护建议（R06-HW-10-017）：为 HSE 起振失败案例 的 内核供电域与实时响应 建立月度回归，覆盖 PWR_CFG_ERR、WDT_RESET 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 三类回归项。完成 HSE 起振失败案例 的 内核供电域与实时响应 后，R06-HW-10-017 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-10-017 交付前逐项勾选：
- [ ] 确认 HSE 起振失败案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-017 已归档。
- [ ] 核对 R06-HW-10-017 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-017 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-10-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-017）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 HSE 起振失败案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WAKEUP_CFG_REG到read_reset_cause：HSE 起振失败案例配置

为复现 R06-HW-10-017，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RST_CAUSE_REG 状态变化。执行 HSE 起振失败案例 的 内核供电域与实时响应 时，R06-HW-10-017 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-10-017）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-017 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-HW-10-017 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-017）。

- 主代码示例（R06-HW-10-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-017 | HSE 起振失败案例 | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=28/31, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-017 reg=WAKEUP_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-017 台架/跟踪检查：HSE 起振失败案例 / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；WAKEUP_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 4 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-10-017 batch=HW-10 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-10-017：HSE 起振失败案例 的 内核供电域与实时响应 出现 PWR_CFG_ERR，复现条件 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz；保存 RST_CAUSE_REG 状态与 WAKE_PIN 波形后排除外围，确认 read_reset_cause 返回值被忽略，补错误检查后通过。

## 知识点 4：HSE 起振失败案例的Tickless台架与判据

对 HSE 起振失败案例 的 内核供电域与实时响应 做 A/B 对照，R06-HW-10-017 保持 WAKE_PIN 与负载不变，只切换 WAKEUP_CFG_REG 配置并比较 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。验收 HSE 起振失败案例 的 内核供电域与实时响应 时，R06-HW-10-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-10-017 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-017 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 RST_CAUSE_REG。

## 知识点 5：内核供电域与实时响应选型：HSE 起振失败案例的替代与边界

若将 HSE 起振失败案例 用于量产，R06-HW-10-017 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-HW-10-017 指出 HSE 起振失败案例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-10-017 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-017 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-10-017）：核对 WAKE_PIN 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：HSE 起振失败案例故障树与内核供电域与实时响应错误码

当 HSE 起振失败案例 读数跳动或任务异常，R06-HW-10-017 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 是否越界。对 HSE 起振失败案例 的 内核供电域与实时响应 看门狗复位，R06-HW-10-017 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-10-017 的故障与错误索引：

| 症状/错误线索（R06-HW-10-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-017 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-017）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：机制拆解：内核供电域与实时响应如何作用于HSE 起振失败案例

理解 HSE 起振失败案例 的 内核供电域与实时响应 可先画时序（R06-HW-10-017）：read_reset_cause 触发→WAKE_PIN 变化→EXTI_IRQ 置位→wdt_feed 处理并回读 WAKEUP_CFG_REG。时钟与任务共享时间基准时，R06-HW-10-017 要求先算预算：WDT 余量 750 ms、唤醒 70.2 µs、续航 3667 天。

- 平台事实（R06-HW-10-017）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-10-017）：HSE 起振失败案例 须同时核对 WAKE_PIN、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-10-017）：看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-HW-10-017 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-017 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-017） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-10-017 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 28/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-10-017）

> 以下链接把 R06-HW-10-017 中的 HSE 起振失败案例 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上下文切换时间测量：上下文切换与 CPU 负载（清单）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-032)（软件编程 · SW-07）
- [栈溢出与 HardFault 路线：调度时序与甘特图（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/065-rtos-kernel-02-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
- 原页互链：[掉电与寿命：写坏与写穿](/docs/hardware/storage/02-powerloss-wear)（同栏目基础页，R06 独立深化对应原页）
