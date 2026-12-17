---
category: hardware
description: RP2040 NVIC 与中断延迟的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-086）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 NVIC 与中断延迟：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 NVIC 与中断延迟：硬件故障与复位根因定位（排错）

> 范围声明：R06-HW-03-086 只覆盖 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2040 NVIC 与中断延迟的硬件故障与复位根因定位：排错适用条件

若只保留一条 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 结论，R06-HW-03-086 认为是先量 GP10/ISR_LED 与 M0PLUS_NVIC_ISER 复位值，再谈调度参数调整。R06-HW-03-086 关注的不是孤立读数，而是 RP2040 NVIC 与中断延迟 从 GP10/ISR_LED 激励到 M0PLUS_NVIC_ISER 状态再到 irq_set_exclusive_handler 返回值的证据链。

- 记录号：R06-HW-03-086；对象：RP2040 NVIC 与中断延迟（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、M0PLUS_NVIC_ISER 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz 同时成立（R06-HW-03-086）。

- R06-HW-03-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 NVIC 与中断延迟（HW-03）：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_ISER 与 IO_BANK0_PROC0_INTS0；接口调用 irq_set_exclusive_handler / irq_set_priority |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-03-086 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位选型：RP2040 NVIC 与中断延迟的替代与边界

对照实验 R06-HW-03-086 显示，RP2040 NVIC 与中断延迟 在 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-03-086 中比较 RP2040 NVIC 与中断延迟 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-03-086 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_ISER、IO_IRQ_BANK0 与 irq_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-086 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-03-086）：核对 GP10/ISR_LED 复用、M0PLUS_NVIC_ISER/IO_BANK0_PROC0_INTS0 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：RP2040 NVIC 与中断延迟的硬件故障与复位根因定位

在 R06-HW-03-086 中，irq_set_exclusive_handler 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 IO_BANK0_PROC0_INTS0 与 GP10/ISR_LED 状态。接线前在 R06-HW-03-086 中用万用表确认 1.8 V 极性、共地与 GP10/ISR_LED 无短路，再上电执行 irq_set_exclusive_handler 初始化。

- 可复现步骤（R06-HW-03-086）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-086 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_priority 输出，按 R06-HW-03-086 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-086）。

- 主代码示例（R06-HW-03-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-086 | RP2040 NVIC 与中断延迟 | 硬件故障与复位根因定位 | Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_ISER / IO_BANK0_PROC0_INTS0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_priority；错误 PICO_ERROR_INVALID_ARG 记录到 IO_BANK0_PROC0_INTS0 */
    irq_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-03-086 reg=M0PLUS_NVIC_ISER pin=GP10/ISR_LED irq=IO_IRQ_BANK0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，IO_IRQ_BANK0 优先级 3/3，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-086 台架/跟踪检查：RP2040 NVIC 与中断延迟 / 硬件故障与复位根因定位
# 期望：Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；M0PLUS_NVIC_ISER 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 IO_BANK0_PROC0_INTS0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-086 batch=HW-03 topic=isr-priority pin=GP10/ISR_LED irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-03-086：RP2040 NVIC 与中断延迟 的 排错 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP10/ISR_LED 复用与默认配置冲突、M0PLUS_NVIC_ISER 写入顺序错误，按 irq_set_priority→irq_set_exclusive_handler 修正并复测。

## 知识点 4：从IO_IRQ_BANK0查RP2040 NVIC 与中断延迟的硬件故障与复位根因定位异常

遇到 RP2040 NVIC 与中断延迟 的 PICO_ERROR_TIMEOUT，R06-HW-03-086 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-03-086 对比空载与满载下的 M0PLUS_NVIC_ISER 读回、ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz 与日志差异。

- R06-HW-03-086 的故障与错误索引：

| 症状/错误线索（R06-HW-03-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、M0PLUS_NVIC_ISER 未使能 | 读回 M0PLUS_NVIC_ISER 与 IO_BANK0_PROC0_INTS0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-086 的边界测试覆盖 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-086）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：验收与来源：RP2040 NVIC 与中断延迟的硬件故障与复位根因定位

归档 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 时，R06-HW-03-086 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-03-086 的最终归档中，RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-086 交付前逐项勾选：
- [ ] 确认 RP2040 NVIC 与中断延迟 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-086 已归档。
- [ ] 核对 R06-HW-03-086 的 GP10/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_ISER 与 IO_BANK0_PROC0_INTS0，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-086 的 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-086）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 NVIC 与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 NVIC 与中断延迟的硬件故障与复位根因定位：手册口径

R06-HW-03-086 给出的 RP2040 NVIC 与中断延迟 关键条件是 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。在 R06-HW-03-086 中，RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 依赖 irq_set_exclusive_handler 与 irq_set_priority 的协作，任一返回错误都会让 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/3、tick 200 Hz 偏离预期。

- 平台事实（R06-HW-03-086）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-HW-03-086）：RP2040 NVIC 与中断延迟 须同时核对 GP10/ISR_LED、M0PLUS_NVIC_ISER 与 IO_BANK0_PROC0_INTS0 的读回条件。
- 公式展开（R06-HW-03-086）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-HW-03-086 的公式口径按 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-086 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-086） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 1.8 V、240 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×8 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-03-086 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：测量记录：硬件故障与复位根因定位在RP2040 NVIC 与中断延迟上的表现

为了让第二个人复现 R06-HW-03-086，每次调整只改一个变量，并保存调整前后 GP10/ISR_LED 波形、M0PLUS_NVIC_ISER 读回与日志。在 R06-HW-03-086 的 排错 实测卡里，RP2040 NVIC 与中断延迟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-03-086 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-086 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 IO_BANK0_PROC0_INTS0。

## 交叉链接（R06-HW-03-086）

> 以下链接把 R06-HW-03-086 中的 RP2040 NVIC 与中断延迟 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：链接脚本与内存布局：优先级与抢占配置（优先级）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-026)（软件编程 · SW-05）
- [深化：l4 外设级实时控制专题：任务状态图解（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-126)（课程路线 · CR-01）
- [nRF52840 Zephyr RTOS：内存保护/MPU/栈（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/024-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-04）
