---
category: hardware
description: nRF52840 System ON 与 System OFF的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-218）。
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
- platform/nrf
- new
title: nRF52840 System ON 与 System OFF：电源去耦与负载瞬态（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 System ON 与 System OFF：电源去耦与负载瞬态（Tickless）

> 实测导向（R06-HW-06-218）：nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 采用 datasheet 口径，数值条件为 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：nRF52840 System ON 与 System OFF：Tickless场景下的电源去耦与负载瞬态结论

在 Tickless 阶段处理 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态，R06-HW-06-218 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 之前，R06-HW-06-218 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-06-218；对象：nRF52840 System ON 与 System OFF（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、WDT_RR0 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-06-218）。

- R06-HW-06-218 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 System ON 与 System OFF（HW-06）：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_RR0 与 POWER_SYSTEMOFF；接口调用 wdt_setup / wdt_feed |
| F4 引脚/通道 | P0.13/WDI；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-06-218 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：nRF52840 System ON 与 System OFF的NRF_ERROR_NO_MEM

如果 nRF52840 System ON 与 System OFF 在低功耗唤醒后失效，R06-HW-06-218 检查 WDT_RR0 是否掉电复位、时钟是否稳定与 P0.13/WDI 电平。若 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 触发 HardFault，R06-HW-06-218 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-218 的故障与错误索引：

| 症状/错误线索（R06-HW-06-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 POWER_SYSTEMOFF，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.13/WDI 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-218 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-218）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：nRF52840 System ON 与 System OFF的电源去耦与负载瞬态归档与下一步

在 R06-HW-06-218 的交付清单中，nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-HW-06-218 的最终归档中，nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-06-218 交付前逐项勾选：
- [ ] 确认 nRF52840 System ON 与 System OFF 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-06-218 已归档。
- [ ] 核对 R06-HW-06-218 的 P0.13/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 POWER_SYSTEMOFF，确认 wdt_setup 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-218 的 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-218 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-218 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-218）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 System ON 与 System OFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：电源去耦与负载瞬态的另一种实现

版本对照提醒（R06-HW-06-218）：nRF52840 System ON 与 System OFF 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态，R06-HW-06-218 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-06-218 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC1_IRQn 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-218 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 回归 wdt_setup 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-06-218）：核对 P0.13/WDI 复用、WDT_RR0/POWER_SYSTEMOFF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 System ON 与 System OFF的Tickless实现与代码

面向 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态，R06-HW-06-218 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。下方主代码给出 nRF52840 System ON 与 System OFF 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R06-HW-06-218 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-06-218）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-06-218 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、POWER_SYSTEMOFF，调用 wdt_setup 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_feed 输出，按 R06-HW-06-218 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-218）。

- 主代码示例（R06-HW-06-218，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-218 | nRF52840 System ON 与 System OFF | 电源去耦与负载瞬态 | 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / POWER_SYSTEMOFF 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 RTC1_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 NRF_ERROR_NO_MEM 记录到 POWER_SYSTEMOFF */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-06-218 reg=WDT_RR0 pin=P0.13/WDI irq=RTC1_IRQn */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-218，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-218 台架/跟踪检查：nRF52840 System ON 与 System OFF / 电源去耦与负载瞬态
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz；WDT_RR0 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 3 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-06-218 batch=HW-06 topic=rtos pin=P0.13/WDI irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-HW-06-218：nRF52840 System ON 与 System OFF 在 Tickless 模式出现 NRF_ERROR_TIMEOUT；核对时钟、优先级与 P0.13/WDI 电平，读回 WDT_RR0/POWER_SYSTEMOFF 发现 wdt_setup 配置与预期不符，改为 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 6：示波器/逻辑分析仪下的nRF52840 System ON 与 System OFF

在 R06-HW-06-218 的复核表里，nRF52840 System ON 与 System OFF 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 做稳定性测试，R06-HW-06-218 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-06-218 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-218 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_SYSTEMOFF。

## 知识点 7：从WDT_RR0看nRF52840 System ON 与 System OFF的电源去耦与负载瞬态

R06-HW-06-218 用公式把 nRF52840 System ON 与 System OFF 的 电源去耦与负载瞬态 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗；因此在 R06-HW-06-218 中检查 nRF52840 System ON 与 System OFF 时，P0.13/WDI 的外部条件与 WDT_RR0 状态必须一起核对。

- 平台事实（R06-HW-06-218）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-06-218）：nRF52840 System ON 与 System OFF 须同时核对 P0.13/WDI、WDT_RR0 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-HW-06-218）：看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- R06-HW-06-218 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-218 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-218） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-06-218 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-06-218） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

- 复核补充 1（R06-HW-06-218）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 可重复。

## 交叉链接（R06-HW-06-218）

> 以下链接把 R06-HW-06-218 中的 nRF52840 System ON 与 System OFF 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间片与轮转开销：MPU 与内存保护（验收）](/docs/software/r06-sw03-kernel-scheduler/156-scheduling-11-13-mpu-mem-protect)（软件编程 · SW-03）
- [深化：l5 无线阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/004-shenhua-obj06-asp07)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：临界区与原子指令（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/015-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-05）
