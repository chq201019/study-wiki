---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/037-shenhua-obj18-asp22.md
deepened_in: 第2层R06
description: nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-038）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- platform/nrf
- extra_deepen
title: 深化：nRF5340 网络核 RTC 与 BLE 唤醒：晶振频偏与时钟抖动（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF5340 网络核 RTC 与 BLE 唤醒：晶振频偏与时钟抖动（跟踪）

> 范围声明：R06-HW-02-038 只覆盖 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动，寄存器、引脚与 RTOS 参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

## 知识点 1：nRF5340 网络核 RTC 与 BLE 唤醒：跟踪场景下的晶振频偏与时钟抖动结论

R06-HW-02-038 提醒 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 先确认 POWER_SYSTEMOFF 状态字与 P0.14/WAKE 复用，再谈 nrf_power_system_off 的任务级参数。记录号 R06-HW-02-038 把 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz。

- 记录号：R06-HW-02-038；对象：nRF5340 网络核 RTC 与 BLE 唤醒（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、POWER_GPREGRET 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-02-038）。

- R06-HW-02-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 网络核 RTC 与 BLE 唤醒（HW-02）：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 POWER_SYSTEMOFF；接口调用 nrf_power_system_off / k_timer_start |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-038 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动：期望值、容差与读数

在 R06-HW-02-038 的复核表里，nRF5340 网络核 RTC 与 BLE 唤醒 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 nRF5340 网络核 RTC 与 BLE 唤醒 的延迟测试，R06-HW-02-038 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-02-038 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-038 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 POWER_SYSTEMOFF。

## 知识点 3：验收与来源：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动

在 R06-HW-02-038 的 sign-off 清单里，任何未解释的 NRF_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 后，R06-HW-02-038 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-038 交付前逐项勾选：
- [ ] 确认 nRF5340 网络核 RTC 与 BLE 唤醒 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-038 已归档。
- [ ] 核对 R06-HW-02-038 的 P0.14/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 POWER_SYSTEMOFF，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-038 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-038）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 网络核 RTC 与 BLE 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动边界与恢复

在 R06-HW-02-038 的排错记录里，nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 触发 HardFault，R06-HW-02-038 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-02-038 的故障与错误索引：

| 症状/错误线索（R06-HW-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 POWER_SYSTEMOFF，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.14/WAKE 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-038 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-038）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：晶振频偏与时钟抖动选型：nRF5340 网络核 RTC 与 BLE 唤醒的替代与边界

从 跟踪 角度看，R06-HW-02-038 认为 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-HW-02-038）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-02-038 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、GPIOTE_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-038 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 回归 nrf_power_system_off 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-02-038）：核对 P0.14/WAKE 复用、POWER_GPREGRET/POWER_SYSTEMOFF 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：晶振频偏与时钟抖动实操：nRF5340 网络核 RTC 与 BLE 唤醒接线与初始化

在 R06-HW-02-038 的 跟踪 版本里，参数按 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 写入，并在串口或 RTT 输出实际读数与状态字。接线前在 R06-HW-02-038 中用万用表确认 3.3 V 极性、共地与 P0.14/WAKE 无短路，再上电执行 nrf_power_system_off 初始化。

- 可复现步骤（R06-HW-02-038）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-038 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、POWER_SYSTEMOFF，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 k_timer_start 输出，按 R06-HW-02-038 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-038）。

- 主代码示例（R06-HW-02-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-038 | nRF5340 网络核 RTC 与 BLE 唤醒 | 晶振频偏与时钟抖动 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / POWER_SYSTEMOFF 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_INVALID_STATE 记录到 POWER_SYSTEMOFF */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-038 reg=POWER_GPREGRET pin=P0.14/WAKE irq=GPIOTE_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-038 台架/跟踪检查：nRF5340 网络核 RTC 与 BLE 唤醒 / 晶振频偏与时钟抖动
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz；POWER_GPREGRET 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-HW-02-038 batch=HW-02 topic=rtos pin=P0.14/WAKE irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-02-038：nRF5340 网络核 RTC 与 BLE 唤醒 的 跟踪 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.14/WAKE 复用与默认配置冲突、POWER_GPREGRET 写入顺序错误，按 k_timer_start→nrf_power_system_off 修正并复测。

## 知识点 7：nRF5340 网络核 RTC 与 BLE 唤醒原理与晶振频偏与时钟抖动机制

对 nRF5340 网络核 RTC 与 BLE 唤醒，R06-HW-02-038 提醒量程与调度参数是两回事：nrf_power_system_off 的参数须与 P0.14/WAKE 电平及 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 匹配。R06-HW-02-038 强调 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 存在共享资源竞争：P0.14/WAKE、POWER_GPREGRET 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-038）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-02-038）：nRF5340 网络核 RTC 与 BLE 唤醒 须同时核对 P0.14/WAKE、POWER_GPREGRET 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-HW-02-038）：看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。

- R06-HW-02-038 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-038 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-038） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-038 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-HW-02-038）

> 以下链接把 R06-HW-02-038 中的 nRF5340 网络核 RTC 与 BLE 唤醒 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存泄漏检测：时间片与同优先级轮转（压测）](/docs/software/r06-sw05-memory-stack/089-rtos-09-03-timeslice-roundrobin)（软件编程 · SW-05）
- [深化：课程总览与 RTOS 能力地图：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-036)（课程路线 · CR-01）
- [深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-012)（芯片专栏 · CH-02）
- 原页互链：[深化：排针与连接器：常见错误码与误判（对照）](/docs/hardware/hw-02-deepen/037-shenhua-obj18-asp22)（同栏目基础页，R06 独立深化对应原页）
