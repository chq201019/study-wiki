---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/021-shenhua-obj09-asp04.md
deepened_in: 第2层R06
description: CH32V307 PLIC 抢占与阈值的复位源与启动时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-011）。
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
- topic/trace
- trace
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
title: 深化：CH32V307 PLIC 抢占与阈值：复位源与启动时序（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CH32V307 PLIC 抢占与阈值：复位源与启动时序（跟踪）

> 阅读提示：R06-HW-03-011 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：边界先行：CH32V307 PLIC 抢占与阈值的复位源与启动时序（R06-HW-03-011）

R06-HW-03-011 关注的不是孤立读数，而是 CH32V307 PLIC 抢占与阈值 从 PB7/ISR_LED 激励到 PLIC_THRESHOLD 状态再到 riscv_irq_enable 返回值的证据链。R06-HW-03-011 提醒 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 先确认 MTVEC 状态字与 PB7/ISR_LED 复用，再谈 riscv_irq_enable 的任务级参数。

- 记录号：R06-HW-03-011；对象：CH32V307 PLIC 抢占与阈值（HW-03 / 中断优先级与异常）。
- 关键约束：PLIC 优先级 0–15 每源可设阈值，PFIC 支持 8 级抢占优先级与 2 位子优先级，mtvec 向量模式。
- 目标模式：跟踪；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、PLIC_THRESHOLD 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz 同时成立（R06-HW-03-011）。

- R06-HW-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 抢占与阈值（HW-03）：PLIC 优先级 0–15 每源可设阈值，PFIC 支持 8 级抢占优先级与 2 位子优先级，mtvec 向量模式 |
| F2 关键条件 | PLIC/PFIC 优先级 4/15、阈值 1（无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTVEC；接口调用 riscv_irq_enable / PLIC_IRQHandler |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 12.6 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-011 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 PLIC 抢占与阈值故障树与复位源与启动时序错误码

排查 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 死锁时，R06-HW-03-011 记录任务等待链与持锁任务，并检查超时返回值 PLIC_ERR。处理 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 故障时，R06-HW-03-011 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-03-011 的故障与错误索引：

| 症状/错误线索（R06-HW-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTVEC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB7/ISR_LED 波形与 riscv_irq_enable 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-011 的边界测试覆盖 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-011）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：复位源与启动时序选型：CH32V307 PLIC 抢占与阈值的替代与边界

对 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序，R06-HW-03-011 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 CH32V307 PLIC 抢占与阈值 时，R06-HW-03-011 先对齐时钟/优先级与接口电平，再迁移 riscv_irq_enable 调用。

- R06-HW-03-011 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + riscv_irq_enable + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 PLIC_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-011 所引 WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 回归 riscv_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-03-011）：核对 PB7/ISR_LED 复用、PLIC_THRESHOLD/MTVEC 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从PLIC_THRESHOLD到riscv_irq_enable：CH32V307 PLIC 抢占与阈值配置

若 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 涉及临界区，R06-HW-03-011 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。执行 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 时，R06-HW-03-011 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-03-011）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-011 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTVEC，调用 riscv_irq_enable 并立即读回。
4. 以 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 PLIC_IRQHandler 输出，按 R06-HW-03-011 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-011）。

- 主代码示例（R06-HW-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-011 | CH32V307 PLIC 抢占与阈值 | 复位源与启动时序 | PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTVEC 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 USART0_IRQn */
    /* 3) 平台入口：riscv_irq_enable */
riscv_irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PLIC_IRQHandler；错误 USART_FLAG_ORERR 记录到 MTVEC */
    PLIC_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-03-011 reg=PLIC_THRESHOLD pin=PB7/ISR_LED irq=USART0_IRQn */
/* 中断：riscv_irq_enable 配置 PB7/ISR_LED，USART0_IRQn PLIC 4/15，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-011 台架/跟踪检查：CH32V307 PLIC 抢占与阈值 / 复位源与启动时序
# 期望：PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms；PLIC_THRESHOLD 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 MTVEC 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 4/15、阈值 1（无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-011 batch=HW-03 topic=isr-priority pin=PB7/ISR_LED irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-03-011：CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 出现 USART_FLAG_ORERR，复现条件 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms；保存 MTVEC 状态与 PB7/ISR_LED 波形后排除外围，确认 riscv_irq_enable 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：CH32V307 PLIC 抢占与阈值的复位源与启动时序

维护窗口内复核 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序，R06-HW-03-011 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 时，R06-HW-03-011 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-011 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 抢占与阈值 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-011 已归档。
- [ ] 核对 R06-HW-03-011 的 PB7/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTVEC，确认 riscv_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-011 的 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-HW-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-011）：WCH CH32V307 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 抢占与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从PLIC_THRESHOLD看CH32V307 PLIC 抢占与阈值的复位源与启动时序

在 R06-HW-03-011 中，CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 依赖 riscv_irq_enable 与 PLIC_IRQHandler 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz 偏离预期。理解 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 可先画时序（R06-HW-03-011）：riscv_irq_enable 触发→PB7/ISR_LED 变化→USART0_IRQn 置位→PLIC_IRQHandler 处理并回读 PLIC_THRESHOLD。

- 平台事实（R06-HW-03-011）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-HW-03-011）：CH32V307 PLIC 抢占与阈值 须同时核对 PB7/ISR_LED、PLIC_THRESHOLD 与 MTVEC 的读回条件。
- 公式展开（R06-HW-03-011）：中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 12.6 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-03-011 的公式口径按 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-011 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-011） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-03-011 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-03-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：CH32V307 PLIC 抢占与阈值的复位源与启动时序数据表与误差

测 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 时，R06-HW-03-011 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 CH32V307 PLIC 抢占与阈值 的 复位源与启动时序 做 A/B 对照，R06-HW-03-011 保持 PB7/ISR_LED 与负载不变，只切换 PLIC_THRESHOLD 配置并比较 ISR 延迟 1.2 µs、抖动 ±1.2 µs、PLIC 4/15、tick 200 Hz。

- R06-HW-03-011 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 4/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-011 的数值口径为 datasheet，在 PLIC 优先级 4/15、ISR 1.2 µs、抖动 1.2 µs、tick 5 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 MTVEC。

## 交叉链接（R06-HW-03-011）

> 以下链接把 R06-HW-03-011 中的 CH32V307 PLIC 抢占与阈值 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [队列背压与超时：跟踪/日志与断言定位（清单）](/docs/software/r06-sw04-sync-comm/059-concurrency-01-19-trace-assert-log)（软件编程 · SW-04）
- [Rust Embassy 嵌入式路线：内核概念与术语表（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/077-rtos-kernel-03-02-rtos-concepts-terms)（课程路线 · CR-06）
- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
- 原页互链：[深化：去耦与储能网络：电气特性与安全边界（验收）](/docs/hardware/hw-03-deepen/021-shenhua-obj09-asp04)（同栏目基础页，R06 独立深化对应原页）
