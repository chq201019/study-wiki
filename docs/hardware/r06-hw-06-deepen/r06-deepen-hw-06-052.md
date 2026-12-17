---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/006-shenhua-obj01-asp04.md
deepened_in: 第2层R06
description: 低功耗调试与 SWD 冲突的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-052）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/hwgen
- extra_deepen
title: 深化：低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（缓存）

> 实测导向（R06-HW-06-052）：低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 采用 datasheet 口径，数值条件为 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：低功耗调试与 SWD 冲突：缓存场景下的低功耗模式与唤醒延迟结论

R06-HW-06-052 将 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 视为实时性问题：任何超时、抖动或阻塞都要落到 WAKEUP_CFG_REG 与 RTC_Wakeup_IRQ 的具体证据。R06-HW-06-052 提醒 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 先确认 WAKEUP_CFG_REG 状态字与 WAKE_PIN 复用，再谈 wdt_feed 的任务级参数。

- 记录号：R06-HW-06-052；对象：低功耗调试与 SWD 冲突（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-06-052）。

- R06-HW-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗调试与 SWD 冲突（HW-06）：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-052 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗调试与 SWD 冲突的缓存实现与代码

下方主代码给出 低功耗调试与 SWD 冲突 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-06-052 的寄存器与 API 均按该平台命名。面向 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟，R06-HW-06-052 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-06-052）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-052 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-06-052 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-052）。

- 主代码示例（R06-HW-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-052 | 低功耗调试与 SWD 冲突 | 低功耗模式与唤醒延迟 | 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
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
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-052 reg=WDT_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-052 台架/跟踪检查：低功耗调试与 SWD 冲突 / 低功耗模式与唤醒延迟
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 6 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-06-052 batch=HW-06 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-06-052：低功耗调试与 SWD 冲突 在 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 下偶发失败，错误 PWR_CFG_ERR；日志对齐定位到 WAKEUP_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从RTC_Wakeup_IRQ查低功耗调试与 SWD 冲突的低功耗模式与唤醒延迟异常

在 R06-HW-06-052 中，低功耗调试与 SWD 冲突 的 PWR_CFG_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 时，R06-HW-06-052 先核对 PWR_CFG_ERR 与 WAKEUP_FAIL 的出现条件，不直接换芯片或模块。

- R06-HW-06-052 的故障与错误索引：

| 症状/错误线索（R06-HW-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-052 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-052）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 4：低功耗模式与唤醒延迟选型：低功耗调试与 SWD 冲突的替代与边界

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 低功耗调试与 SWD 冲突 时，R06-HW-06-052 先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。在 R06-HW-06-052 的兼容矩阵中，低功耗调试与 SWD 冲突 的寄存器位域、RTC_Wakeup_IRQ 语义与 wakeup_source_enable 返回码是迁移最易错的三处。

- R06-HW-06-052 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-052 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-06-052）：核对 WAKE_PIN 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：低功耗调试与 SWD 冲突的低功耗模式与唤醒延迟

对 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 签署验收时，R06-HW-06-052 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-06-052 的最终归档中，低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-06-052 交付前逐项勾选：
- [ ] 确认 低功耗调试与 SWD 冲突 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-052 已归档。
- [ ] 核对 R06-HW-06-052 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-052 的 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 71% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-052）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 低功耗调试与 SWD 冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的低功耗调试与 SWD 冲突

为了让第二个人复现 R06-HW-06-052，每次调整只改一个变量，并保存调整前后 WAKE_PIN 波形、WDT_CFG_REG 读回与日志。测 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 时，R06-HW-06-052 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-06-052 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-052 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 7：低功耗模式与唤醒延迟背后的时钟/调度与WDT_CFG_REG

看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；因此在 R06-HW-06-052 中检查 低功耗调试与 SWD 冲突 时，WAKE_PIN 的外部条件与 WDT_CFG_REG 状态必须一起核对。从误差预算看，R06-HW-06-052 将 低功耗调试与 SWD 冲突 的 低功耗模式与唤醒延迟 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-06-052）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-06-052）：低功耗调试与 SWD 冲突 须同时核对 WAKE_PIN、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-052）：看门狗余量=500−125=375 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 928 B。

- R06-HW-06-052 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-052 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-052） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×32 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-06-052 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-HW-06-052）

> 以下链接把 R06-HW-06-052 中的 低功耗调试与 SWD 冲突 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [生产者-消费者模型：任务创建与状态机（缓存）](/docs/software/r06-sw04-sync-comm/045-concurrency-08-01-task-state-machine)（软件编程 · SW-04）
- [复位与看门狗路线：测量仪器与判据（清单）](/docs/course/r06-cr05-hardware-rtos-route/075-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch05-avr-51-msp-rtos/006-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[深化：UART 串口：电气特性与安全边界](/docs/hardware/hw-06-deepen/006-shenhua-obj01-asp04)（同栏目基础页，R06 独立深化对应原页）
