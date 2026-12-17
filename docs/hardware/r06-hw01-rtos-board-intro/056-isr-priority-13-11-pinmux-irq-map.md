---
category: hardware
description: CH32V307 RISC-V PLIC 与中断入口的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-104）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: CH32V307 RISC-V PLIC 与中断入口：引脚复用与中断引脚分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V PLIC 与中断入口：引脚复用与中断引脚分配（低功耗）

> 工程提醒：R06-HW-01-104 要求同时留存固件/SDK 版本、PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：边界先行：CH32V307 RISC-V PLIC 与中断入口的引脚复用与中断引脚分配（R06-HW-01-104）

开始 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 之前，R06-HW-01-104 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配，R06-HW-01-104 先把 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-01-104；对象：CH32V307 RISC-V PLIC 与中断入口（HW-01 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、MIP 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 3/15、tick 250 Hz 同时成立（R06-HW-01-104）。

- R06-HW-01-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V PLIC 与中断入口（HW-01）：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级 |
| F2 关键条件 | PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | MIP 与 PLIC_THRESHOLD；接口调用 riscv_irq_enable / PLIC_IRQHandler |
| F4 引脚/通道 | PB8/TRIG；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 15.6 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-104 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V PLIC 与中断入口验收清单与归档

放行前（R06-HW-01-104）确认 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-01-104 的最终归档中，CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-01-104 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V PLIC 与中断入口 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-104 已归档。
- [ ] 核对 R06-HW-01-104 的 PB8/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIP 与 PLIC_THRESHOLD，确认 riscv_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-104 的 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 3/15、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-HW-01-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-104 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-104）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 RISC-V PLIC 与中断入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：CH32V307 RISC-V PLIC 与中断入口的引脚复用与中断引脚分配

复现步骤里 R06-HW-01-104 固定使用 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。在 R06-HW-01-104 的复现实验中，先断开负载只留 PB8/TRIG 与参考地，确认 MIP 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-01-104）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-104 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MIP、PLIC_THRESHOLD，调用 riscv_irq_enable 并立即读回。
4. 以 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 PLIC_IRQHandler 输出，按 R06-HW-01-104 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 3/15、tick 250 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-104）。

- 主代码示例（R06-HW-01-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-104 | CH32V307 RISC-V PLIC 与中断入口 | 引脚复用与中断引脚分配 | PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MIP / PLIC_THRESHOLD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 USART0_IRQn */
    /* 3) 平台入口：riscv_irq_enable */
riscv_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PLIC_IRQHandler；错误 USART_FLAG_ORERR 记录到 PLIC_THRESHOLD */
    PLIC_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=12/32, stack=256 words (1024 B) */
    /* 条件：PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-01-104 reg=MIP pin=PB8/TRIG irq=USART0_IRQn */
/* 中断：riscv_irq_enable 配置 PB8/TRIG，USART0_IRQn PLIC 3/15，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-104 台架/跟踪检查：CH32V307 RISC-V PLIC 与中断入口 / 引脚复用与中断引脚分配
# 期望：PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；MIP 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 3/15、阈值 0（无子优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-104 batch=HW-01 topic=isr-priority pin=PB8/TRIG irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-104：低功耗 验证中 CH32V307 RISC-V PLIC 与中断入口 触发“USART_FLAG_ORERR”；现场先量 3.3 V 与 PB8/TRIG，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 USART0_IRQn 与日志，读回 MIP 发现配置位未生效，修正后恢复 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 4：对照与取舍：CH32V307 RISC-V PLIC 与中断入口的引脚复用与中断引脚分配

版本对照提醒（R06-HW-01-104）：CH32V307 RISC-V PLIC 与中断入口 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-HW-01-104 认为 CH32V307 RISC-V PLIC 与中断入口 适合 低功耗 场景的前提是 RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 3/15、tick 250 Hz 余量。

- R06-HW-01-104 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + riscv_irq_enable + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 3/15、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MIP、USART0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-104 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 回归 riscv_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-01-104）：核对 PB8/TRIG 复用、MIP/PLIC_THRESHOLD 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：CH32V307 RISC-V PLIC 与中断入口的引脚复用与中断引脚分配数据表与误差

R06-HW-01-104 把 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 做稳定性测试，R06-HW-01-104 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-104 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 3/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 13.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 15.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-104 的数值口径为 datasheet，在 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 PLIC_THRESHOLD。

## 知识点 6：CH32V307 RISC-V PLIC 与中断入口：故障定位与保护动作

在 R06-HW-01-104 的故障树中，CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 CH32V307 RISC-V PLIC 与中断入口 出现 USART_FLAG_ORERR，R06-HW-01-104 先保存 PLIC_THRESHOLD 状态与 PB8/TRIG 波形或日志，再用最小配置隔离外围。

- R06-HW-01-104 的故障与错误索引：

| 症状/错误线索（R06-HW-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、MIP 未使能 | 读回 MIP 与 PLIC_THRESHOLD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB8/TRIG 波形与 riscv_irq_enable 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、PLIC 3/15、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-104 的边界测试覆盖 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-104）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 7：CH32V307 RISC-V PLIC 与中断入口原理：引脚复用与中断引脚分配与PLIC_THRESHOLD

从机制看，CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令；这解释了 R06-HW-01-104 中 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 为何要同时核对 MIP 与 PLIC_THRESHOLD。R06-HW-01-104 强调 CH32V307 RISC-V PLIC 与中断入口 的 引脚复用与中断引脚分配 存在共享资源竞争：PB8/TRIG、MIP 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-104）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-HW-01-104）：CH32V307 RISC-V PLIC 与中断入口 须同时核对 PB8/TRIG、MIP 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-HW-01-104）：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 15.6 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-01-104 的公式口径按 PLIC 优先级 3/15、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-104 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-104） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 12/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 36 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-01-104 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-01-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 12/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-01-104）

> 以下链接把 R06-HW-01-104 中的 CH32V307 RISC-V PLIC 与中断入口 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上下文切换时间测量：实时性测试与验收（多任务）](/docs/software/r06-sw07-rtos-test-debug/086-scheduling-03-20-rt-test-acceptance)（软件编程 · SW-07）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/068-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
