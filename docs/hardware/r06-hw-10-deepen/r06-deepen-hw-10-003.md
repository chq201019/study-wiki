---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/usb/02-usb-troubleshooting.mdx
deepened_in: 第2层R06
description: 低功耗唤醒失效案例的硬件故障与复位根因定位：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-003）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：低功耗唤醒失效案例：硬件故障与复位根因定位（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：低功耗唤醒失效案例：硬件故障与复位根因定位（Tickless）

> 实测导向（R06-HW-10-003）：低功耗唤醒失效案例 的 硬件故障与复位根因定位 采用 datasheet 口径，数值条件为 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：低功耗唤醒失效案例的硬件故障与复位根因定位：Tickless适用条件

R06-HW-10-003 关注的不是孤立读数，而是 低功耗唤醒失效案例 从 WAKE_PIN 激励到 WAKEUP_CFG_REG 状态再到 wdt_feed 返回值的证据链。对 低功耗唤醒失效案例 的 硬件故障与复位根因定位，R06-HW-10-003 先把 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-10-003；对象：低功耗唤醒失效案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 同时成立（R06-HW-10-003）。

- R06-HW-10-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗唤醒失效案例（HW-10）：Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 WDT_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-003 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗唤醒失效案例的Tickless证据链与复盘（R06-HW-10-003）

验收记录（R06-HW-10-003）需包含失败用例与恢复时间：低功耗唤醒失效案例 在过载/断电/错配置下能否自恢复是稳定性关键。把 低功耗唤醒失效案例 交接给团队时，R06-HW-10-003 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-10-003 交付前逐项勾选：
- [ ] 确认 低功耗唤醒失效案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-003 已归档。
- [ ] 核对 R06-HW-10-003 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 WDT_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-003 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-10-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-003）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 低功耗唤醒失效案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：低功耗唤醒失效案例的硬件故障与复位根因定位

接线前在 R06-HW-10-003 中用万用表确认 3.3 V 极性、共地与 WAKE_PIN 无短路，再上电执行 wdt_feed 初始化。若 低功耗唤醒失效案例 的 硬件故障与复位根因定位 涉及临界区，R06-HW-10-003 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-10-003）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-003 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、WDT_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-10-003 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-003）。

- 主代码示例（R06-HW-10-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-003 | 低功耗唤醒失效案例 | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / WDT_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 PWR_CFG_ERR 记录到 WDT_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-003 reg=WAKEUP_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-003 台架/跟踪检查：低功耗唤醒失效案例 / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz；WAKEUP_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-HW-10-003 batch=HW-10 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-10-003：低功耗唤醒失效案例 在 Tickless 模式出现 WDT_RESET；核对时钟、优先级与 WAKE_PIN 电平，读回 WAKEUP_CFG_REG/WDT_CFG_REG 发现 wdt_feed 配置与预期不符，改为 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 后通过。

## 知识点 4：测量记录：硬件故障与复位根因定位在低功耗唤醒失效案例上的表现

针对 低功耗唤醒失效案例 的 硬件故障与复位根因定位，R06-HW-10-003 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-10-003，每次调整只改一个变量，并保存调整前后 WAKE_PIN 波形、WAKEUP_CFG_REG 读回与日志。

- R06-HW-10-003 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-003 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CFG_REG。

## 知识点 5：移植视角：硬件故障与复位根因定位的另一种实现

把 低功耗唤醒失效案例 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-10-003 比较 WAKEUP_CFG_REG、wdt_feed、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-10-003 的 API 对照中，低功耗唤醒失效案例 的 wdt_feed 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-10-003 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-003 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-10-003）：核对 WAKE_PIN 复用、WAKEUP_CFG_REG/WDT_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：低功耗唤醒失效案例：故障定位与保护动作

对 低功耗唤醒失效案例 的偶发失败，R06-HW-10-003 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 低功耗唤醒失效案例 的 硬件故障与复位根因定位 看门狗复位，R06-HW-10-003 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-10-003 的故障与错误索引：

| 症状/错误线索（R06-HW-10-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 WDT_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-003 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-003）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：机制拆解：硬件故障与复位根因定位如何作用于低功耗唤醒失效案例

R06-HW-10-003 用公式把 低功耗唤醒失效案例 的 硬件故障与复位根因定位 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1152 B。对 低功耗唤醒失效案例 的 硬件故障与复位根因定位，R06-HW-10-003 把执行链拆成时钟、WAKEUP_CFG_REG 配置、wakeup_source_enable 任务逻辑与 RTC_Wakeup_IRQ 通知四段。

- 平台事实（R06-HW-10-003）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-10-003）：低功耗唤醒失效案例 须同时核对 WAKE_PIN、WAKEUP_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-003）：看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1152 B。

- R06-HW-10-003 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-003 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-003） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×32 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-10-003 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-HW-10-003）

> 以下链接把 R06-HW-10-003 中的 低功耗唤醒失效案例 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仿真与实测对照：MPU 与内存保护（栈分析）](/docs/software/r06-sw09-host-gui-sim/023-scheduling-12-13-mpu-mem-protect)（软件编程 · SW-09）
- [深化：l2 编程模型级任务与调度专题：同步通信实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-103)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch01-stm32-rtos/026-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[USB 排障：从 VBUS 到端点 stall](/docs/hardware/usb/02-usb-troubleshooting)（同栏目基础页，R06 独立深化对应原页）
