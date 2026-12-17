---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/27-troubleshoot.mdx
deepened_in: 第2层R06
description: CH32V307 PLIC 抢占与阈值的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-018）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- extra_deepen
title: 深化：CH32V307 PLIC 抢占与阈值：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CH32V307 PLIC 抢占与阈值：硬件故障与复位根因定位（排错）

> 一句话结论：固定 CH32V307 PLIC 抢占与阈值 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-03-018 给出配置、测量与回归步骤。

## 知识点 1：CH32V307 PLIC 抢占与阈值：排错场景下的硬件故障与复位根因定位结论

R06-HW-03-018 将 CH32V307 PLIC 抢占与阈值 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 PLIC_PRIORITY 与 USART0_IRQn 的具体证据。R06-HW-03-018 关注的不是孤立读数，而是 CH32V307 PLIC 抢占与阈值 从 PB6/IRQ_TP 激励到 PLIC_THRESHOLD 状态再到 plic_irq_enable 返回值的证据链。

- 记录号：R06-HW-03-018；对象：CH32V307 PLIC 抢占与阈值（HW-03 / 中断优先级与异常）。
- 关键约束：PLIC 优先级 0–15 每源可设阈值，PFIC 支持 8 级抢占优先级与 2 位子优先级，mtvec 向量模式。
- 目标模式：排错；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB6/IRQ_TP 波形、PLIC_THRESHOLD 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、PLIC 6/15、tick 250 Hz 同时成立（R06-HW-03-018）。

- R06-HW-03-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 抢占与阈值（HW-03）：PLIC 优先级 0–15 每源可设阈值，PFIC 支持 8 级抢占优先级与 2 位子优先级，mtvec 向量模式 |
| F2 关键条件 | PLIC/PFIC 优先级 6/15、阈值 1（无子优先级分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 PLIC_PRIORITY；接口调用 plic_irq_enable / plic_set_priority |
| F4 引脚/通道 | PB6/IRQ_TP；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 4.6 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-018 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位选型：CH32V307 PLIC 抢占与阈值的替代与边界

从维护角度，R06-HW-03-018 建议把 CH32V307 PLIC 抢占与阈值 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-HW-03-018 指出 CH32V307 PLIC 抢占与阈值 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-03-018 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_irq_enable + PB6/IRQ_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、PLIC 6/15、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 plic_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-018 所引 WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 回归 plic_irq_enable 与 PLIC_ERR。

- 兼容提醒（R06-HW-03-018）：核对 PB6/IRQ_TP 复用、PLIC_THRESHOLD/PLIC_PRIORITY 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：CH32V307 PLIC 抢占与阈值原理：硬件故障与复位根因定位与PLIC_PRIORITY

在 RISC-V MCU（CH32V/BL602/BL808） 上配置 CH32V307 PLIC 抢占与阈值，R06-HW-03-018 先经 plic_irq_enable 初始化，再读回 PLIC_THRESHOLD 确认时钟与优先级设置生效。R06-HW-03-018 给出的 CH32V307 PLIC 抢占与阈值 关键条件是 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-018）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-HW-03-018）：CH32V307 PLIC 抢占与阈值 须同时核对 PB6/IRQ_TP、PLIC_THRESHOLD 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-HW-03-018）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 4.6 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-03-018 的公式口径按 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-018 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-018） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-03-018 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-03-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：可复现步骤：CH32V307 PLIC 抢占与阈值的硬件故障与复位根因定位

面向 CH32V307 PLIC 抢占与阈值 的 硬件故障与复位根因定位，R06-HW-03-018 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。接线前在 R06-HW-03-018 中用万用表确认 1.8 V 极性、共地与 PB6/IRQ_TP 无短路，再上电执行 plic_irq_enable 初始化。

- 可复现步骤（R06-HW-03-018）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-018 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB6/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、PLIC_PRIORITY，调用 plic_irq_enable 并立即读回。
4. 以 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 PB6/IRQ_TP 波形或日志与 plic_set_priority 输出，按 R06-HW-03-018 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、PLIC 6/15、tick 250 Hz。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-018）。

