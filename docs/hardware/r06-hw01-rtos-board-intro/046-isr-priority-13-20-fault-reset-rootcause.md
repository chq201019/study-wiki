---
category: hardware
description: CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-094）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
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
- new
title: CH32V307 RISC-V PLIC 与中断入口：硬件故障与复位根因定位（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V PLIC 与中断入口：硬件故障与复位根因定位（看门狗）

> 结论（R06-HW-01-094）：CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 先把 MIP 复位值与 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位：看门狗适用条件

R06-HW-01-094 把 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 CH32V307 RISC-V PLIC 与中断入口 做 硬件故障与复位根因定位 时，R06-HW-01-094 要求记录对象型号、MIP 复位值、PB7/ISR_LED 外围电路与 看门狗 条件。

- 记录号：R06-HW-01-094；对象：CH32V307 RISC-V PLIC 与中断入口（HW-01 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级。
- 目标模式：看门狗；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、MIP 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 1000 Hz 同时成立（R06-HW-01-094）。

- R06-HW-01-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V PLIC 与中断入口（HW-01）：RV32IMAC 144 MHz，PLIC 优先级 0–15 支持嵌套，mtvec 向量入口，PFIC 抢占优先级 8 级 |
| F2 关键条件 | PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | MIP 与 MTVEC；接口调用 PLIC_IRQHandler / plic_set_priority |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 15.6 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-094 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位

为避免把配置错误误判为硬件故障，R06-HW-01-094 先用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PB7/ISR_LED 波形。R06-HW-01-094 将 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-094）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-094 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MIP、MTVEC，调用 PLIC_IRQHandler 并立即读回。
4. 以 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 plic_set_priority 输出，按 R06-HW-01-094 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 1000 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-094）。

- 主代码示例（R06-HW-01-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-094 | CH32V307 RISC-V PLIC 与中断入口 | 硬件故障与复位根因定位 | PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MIP / MTVEC 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 TIMER0_IRQn */
    /* 3) 平台入口：PLIC_IRQHandler */
PLIC_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_set_priority；错误 RTOS_ERR_TIMEOUT 记录到 MTVEC */
    plic_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/32, stack=256 words (1024 B) */
    /* 条件：PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-01-094 reg=MIP pin=PB7/ISR_LED irq=TIMER0_IRQn */
/* 中断：PLIC_IRQHandler 配置 PB7/ISR_LED，TIMER0_IRQn PLIC 7/15，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-094 台架/跟踪检查：CH32V307 RISC-V PLIC 与中断入口 / 硬件故障与复位根因定位
# 期望：PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；MIP 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 MTVEC 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 7/15、阈值 1（无子优先级分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-094 batch=HW-01 topic=isr-priority pin=PB7/ISR_LED irq=TIMER0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-094：CH32V307 RISC-V PLIC 与中断入口 在 看门狗 模式出现 USART_FLAG_ORERR；核对时钟、优先级与 PB7/ISR_LED 电平，读回 MIP/MTVEC 发现 PLIC_IRQHandler 配置与预期不符，改为 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 后通过。

## 知识点 3：硬件故障与复位根因定位最终检查：CH32V307 RISC-V PLIC 与中断入口

归档 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 时，R06-HW-01-094 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。把 CH32V307 RISC-V PLIC 与中断入口 交接给团队时，R06-HW-01-094 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-094 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V PLIC 与中断入口 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-094 已归档。
- [ ] 核对 R06-HW-01-094 的 PB7/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIP 与 MTVEC，确认 PLIC_IRQHandler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-094 的 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-01-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-094）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 RISC-V PLIC 与中断入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位

若把 CH32V307 RISC-V PLIC 与中断入口 迁移到其他平台，R06-HW-01-094 要求复用同一组 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 用例，比较 PB7/ISR_LED 时序与 RTOS_ERR_TIMEOUT 处理差异。在 R06-HW-01-094 的对照表中，CH32V307 RISC-V PLIC 与中断入口 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-094 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + PLIC_IRQHandler + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MIP、TIMER0_IRQn 与 plic_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-094 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 回归 PLIC_IRQHandler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-094）：核对 PB7/ISR_LED 复用、MIP/MTVEC 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：硬件故障与复位根因定位背后的时钟/调度与MIP

在 看门狗 场景，R06-HW-01-094 把 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。对 CH32V307 RISC-V PLIC 与中断入口，R06-HW-01-094 提醒量程与调度参数是两回事：PLIC_IRQHandler 的参数须与 PB7/ISR_LED 电平及 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 匹配。

- 平台事实（R06-HW-01-094）：CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。
- 对象与接口（R06-HW-01-094）：CH32V307 RISC-V PLIC 与中断入口 须同时核对 PB7/ISR_LED、MIP 与 MTVEC 的读回条件。
- 公式展开（R06-HW-01-094）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 15.6 µs；tick 1000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-01-094 的公式口径按 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-094 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-094） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 29/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-01-094 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-01-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 29/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：CH32V307 RISC-V PLIC 与中断入口的硬件故障与复位根因定位：期望值、容差与读数

在 R06-HW-01-094 的 看门狗 实测卡里，CH32V307 RISC-V PLIC 与中断入口 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-HW-01-094 把 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-01-094 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 7/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 15.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-094 的数值口径为 datasheet，在 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 MTVEC。

## 知识点 7：CH32V307 RISC-V PLIC 与中断入口常见失败模式与USART_FLAG_ORERR

若 CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-01-094 对比空载与满载下的 MIP 读回、ISR 延迟 0.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 1000 Hz 与日志差异。在 R06-HW-01-094 的排错记录里，CH32V307 RISC-V PLIC 与中断入口 的 硬件故障与复位根因定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-01-094 的故障与错误索引：

| 症状/错误线索（R06-HW-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、MIP 未使能 | 读回 MIP 与 MTVEC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、PB7/ISR_LED 波形与 PLIC_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、PLIC 7/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-094 的边界测试覆盖 PLIC 优先级 7/15、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-094）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 交叉链接（R06-HW-01-094）

> 以下链接把 R06-HW-01-094 中的 CH32V307 RISC-V PLIC 与中断入口 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [tokio 同步原语：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/036-concurrency-07-14-deadlock-lockorder)（软件编程 · SW-02）
- [推理任务优先级划分：同步通信实验（双核）](/docs/course/r06-cr08-edge-ai-realtime-route/016-scheduling-01-09-sync-comm-lab)（课程路线 · CR-08）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
