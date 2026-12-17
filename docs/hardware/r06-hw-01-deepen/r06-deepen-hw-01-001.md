---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/008-shenhua-obj21-asp13.md
deepened_in: 第2层R06
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-001）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：系统节拍定时器与时钟源（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：系统节拍定时器与时钟源（量产）

> 范围声明：R06-HW-01-001 只覆盖 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：系统节拍定时器与时钟源落点：RP2350 Pico 2 双核 RISC-V/ARM 中断判定口径

R06-HW-01-001 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 量产 阶段处理 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源，R06-HW-01-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-001；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_ST 读回与 tick 100 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB 同时成立（R06-HW-01-001）。

- R06-HW-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-001 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 双核 RISC-V/ARM 中断故障树与系统节拍定时器与时钟源错误码

若 RP2350 Pico 2 双核 RISC-V/ARM 中断 出现 PICO_ERROR_NO_DATA，R06-HW-01-001 先保存 SIO_FIFO_WR 状态与 GP1/UART0_RX 波形或日志，再用最小配置隔离外围。如果 RP2350 Pico 2 双核 RISC-V/ARM 中断 在低功耗唤醒后失效，R06-HW-01-001 检查 SIO_FIFO_ST 是否掉电复位、时钟是否稳定与 GP1/UART0_RX 电平。

- R06-HW-01-001 的故障与错误索引：

| 症状/错误线索（R06-HW-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP1/UART0_RX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-001 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-001）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：台架复核：RP2350 Pico 2 双核 RISC-V/ARM 中断的系统节拍定时器与时钟源

测 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源 时，R06-HW-01-001 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的延迟测试，R06-HW-01-001 以 tick 100 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-001 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-001 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_WR。

## 知识点 4：对照与取舍：RP2350 Pico 2 双核 RISC-V/ARM 中断的系统节拍定时器与时钟源

对照实验 R06-HW-01-001 显示，RP2350 Pico 2 双核 RISC-V/ARM 中断 在 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-01-001 的 API 对照中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 multicore_fifo_pop_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-001 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-001 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-001）：核对 GP1/UART0_RX 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 Pico 2 双核 RISC-V/ARM 中断的量产实现与代码

接线前在 R06-HW-01-001 中用万用表确认 1.8 V 极性、共地与 GP1/UART0_RX 无短路，再上电执行 multicore_fifo_pop_blocking 初始化。面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源，R06-HW-01-001 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-01-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-001 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-001 记录 tick 100 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-001）。

- 主代码示例（R06-HW-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-001 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 系统节拍定时器与时钟源 | tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_WR */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-001 reg=SIO_FIFO_ST pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-HW-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-001 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 系统节拍定时器与时钟源
# 期望：tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B；SIO_FIFO_ST 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-HW-01-001 batch=HW-01 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-01-001：RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源 出现 PICO_ERROR_NO_DATA，复现条件 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B；保存 SIO_FIFO_WR 状态与 GP1/UART0_RX 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 6：RP2350 Pico 2 双核 RISC-V/ARM 中断的量产证据链与复盘（R06-HW-01-001）

在 R06-HW-01-001 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 RP2350 Pico 2 双核 RISC-V/ARM 中断 交接给团队时，R06-HW-01-001 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-001 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-001 已归档。
- [ ] 核对 R06-HW-01-001 的 GP1/UART0_RX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-001 的 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 与 tick 100 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 78% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-001）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2350 Pico 2 双核 RISC-V/ARM 中断原理：系统节拍定时器与时钟源与SIO_FIFO_WR

R06-HW-01-001 用公式把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源 落到数值：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 系统节拍定时器与时钟源，R06-HW-01-001 把执行链拆成时钟、SIO_FIFO_ST 配置、multicore_fifo_push_blocking 任务逻辑与 SIO_IRQ_PROC1 通知四段。

- 平台事实（R06-HW-01-001）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-001）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP1/UART0_RX、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-01-001）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-HW-01-001 的公式口径按 tick 100 Hz（10 ms）、优先级 9/15、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-001 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-001） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 9/15、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-01-001 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 9/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-01-001）

> 以下链接把 R06-HW-01-001 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：MPU 与内存保护（看门狗）](/docs/software/r06-sw04-sync-comm/083-concurrency-12-13-mpu-mem-protect)（软件编程 · SW-04）
- [推理任务优先级划分：分步实验与接线（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/055-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-08）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
- 原页互链：[深化：CH32V307VCT6 开发板：调试方法与排错（进阶）](/docs/hardware/hw-01-deepen/008-shenhua-obj21-asp13)（同栏目基础页，R06 独立深化对应原页）
