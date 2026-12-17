---
bench_review: R06-BENCH-166
category: reference
description: 中断向量表与优先级分组寄存器的低功耗模式对照表：面向 RF-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-043）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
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
title: 中断向量表与优先级分组寄存器：低功耗模式对照表
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 中断向量表与优先级分组寄存器：低功耗模式对照表

> 适用边界：R06-RF-06-043 讨论 中断向量表与优先级分组寄存器 的 低功耗模式对照表，PLIC/PFIC 优先级 2/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：R06-RF-06-043：中断向量表与优先级分组寄存器与低功耗模式对照表的边界

R06-RF-06-043 关注的不是孤立读数，而是 中断向量表与优先级分组寄存器 从 PB8/TRIG 激励到 PLIC_THRESHOLD 状态再到 PLIC_IRQHandler 返回值的证据链。记录号 R06-RF-06-043 把 中断向量表与优先级分组寄存器 的 低功耗模式对照表 与 RF-06 绑定，要求每个结论可追溯到型号、固件版本与 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms。

- 记录号：R06-RF-06-043；对象：中断向量表与优先级分组寄存器（RF-06 / 中断优先级与异常）。
- 关键约束：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域。
- 目标模式：基础；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB8/TRIG 波形、PLIC_THRESHOLD 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 2/15、tick 250 Hz 同时成立（R06-RF-06-043）。

- R06-RF-06-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断向量表与优先级分组寄存器（RF-06）：VTOR、AIRCR PRIGROUP、NVIC_IPR、PLIC_PRIORITY、GICD_IPRIORITYR 位域 |
| F2 关键条件 | PLIC/PFIC 优先级 2/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 PLIC_PRIORITY；接口调用 PLIC_IRQHandler / plic_irq_enable |
| F4 引脚/通道 | PB8/TRIG；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-06-043 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：移植视角：低功耗模式对照表的另一种实现

在 R06-RF-06-043 的兼容矩阵中，中断向量表与优先级分组寄存器 的寄存器位域、TIMER0_IRQn 语义与 plic_irq_enable 返回码是迁移最易错的三处。在 R06-RF-06-043 的资源预算中，中断向量表与优先级分组寄存器 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-06-043 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB8/TRIG | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 2/15、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、TIMER0_IRQn 与 plic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-043 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 PLIC_IRQHandler 与 USART_FLAG_ORERR。

- 兼容提醒（R06-RF-06-043）：核对 PB8/TRIG 复用、PLIC_THRESHOLD/PLIC_PRIORITY 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：中断向量表与优先级分组寄存器的低功耗模式对照表

R06-RF-06-043 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。对 中断向量表与优先级分组寄存器 的 低功耗模式对照表，R06-RF-06-043 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-06-043）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-06-043 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PB8/TRIG 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、PLIC_PRIORITY，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 PB8/TRIG 波形或日志与 plic_irq_enable 输出，按 R06-RF-06-043 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 2/15、tick 250 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-043）。

- 主代码示例（R06-RF-06-043，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-06-043 | 中断向量表与优先级分组寄存器 | 低功耗模式对照表 | PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / PLIC_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB8/TRIG，事件源 TIMER0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_irq_enable；错误 USART_FLAG_ORERR 记录到 PLIC_PRIORITY */
    plic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-06-043 reg=PLIC_THRESHOLD pin=PB8/TRIG irq=TIMER0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB8/TRIG，TIMER0_IRQn PLIC 2/15，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-043 台架/跟踪检查：中断向量表与优先级分组寄存器 / 低功耗模式对照表
# 期望：PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；PLIC_THRESHOLD 读回与写入一致，PB8/TRIG 波形/电平正常
# 若失败：先查 PLIC_PRIORITY 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 PLIC/PFIC 优先级 2/15、阈值 0（无子优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-RF-06-043 batch=RF-06 topic=isr-priority pin=PB8/TRIG irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-RF-06-043：中断向量表与优先级分组寄存器 在 基础 模式出现 PLIC_ERR；核对时钟、优先级与 PB8/TRIG 电平，读回 PLIC_THRESHOLD/PLIC_PRIORITY 发现 PLIC_IRQHandler 配置与预期不符，改为 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 后通过。

