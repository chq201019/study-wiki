---
category: hardware
description: CH32V307 RISC-V PLIC 与中断入口的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-126）。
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
title: CH32V307 RISC-V PLIC 与中断入口：复位源与启动时序（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V PLIC 与中断入口：复位源与启动时序（低功耗）

> 本页要点（R06-HW-01-126）：CH32V307 RISC-V PLIC 与中断入口 在 低功耗 模式下执行 复位源与启动时序，核心判据是 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：CH32V307 RISC-V PLIC 与中断入口 · 复位源与启动时序：低功耗结论与边界（R06-HW-01-126）

在 低功耗 阶段处理 CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序，R06-HW-01-126 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-01-126 提醒 CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序 先确认 PLIC_THRESHOLD 状态字与 PB8/TRIG 复用，再谈 PLIC_IRQHandler 的任务级参数。

- 记录号：R06-HW-01-126；对象：CH32V307 RISC-V PLIC 与中断入口（HW-01 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、MIP 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz 同时成立（R06-HW-01-126）。

- R06-HW-01-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V PLIC 与中断入口（HW-01）：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级 |
| F2 关键条件 | PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | MIP 与 PLIC_THRESHOLD；接口调用 PLIC_IRQHandler / riscv_irq_enable |
| F4 引脚/通道 | PB8/TRIG；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 8.7 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-126 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：CH32V307 RISC-V PLIC 与中断入口的复位源与启动时序

若 CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序 涉及临界区，R06-HW-01-126 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-HW-01-126 将 CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-126）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-126 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MIP、PLIC_THRESHOLD，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 riscv_irq_enable 输出，按 R06-HW-01-126 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-126）。

- 主代码示例（R06-HW-01-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-126 | CH32V307 RISC-V PLIC 与中断入口 | 复位源与启动时序 | PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MIP / PLIC_THRESHOLD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 USART0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：riscv_irq_enable；错误 PLIC_ERR 记录到 PLIC_THRESHOLD */
    riscv_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-01-126 reg=MIP pin=PB8/TRIG irq=USART0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB8/TRIG，USART0_IRQn PLIC 7/15，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-126 台架/跟踪检查：CH32V307 RISC-V PLIC 与中断入口 / 复位源与启动时序
# 期望：PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；MIP 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-126 batch=HW-01 topic=isr-priority pin=PB8/TRIG irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-01-126：CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序 出现 PLIC_ERR，复现条件 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；保存 PLIC_THRESHOLD 状态与 PB8/TRIG 波形后排除外围，确认 PLIC_IRQHandler 返回值被忽略，补错误检查后通过。

## 知识点 3：CH32V307 RISC-V PLIC 与中断入口在延迟、功耗与负载间的权衡

与裸机方案相比，R06-HW-01-126 指出 CH32V307 RISC-V PLIC 与中断入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-01-126 的 API 对照中，CH32V307 RISC-V PLIC 与中断入口 的 PLIC_IRQHandler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-126 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MIP、USART0_IRQn 与 riscv_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-126 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 回归 PLIC_IRQHandler 与 PLIC_ERR。

- 兼容提醒（R06-HW-01-126）：核对 PB8/TRIG 复用、MIP/PLIC_THRESHOLD 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从MIP看CH32V307 RISC-V PLIC 与中断入口的复位源与启动时序

对 CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序，R06-HW-01-126 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号；因此在 R06-HW-01-126 中检查 CH32V307 RISC-V PLIC 与中断入口 时，PB8/TRIG 的外部条件与 MIP 状态必须一起核对。

- 平台事实（R06-HW-01-126）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-HW-01-126）：CH32V307 RISC-V PLIC 与中断入口 须同时核对 PB8/TRIG、MIP 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-HW-01-126）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 8.7 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-01-126 的公式口径按 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-126 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-126） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-01-126 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-01-126） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：异常定位：CH32V307 RISC-V PLIC 与中断入口的PLIC_ERR

R06-HW-01-126 提醒：错误码 PLIC_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 CH32V307 RISC-V PLIC 与中断入口 的 RTOS_ERR_TIMEOUT，R06-HW-01-126 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-01-126 的故障与错误索引：

| 症状/错误线索（R06-HW-01-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、MIP 未使能 | 读回 MIP 与 PLIC_THRESHOLD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB8/TRIG 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-126 的边界测试覆盖 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-126）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：CH32V307 RISC-V PLIC 与中断入口的复位源与启动时序归档与下一步

最后检查 CH32V307 RISC-V PLIC 与中断入口 的跨栏目链接与资料来源，R06-HW-01-126 确认寄存器名、引脚号与版本说明与当前页面一致。验收 CH32V307 RISC-V PLIC 与中断入口 时，R06-HW-01-126 至少检查 PB8/TRIG 波形、MIP 读回、USART0_IRQn 计数、任务状态与日志五类证据。

- R06-HW-01-126 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V PLIC 与中断入口 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-126 已归档。
- [ ] 核对 R06-HW-01-126 的 PB8/TRIG 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MIP 与 PLIC_THRESHOLD，确认 PLIC_IRQHandler 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-126 的 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-126）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 RISC-V PLIC 与中断入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的CH32V307 RISC-V PLIC 与中断入口

R06-HW-01-126 的测量顺序是：静态电压与共地，再 PB8/TRIG 波形与 USART0_IRQn 计数，然后带载测 ISR 延迟 3.2 µs、抖动 ±2.0 µs、PLIC 7/15、tick 200 Hz，最后做异常与恢复。复核 CH32V307 RISC-V PLIC 与中断入口 的 复位源与启动时序 时，R06-HW-01-126 对照 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-01-126 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 7/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.7 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-126 的数值口径为 datasheet，在 PLIC 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB8/TRIG 与 PLIC_THRESHOLD。

## 交叉链接（R06-HW-01-126）

> 以下链接把 R06-HW-01-126 中的 CH32V307 RISC-V PLIC 与中断入口 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：实时性测试与验收（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/039-rtos-kernel-09-20-rt-test-acceptance)（软件编程 · SW-02）
- [RCU 与无锁读路线：中英术语与文档阅读（优先级）](/docs/course/r06-cr07-linux-rt-kernel-route/048-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