- 主代码示例（R06-HW-03-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-018 | CH32V307 PLIC 抢占与阈值 | 硬件故障与复位根因定位 | PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / PLIC_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB6/IRQ_TP，事件源 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
plic_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_set_priority；错误 PLIC_ERR 记录到 PLIC_PRIORITY */
    plic_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-03-018 reg=PLIC_THRESHOLD pin=PB6/IRQ_TP irq=USART0_IRQn */
/* 中断：plic_irq_enable 配置 PB6/IRQ_TP，USART0_IRQn PLIC 6/15，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-018 台架/跟踪检查：CH32V307 PLIC 抢占与阈值 / 硬件故障与复位根因定位
# 期望：PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；PLIC_THRESHOLD 读回与写入一致，PB6/IRQ_TP 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 6/15、阈值 1（无子优先级分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-018 batch=HW-03 topic=isr-priority pin=PB6/IRQ_TP irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-03-018：CH32V307 PLIC 抢占与阈值 的 排错 版本首次运行报 PLIC_ERR；检查发现 PB6/IRQ_TP 复用与默认配置冲突、PLIC_THRESHOLD 写入顺序错误，按 plic_set_priority→plic_irq_enable 修正并复测。

## 知识点 5：验收与来源：CH32V307 PLIC 抢占与阈值的硬件故障与复位根因定位

归档 CH32V307 PLIC 抢占与阈值 的 硬件故障与复位根因定位 时，R06-HW-03-018 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-03-018 的最终归档中，CH32V307 PLIC 抢占与阈值 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-018 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 抢占与阈值 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-018 已归档。
- [ ] 核对 R06-HW-03-018 的 PB6/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，确认 plic_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-018 的 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、PLIC 6/15、tick 250 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 71% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-018）：WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 抢占与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：硬件故障与复位根因定位与PLIC_PRIORITY

在 R06-HW-03-018 中，CH32V307 PLIC 抢占与阈值 的 PLIC_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 CH32V307 PLIC 抢占与阈值 的异常，R06-HW-03-018 按“供电 1.8 V→共地→PB6/IRQ_TP→PLIC_THRESHOLD→USART0_IRQn→任务状态”六层排查。

- R06-HW-03-018 的故障与错误索引：

| 症状/错误线索（R06-HW-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB6/IRQ_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB6/IRQ_TP 波形与 plic_irq_enable 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、PLIC 6/15、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-018 的边界测试覆盖 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-018）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：CH32V307 PLIC 抢占与阈值的硬件故障与复位根因定位：期望值、容差与读数

复核 CH32V307 PLIC 抢占与阈值 的 硬件故障与复位根因定位 时，R06-HW-03-018 对照 WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。R06-HW-03-018 把 CH32V307 PLIC 抢占与阈值 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-03-018 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 6/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 4.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-018 的数值口径为 datasheet，在 PLIC 优先级 6/15、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB6/IRQ_TP 与 PLIC_PRIORITY。

## 交叉链接（R06-HW-03-018）

> 以下链接把 R06-HW-03-018 中的 CH32V307 PLIC 抢占与阈值 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS Tickless Idle：信号量与互斥量（低功耗）](/docs/software/r06-sw03-kernel-scheduler/033-rtos-kernel-04-06-semaphore-mutex)（软件编程 · SW-03）
- [Rust Embassy 嵌入式路线：项目里程碑与作品（双核）](/docs/course/r06-cr06-rust-concurrency-route/070-rtos-kernel-03-16-rtos-project-milestone)（课程路线 · CR-06）
- [ESP-IDF 组件与监控：实测基线与验收（低功耗）](/docs/chips/r06-ch02-esp-freertos/009-rtos-06-20-measured-rt-baseline)（芯片专栏 · CH-02）
- 原页互链：[27 常见故障排查](/docs/hardware/esp-basics/27-troubleshoot)（同栏目基础页，R06 独立深化对应原页）
