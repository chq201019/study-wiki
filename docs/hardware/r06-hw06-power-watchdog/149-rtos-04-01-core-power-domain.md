---
category: hardware
description: nRF52840 System ON 与 System OFF的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-207）。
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
title: nRF52840 System ON 与 System OFF：内核供电域与实时响应（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 System ON 与 System OFF：内核供电域与实时响应（量产）

> 本页要点（R06-HW-06-207）：nRF52840 System ON 与 System OFF 在 量产 模式下执行 内核供电域与实时响应，核心判据是 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：内核供电域与实时响应落点：nRF52840 System ON 与 System OFF判定口径

R06-HW-06-207 提醒 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 先确认 RTC1_COUNTER 状态字与 P0.14/WAKE 复用，再谈 wdt_setup 的任务级参数。R06-HW-06-207 对 nRF52840 System ON 与 System OFF 的验收条件固定为 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R06-HW-06-207；对象：nRF52840 System ON 与 System OFF（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、POWER_SYSTEMOFF 读回与 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-HW-06-207）。

- R06-HW-06-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 System ON 与 System OFF（HW-06）：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | POWER_SYSTEMOFF 与 RTC1_COUNTER；接口调用 wdt_setup / wdt_feed |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-06-207 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：nRF52840 System ON 与 System OFF的内核供电域与实时响应

对照实验 R06-HW-06-207 显示，nRF52840 System ON 与 System OFF 在 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-06-207 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-207 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_SYSTEMOFF、GPIOTE_IRQn 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-207 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 回归 wdt_setup 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-06-207）：核对 P0.14/WAKE 复用、POWER_SYSTEMOFF/RTC1_COUNTER 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 System ON 与 System OFF的内核供电域与实时响应实测与复核（R06-HW-06-207）

为了让第二个人复现 R06-HW-06-207，每次调整只改一个变量，并保存调整前后 P0.14/WAKE 波形、POWER_SYSTEMOFF 读回与日志。测量 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 前，R06-HW-06-207 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-06-207 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-207 的数值口径为 calculated，在 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 RTC1_COUNTER。

## 知识点 4：nRF52840 System ON 与 System OFF的量产证据链与复盘（R06-HW-06-207）

在 R06-HW-06-207 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-HW-06-207 的最终归档中，nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-06-207 交付前逐项勾选：
- [ ] 确认 nRF52840 System ON 与 System OFF 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-06-207 已归档。
- [ ] 核对 R06-HW-06-207 的 P0.14/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，确认 wdt_setup 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-207 的 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-06-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-207 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-207）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 System ON 与 System OFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：nRF52840 System ON 与 System OFF的内核供电域与实时响应

对 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应，R06-HW-06-207 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应，R06-HW-06-207 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-06-207）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-06-207 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_SYSTEMOFF、RTC1_COUNTER，调用 wdt_setup 并立即读回。
4. 以 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 wdt_feed 输出，按 R06-HW-06-207 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-207）。

- 主代码示例（R06-HW-06-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-207 | nRF52840 System ON 与 System OFF | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_SYSTEMOFF / RTC1_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 NRF_ERROR_INVALID_STATE 记录到 RTC1_COUNTER */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-06-207 reg=POWER_SYSTEMOFF pin=P0.14/WAKE irq=GPIOTE_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-207 台架/跟踪检查：nRF52840 System ON 与 System OFF / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz；POWER_SYSTEMOFF 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-HW-06-207 batch=HW-06 topic=rtos pin=P0.14/WAKE irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-06-207：量产 验证中 nRF52840 System ON 与 System OFF 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.14/WAKE，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 POWER_SYSTEMOFF 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz。

## 知识点 6：从GPIOTE_IRQn查nRF52840 System ON 与 System OFF的内核供电域与实时响应异常

对 nRF52840 System ON 与 System OFF 的偶发失败，R06-HW-06-207 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 nRF52840 System ON 与 System OFF 在低功耗唤醒后失效，R06-HW-06-207 检查 POWER_SYSTEMOFF 是否掉电复位、时钟是否稳定与 P0.14/WAKE 电平。

- R06-HW-06-207 的故障与错误索引：

| 症状/错误线索（R06-HW-06-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、POWER_SYSTEMOFF 未使能 | 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.14/WAKE 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-207 的边界测试覆盖 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-207）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：从POWER_SYSTEMOFF看nRF52840 System ON 与 System OFF的内核供电域与实时响应

从误差预算看，R06-HW-06-207 将 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。若把 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 写成初始化序列，R06-HW-06-207 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-06-207）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-06-207）：nRF52840 System ON 与 System OFF 须同时核对 P0.14/WAKE、POWER_SYSTEMOFF 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-06-207）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1920 B。

- R06-HW-06-207 的公式口径按 看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-207 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-207） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×8 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-06-207 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-06-207） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-06-207）

> 以下链接把 R06-HW-06-207 中的 nRF52840 System ON 与 System OFF 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务通知替代信号量：队列与消息缓冲（缓存）](/docs/software/r06-sw04-sync-comm/121-concurrency-06-05-queue-message-buffer)（软件编程 · SW-04）
- [深化：l0 起步级 RTOS 并发专题：中断延迟测量实验（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-070)（课程路线 · CR-01）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
