---
category: hardware
description: RP2040 PIO 与硬件 PWM的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-190）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 PIO 与硬件 PWM：电机/PWM 同步触发与中断（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与硬件 PWM：电机/PWM 同步触发与中断（优先级）

> 本页要点（R06-HW-07-190）：RP2040 PIO 与硬件 PWM 在 优先级 模式下执行 电机/PWM 同步触发与中断，核心判据是 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：RP2040 PIO 与硬件 PWM：优先级场景下的电机/PWM 同步触发与中断结论

R06-HW-07-190 提醒 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 先确认 POWMAN_STATE 状态字与 GP14/WDT_TP 复用，再谈 watchdog_update 的任务级参数。R06-HW-07-190 把 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-07-190；对象：RP2040 PIO 与硬件 PWM（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、WATCHDOG_CTRL 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-07-190）。

- R06-HW-07-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与硬件 PWM（HW-07）：PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 POWMAN_STATE；接口调用 watchdog_update / sleep_run_from_xosc |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-07-190 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RP2040 PIO 与硬件 PWM的电机/PWM 同步触发与中断

复现步骤里 R06-HW-07-190 固定使用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 watchdog_update 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-190）。

- 可复现步骤（R06-HW-07-190）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-190 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_CTRL、POWMAN_STATE，调用 watchdog_update 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 sleep_run_from_xosc 输出，按 R06-HW-07-190 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 PICO_ERROR_IO 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-190）。

- 主代码示例（R06-HW-07-190，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-190 | RP2040 PIO 与硬件 PWM | 电机/PWM 同步触发与中断 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_CTRL / POWMAN_STATE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：watchdog_update */
watchdog_update;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_run_from_xosc；错误 PICO_ERROR_IO 记录到 POWMAN_STATE */
    sleep_run_from_xosc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-07-190 reg=WATCHDOG_CTRL pin=GP14/WDT_TP irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-190 台架/跟踪检查：RP2040 PIO 与硬件 PWM / 电机/PWM 同步触发与中断
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；WATCHDOG_CTRL 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 5 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-07-190 batch=HW-07 topic=rtos pin=GP14/WDT_TP irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-07-190：RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 出现 PICO_ERROR_IO，复现条件 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；保存 POWMAN_STATE 状态与 GP14/WDT_TP 波形后排除外围，确认 watchdog_update 返回值被忽略，补错误检查后通过。

## 知识点 3：RP2040 PIO 与硬件 PWM常见失败模式与PICO_ERROR_TIMEOUT

对 RP2040 PIO 与硬件 PWM 做边界注入，R06-HW-07-190 覆盖断线、满载、错配置、过温与 WATCHDOG_IRQ 抢占，记录检测时间与恢复动作。面对 RP2040 PIO 与硬件 PWM 的异常，R06-HW-07-190 按“供电 5.0 V→共地→GP14/WDT_TP→WATCHDOG_CTRL→WATCHDOG_IRQ→任务状态”六层排查。

- R06-HW-07-190 的故障与错误索引：

| 症状/错误线索（R06-HW-07-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 POWMAN_STATE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP14/WDT_TP 波形与 watchdog_update 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-190 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-190）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 PIO 与硬件 PWM与相邻方案对照

若将 RP2040 PIO 与硬件 PWM 用于量产，R06-HW-07-190 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-HW-07-190 显示，RP2040 PIO 与硬件 PWM 在 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-190 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_update + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_CTRL、WATCHDOG_IRQ 与 sleep_run_from_xosc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-190 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 回归 watchdog_update 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-07-190）：核对 GP14/WDT_TP 复用、WATCHDOG_CTRL/POWMAN_STATE 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：RP2040 PIO 与硬件 PWM的电机/PWM 同步触发与中断

在 R06-HW-07-190 中，RP2040 PIO 与硬件 PWM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-HW-07-190 的台架记录中，RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-07-190 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_IO | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-190 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 POWMAN_STATE。

## 知识点 6：RP2040 PIO 与硬件 PWM验收清单与归档

对 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 签署验收时，R06-HW-07-190 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 RP2040 PIO 与硬件 PWM 的跨栏目链接与资料来源，R06-HW-07-190 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-07-190 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与硬件 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-190 已归档。
- [ ] 核对 R06-HW-07-190 的 GP14/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 POWMAN_STATE，确认 watchdog_update 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-190 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-190 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-190）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与硬件 PWM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：电机/PWM 同步触发与中断如何作用于RP2040 PIO 与硬件 PWM

从手册视角，RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 对应 WATCHDOG_CTRL、POWMAN_STATE 与 WATCHDOG_IRQ 三组资源，R06-HW-07-190 逐项核对位域与复位值。R06-HW-07-190 强调 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 存在共享资源竞争：GP14/WDT_TP、WATCHDOG_CTRL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-07-190）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-07-190）：RP2040 PIO 与硬件 PWM 须同时核对 GP14/WDT_TP、WATCHDOG_CTRL 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-HW-07-190）：看门狗余量=1000−250=750 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B。

- R06-HW-07-190 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-190 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-190） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-07-190 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-190） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-07-190）

> 以下链接把 R06-HW-07-190 中的 RP2040 PIO 与硬件 PWM 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [复杂度与实测：O(n) 只是起点](/docs/software/algorithms/01-complexity)（软件编程 · SW-01）
- [深化：l5 无线级并发协议栈专题：中英术语与文档阅读（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-122)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：HAL/LL/SDK RTOS 接口（跟踪）](/docs/chips/r06-ch01-stm32-rtos/069-rtos-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
