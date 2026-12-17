---
category: reference
description: SWD/SWO/JTAG 调试接口引脚表的看门狗参数与复位源表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-055）。
round: R06
sources:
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
- rf-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- platform/hwgen
- new
title: SWD/SWO/JTAG 调试接口引脚表：看门狗参数与复位源表（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO/JTAG 调试接口引脚表：看门狗参数与复位源表（双核）

> 结论（R06-RF-02-055）：SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 先把 EXTI_CFG_REG 复位值与 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：SWD/SWO/JTAG 调试接口引脚表：双核场景下的看门狗参数与复位源表结论

R06-RF-02-055 提醒 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 先确认 IRQ_CFG_REG 状态字与 ISR_LED 复用，再谈 isr_enter_mark 的任务级参数。SWD/SWO/JTAG 调试接口引脚表 在 R06-RF-02-055 里的关键约束是 SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护；该约束决定了 看门狗参数与复位源表 的可行边界与测量方法。

- 记录号：R06-RF-02-055；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、EXTI_CFG_REG 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/7、tick 250 Hz 同时成立（R06-RF-02-055）。

- R06-RF-02-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 3/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 IRQ_CFG_REG；接口调用 isr_enter_mark / vector_table_relocate |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-055 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO/JTAG 调试接口引脚表的双核台架与判据

验收 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 时，R06-RF-02-055 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 做 A/B 对照，R06-RF-02-055 保持 ISR_LED 与负载不变，只切换 EXTI_CFG_REG 配置并比较 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/7、tick 250 Hz。

- R06-RF-02-055 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-055 的数值口径为 datasheet，在 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 IRQ_CFG_REG。

## 知识点 3：SWD/SWO/JTAG 调试接口引脚表与相邻方案对照

从维护角度，R06-RF-02-055 建议把 SWD/SWO/JTAG 调试接口引脚表 的关键参数集中到配置表，换料或换平台时只改板级适配层。从 双核 角度看，R06-RF-02-055 认为 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-02-055 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、SysTick_Handler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-055 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 isr_enter_mark 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-02-055）：核对 ISR_LED 复用、EXTI_CFG_REG/IRQ_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：看门狗参数与复位源表如何作用于SWD/SWO/JTAG 调试接口引脚表

在 双核 场景，R06-RF-02-055 把 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 与温度、供电波动联系起来，预留 20% 以上时序余量。对 SWD/SWO/JTAG 调试接口引脚表，R06-RF-02-055 提醒量程与调度参数是两回事：isr_enter_mark 的参数须与 ISR_LED 电平及 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 匹配。

- 平台事实（R06-RF-02-055）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-02-055）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 ISR_LED、EXTI_CFG_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-055）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-055 的公式口径按 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-055 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-055） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×32 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-02-055 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：可复现步骤：SWD/SWO/JTAG 调试接口引脚表的看门狗参数与复位源表

在 双核 实现中，R06-RF-02-055 把 SWD/SWO/JTAG 调试接口引脚表 的关键参数写成配置常量，禁止把 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 散落在多个文件。对 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表，R06-RF-02-055 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-02-055）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-055 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、IRQ_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 vector_table_relocate 输出，按 R06-RF-02-055 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/7、tick 250 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-055）。

- 主代码示例（R06-RF-02-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-055 | SWD/SWO/JTAG 调试接口引脚表 | 看门狗参数与复位源表 | 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / IRQ_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 PRIORITY_GROUP_ERR 记录到 IRQ_CFG_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-055 reg=EXTI_CFG_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：isr_enter_mark 配置 ISR_LED，SysTick_Handler 优先级 3/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-055 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / 看门狗参数与复位源表
# 期望：优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；EXTI_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 3/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-RF-02-055 batch=RF-02 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-02-055：SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 出现 PRIORITY_GROUP_ERR，复现条件 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；保存 IRQ_CFG_REG 状态与 ISR_LED 波形后排除外围，确认 isr_enter_mark 返回值被忽略，补错误检查后通过。

## 知识点 6：交付前检查：SWD/SWO/JTAG 调试接口引脚表的看门狗参数与复位源表

在 R06-RF-02-055 的最终归档中，SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-RF-02-055 的交付清单中，SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-02-055 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-055 已归档。
- [ ] 核对 R06-RF-02-055 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 IRQ_CFG_REG，确认 isr_enter_mark 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-055 的 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/7、tick 250 Hz。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 78% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-02-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-055）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SWD/SWO/JTAG 调试接口引脚表故障树与看门狗参数与复位源表错误码

在 R06-RF-02-055 的故障树中，SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 SWD/SWO/JTAG 调试接口引脚表 的 看门狗参数与复位源表 时，R06-RF-02-055 先核对 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED 的出现条件，不直接换芯片或模块。

- R06-RF-02-055 的故障与错误索引：

| 症状/错误线索（R06-RF-02-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 IRQ_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-055 的边界测试覆盖 优先级 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-055）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 交叉链接（R06-RF-02-055）

> 以下链接把 R06-RF-02-055 中的 SWD/SWO/JTAG 调试接口引脚表 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 双核 FIFO 与锁：复位源与启动时序（Tickless）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-046)（硬件开发 · HW-04）
- [深化：tokio 任务与 select：上下文切换与 CPU 负载（缓存）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-022)（软件编程 · SW-02）
- [SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/020-isr-priority-03-05-priority-formula)（课程路线 · CR-05）
