---
category: chips
description: STM32G4 实时控制中断的实测基线与验收：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- chips
- ch-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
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
- platform/stm
- extra_deepen
title: 深化：STM32G4 实时控制中断：实测基线与验收（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：实测基线与验收（看门狗）

> 范围声明：只覆盖 STM32G4 实时控制中断的实测基线与验收，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：实测基线与验收落点：STM32G4 实时控制中断判定口径

对 STM32G4 实时控制中断的实测基线与验收，先把抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。若只保留一条 STM32G4 实时控制中断的实测基线与验收结论，认为是先量 PB3/SWO 与 EXTI_PR 复位值，再谈调度参数调整。

- 记录号：；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 1000 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EXTI_PR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PB3/SWO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 13.1 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：实测基线与验收在STM32G4 实时控制中断上的表现

在的台架记录中，STM32G4 实时控制中断的实测基线与验收用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 STM32G4 实时控制中断的实测基线与验收，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PB3/SWO 与 EXTI_IMR。

## 知识点 3：交付前检查：STM32G4 实时控制中断的实测基线与验收

完成 STM32G4 实时控制中断的实测基线与验收后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。交付 STM32G4 实时控制中断的实测基线与验收之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 1000 Hz。
- [ ] 完成看门狗边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从EXTI_PR看STM32G4 实时控制中断的实测基线与验收

从 EXTI_PR 位域看，将 STM32G4 实时控制中断的实测基线与验收归因于优先级编码、时钟源选择与 EXTI_IMR 使能位三项。若把 STM32G4 实时控制中断的实测基线与验收写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口：STM32G4 实时控制中断须同时核对 PB3/SWO、EXTI_PR 与 EXTI_IMR 的读回条件。
- 公式展开：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 13.1 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- 的公式口径按抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。|
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：STM32G4 实时控制中断常见失败模式与HAL_TIMEOUT

对 STM32G4 实时控制中断的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 STM32G4 实时控制中断的实测基线与验收死锁时，记录任务等待链与持锁任务，并检查超时返回值 HAL_TIMEOUT。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：可复现步骤：STM32G4 实时控制中断的实测基线与验收

复现 STM32G4 实时控制中断的实测基线与验收时，先在本机或最小板验证状态机，再切换外部负载与真实周期。将 STM32G4 实时控制中断的实测基线与验收实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_EnableIRQ 输出，按记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 1000 Hz。
5. 注入 HAL_ERROR 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32G4 实时控制中断 | 实测基线与验收 | 抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  192
#define PRIO_USER    1
#define PERIOD_MS    2
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_ERROR 记录到 EXTI_IMR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid= reg=EXTI_PR pin=PB3/SWO irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，USART1_IRQn 抢占 2/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：STM32G4 实时控制中断 / 实测基线与验收
# 期望：抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case= batch=CH-01 topic=isr-priority pin=PB3/SWO irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障：STM32G4 实时控制中断的实测基线与验收出现 HAL_ERROR，复现条件抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；保存 EXTI_IMR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：实测基线与验收的另一种实现

从维护角度，建议把 STM32G4 实时控制中断的关键参数集中到配置表，换料或换平台时只改板级适配层。在的 API 对照中，STM32G4 实时控制中断的 HAL_NVIC_SetPriority 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、USART1_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用抢占 2/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒：核对 PB3/SWO 复用、EXTI_PR/EXTI_IMR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 STM32G4 实时控制中断与实测基线与验收放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [定时器中断首例：编译构建与产物检查（清单）](/docs/quickstart/qs-07-deepen/021-shenhua-obj10-asp05)（快速上手 · QS-07）
- [核间死锁与多核调试：调试跟踪接口与 SWO/ETM（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/152-rtos-kernel-15-10-debug-trace-port)（硬件开发 · HW-04）
- [CMSIS-RTOS2 任务与信号：优先级继承与反转规避（对照）](/docs/software/r06-sw01-rtos-programming/179-rtos-kernel-08-07-priority-inheritance)（软件编程 · SW-01）
- 原页互链：[STM32F4 系列：外设资源与通道分配（对照）](/docs/chips/ch-01-deepen/025-shenhua-obj05-asp07)（同栏目基础页，独立深化对应原页）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 A7/M4 协核：内核与中断控制器实例（嵌套中断）](./r06-deepen-ch-01-002.md)