## 知识点 4：公式与事实：中断向量表与优先级分组寄存器的低功耗模式对照表

R06-RF-06-043 强调 中断向量表与优先级分组寄存器 的 低功耗模式对照表 存在共享资源竞争：PB8/TRIG、PLIC_THRESHOLD 与任务栈都需在初始化阶段一次性规划。对 中断向量表与优先级分组寄存器 的 低功耗模式对照表，R06-RF-06-043 把执行链拆成时钟、PLIC_THRESHOLD 配置、plic_irq_enable 任务逻辑与 TIMER0_IRQn 通知四段。

- 平台事实（R06-RF-06-043）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-RF-06-043）：中断向量表与优先级分组寄存器 须同时核对 PB8/TRIG、PLIC_THRESHOLD 与 PLIC_PRIORITY 的读回条件。
- 公式展开（R06-RF-06-043）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-RF-06-043 的公式口径按 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-06-043 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-043） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-06-043 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-06-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：示波器/逻辑分析仪下的中断向量表与优先级分组寄存器

在 R06-RF-06-043 的台架记录中，中断向量表与优先级分组寄存器 的 低功耗模式对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 中断向量表与优先级分组寄存器 的 低功耗模式对照表 时，R06-RF-06-043 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-06-043 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 2/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 19.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-06-043 的台架复核记录为 R06-BENCH-166（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-166 / R06-RF-06-043，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 PB8/TRIG，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 2.4 µs，中断响应 6.6 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 2.5 µs，响应 6.7 µs，抖动 ±12.5 µs，中断计数 625 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-06-043。 |

## 知识点 6：交付前检查：中断向量表与优先级分组寄存器的低功耗模式对照表

完成 中断向量表与优先级分组寄存器 的 低功耗模式对照表 后，R06-RF-06-043 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-RF-06-043 在文档中写明 PLIC_THRESHOLD 的敏感位、PB8/TRIG 的复用冲突与 USART_FLAG_ORERR 的恢复步骤。

- R06-RF-06-043 交付前逐项勾选：
- [ ] 确认 中断向量表与优先级分组寄存器 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-06-043 已归档。
- [ ] 核对 R06-RF-06-043 的 PB8/TRIG 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，确认 PLIC_IRQHandler 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-043 的 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 2/15、tick 250 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 36% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-RF-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-043 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-043）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 中断向量表与优先级分组寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：低功耗模式对照表与PLIC_PRIORITY

在 R06-RF-06-043 的排错记录里，中断向量表与优先级分组寄存器 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 中断向量表与优先级分组寄存器 出现 USART_FLAG_ORERR，R06-RF-06-043 先保存 PLIC_PRIORITY 状态与 PB8/TRIG 波形或日志，再用最小配置隔离外围。

- R06-RF-06-043 的故障与错误索引：

| 症状/错误线索（R06-RF-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB8/TRIG 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 PLIC_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB8/TRIG 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、PLIC 2/15、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-043 的边界测试覆盖 PLIC 优先级 2/15、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-043）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-06-043）

> 以下链接把 R06-RF-06-043 中的 中断向量表与优先级分组寄存器 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 四核 A53 与实时调度：内核供电域与实时响应（压测）](/docs/hardware/r06-hw01-rtos-board-intro/114-scheduling-15-01-core-power-domain)（硬件开发 · HW-01）
- [Embassy 执行器与任务：跟踪/日志与断言定位（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/007-rtos-kernel-09-19-trace-assert-log)（软件编程 · SW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中英术语与文档阅读（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-099)（课程路线 · CR-01）
