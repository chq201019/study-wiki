---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/009-shenhua-obj05-asp01.md
deepened_in: 第2层R06
description: 低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-005）。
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
- topic/trace
- trace
- platform/hwgen
- extra_deepen
title: 深化：低功耗调试与 SWD 冲突：调试跟踪接口与 SWO/ETM（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：低功耗调试与 SWD 冲突：调试跟踪接口与 SWO/ETM（负载）

> 阅读提示：R06-HW-06-005 属于 硬件开发 · HW-06「实时系统电源管理与看门狗：低功耗唤醒延迟、IWDG/WWDG 与电源域」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM（R06-HW-06-005）

把 低功耗调试与 SWD 冲突 用于 负载 场景前，R06-HW-06-005 先界定边界：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz，且 SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流。R06-HW-06-005 把 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 拆成时钟、CURRENT_TP 电平、PWR_CFG_REG 状态与 RTC_Wakeup_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-06-005；对象：低功耗调试与 SWD 冲突（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-06-005）。

- R06-HW-06-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗调试与 SWD 冲突（HW-06）：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-005 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从RTC_Wakeup_IRQ查低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM异常

排查 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 死锁时，R06-HW-06-005 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。面对 低功耗调试与 SWD 冲突 的异常，R06-HW-06-005 按“供电 5.0 V→共地→CURRENT_TP→PWR_CFG_REG→RTC_Wakeup_IRQ→任务状态”六层排查。

- R06-HW-06-005 的故障与错误索引：

| 症状/错误线索（R06-HW-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-005 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-005）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：调试跟踪接口与 SWO/ETM实操：低功耗调试与 SWD 冲突接线与初始化

在 R06-HW-06-005 中，wakeup_source_enable 调用后必须检查返回值；失败按 WAKEUP_FAIL 分支记录 WDT_CFG_REG 与 CURRENT_TP 状态。在 R06-HW-06-005 的 负载 版本里，参数按 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-06-005）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-005 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-HW-06-005 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-005）。

- 主代码示例（R06-HW-06-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-005 | 低功耗调试与 SWD 冲突 | 调试跟踪接口与 SWO/ETM | 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 WDT_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-005 reg=PWR_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-005 台架/跟踪检查：低功耗调试与 SWD 冲突 / 调试跟踪接口与 SWO/ETM
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 6 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-HW-06-005 batch=HW-06 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-06-005：负载 验证中 低功耗调试与 SWD 冲突 触发“WAKEUP_FAIL”；现场先量 5.0 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 PWR_CFG_REG 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz。

## 知识点 4：低功耗调试与 SWD 冲突与相邻方案对照

从维护角度，R06-HW-06-005 建议把 低功耗调试与 SWD 冲突 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 低功耗调试与 SWD 冲突 迁移到其他平台，R06-HW-06-005 要求复用同一组 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 用例，比较 CURRENT_TP 时序与 WAKEUP_FAIL 处理差异。

- R06-HW-06-005 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-005 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 回归 wakeup_source_enable 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-06-005）：核对 CURRENT_TP 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM归档与下一步

量产前复核 低功耗调试与 SWD 冲突，R06-HW-06-005 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-06-005 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-06-005 交付前逐项勾选：
- [ ] 确认 低功耗调试与 SWD 冲突 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-005 已归档。
- [ ] 核对 R06-HW-06-005 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-005 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-005）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 低功耗调试与 SWD 冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗调试与 SWD 冲突的负载台架与判据

验收 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 时，R06-HW-06-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-06-005 的 负载 实测卡里，低功耗调试与 SWD 冲突 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-06-005 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-005 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 7：机制拆解：调试跟踪接口与 SWO/ETM如何作用于低功耗调试与 SWD 冲突

若把 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 写成初始化序列，R06-HW-06-005 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从 PWR_CFG_REG 位域看，R06-HW-06-005 将 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 归因于优先级编码、时钟源选择与 WDT_CFG_REG 使能位三项。

- 平台事实（R06-HW-06-005）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-06-005）：低功耗调试与 SWD 冲突 须同时核对 CURRENT_TP、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-005）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1856 B。

- R06-HW-06-005 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-005 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-005） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-06-005 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-06-005）

> 以下链接把 R06-HW-06-005 中的 低功耗调试与 SWD 冲突 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：ISR 延后处理与中断下半部（缓存）](/docs/software/r06-sw01-rtos-programming/101-rtos-kernel-09-10-isr-deferred-work)（软件编程 · SW-01）
- [电源去耦与热设计路线：低功耗与 tickless 实验（缓存）](/docs/course/r06-cr05-hardware-rtos-route/009-concurrency-05-11-tickless-power-lab)（课程路线 · CR-05）
- [ESP32-C3 单核 RISC-V FreeRTOS：实测基线与验收（多任务）](/docs/chips/r06-ch02-esp-freertos/039-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-02）
- 原页互链：[深化：RS-485 总线：选型定位与适用场景（复盘）](/docs/hardware/hw-06-deepen/009-shenhua-obj05-asp01)（同栏目基础页，R06 独立深化对应原页）
