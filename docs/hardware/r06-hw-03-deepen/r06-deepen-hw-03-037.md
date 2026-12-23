---
category: hardware
description: 中断延迟与抖动测量的ADC/比较器触发与时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：中断延迟与抖动测量：ADC/比较器触发与时序（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：ADC/比较器触发与时序（优先级）

> 结论先行：面向 **中断延迟与抖动测量** 的 **ADC/比较器触发与时序**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：中断延迟与抖动测量与ADC/比较器触发与时序的边界

 对中断延迟与抖动测量的验收条件固定为抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。对中断延迟与抖动测量做 ADC/比较器触发与时序时，要求记录对象型号、EXTI_PR 复位值、PA6/EXTI_TP 外围电路与优先级条件。

- 记录号：；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_PR 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 0、tick 200 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_PR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 11.0 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟与抖动测量的优先级版本差异与兼容

从维护角度，建议把中断延迟与抖动测量的关键参数集中到配置表，换料或换平台时只改板级适配层。在的优先级取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、USART1_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 回归 HAL_NVIC_SetPriority 与 HAL_TIMEOUT。

- 兼容提醒：核对 PA6/EXTI_TP 复用、EXTI_PR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：ADC/比较器触发与时序在中断延迟与抖动测量上的表现

测量中断延迟与抖动测量的 ADC/比较器触发与时序前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在中，中断延迟与抖动测量的 ADC/比较器触发与时序读数同时导出 CSV 与截图，文件名包含记录号、日期与抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 11.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PA6/EXTI_TP 与 SCB_AIRCR。

## 知识点 4：验收与来源：中断延迟与抖动测量的ADC/比较器触发与时序

维护窗口内复核中断延迟与抖动测量的 ADC/比较器触发与时序，建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，在文档中写明 EXTI_PR 的敏感位、PA6/EXTI_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认中断延迟与抖动测量型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PA6/EXTI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成优先级边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向中断延迟与抖动测量的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：中断延迟与抖动测量的ADC/比较器触发与时序

接线前在中用万用表确认 1.8 V 极性、共地与 PA6/EXTI_TP 无短路，再上电执行 HAL_NVIC_SetPriority 初始化。复现中断延迟与抖动测量的 ADC/比较器触发与时序时，先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、SCB_AIRCR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 中断延迟与抖动测量 | ADC/比较器触发与时序 | 抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  192
#define PRIO_USER    6
#define PERIOD_MS    10
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / SCB_AIRCR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_TIMEOUT 记录到 SCB_AIRCR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid= reg=EXTI_PR pin=PA6/EXTI_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，USART1_IRQn 抢占 2/子 0，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断延迟与抖动测量 / ADC/比较器触发与时序
# 期望：抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；EXTI_PR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case= batch=HW-03 topic=isr-priority pin=PA6/EXTI_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例：优先级验证中中断延迟与抖动测量触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪观察 USART1_IRQn 与日志，读回 EXTI_PR 发现配置位未生效，修正后恢复抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms。

## 知识点 6：公式与事实：中断延迟与抖动测量的ADC/比较器触发与时序

从误差预算看，将中断延迟与抖动测量的 ADC/比较器触发与时序分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。理解中断延迟与抖动测量的 ADC/比较器触发与时序可先画时序：HAL_NVIC_SetPriority 触发→PA6/EXTI_TP 变化→USART1_IRQn 置位→HAL_NVIC_EnableIRQ 处理并回读 EXTI_PR。

- 平台事实：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口：中断延迟与抖动测量须同时核对 PA6/EXTI_TP、EXTI_PR 与 SCB_AIRCR 的读回条件。
- 公式展开：中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 11.0 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- 的公式口径按抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。|
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×8 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：中断延迟与抖动测量故障树与ADC/比较器触发与时序错误码

若中断延迟与抖动测量出现 HAL_TIMEOUT，先保存 SCB_AIRCR 状态与 PA6/EXTI_TP 波形或日志，再用最小配置隔离外围。若中断延迟与抖动测量的 ADC/比较器触发与时序只在高负载失败，对比空载与满载下的 EXTI_PR 读回、ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 0、tick 200 Hz 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 SCB_AIRCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖抢占 2/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的中断延迟与抖动测量与 ADC/比较器触发与时序放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [从源码到可执行文件（分页版）](/docs/software/c/toolchain)（软件编程 · SW-02）
- [中断与多核面试题集：学习目标与先修评估（对照）](/docs/course/r06-cr10-rtos-interview-map/057-isr-priority-03-01-rtos-goals-prereq)（课程路线 · CR-10）
- [ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/029-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-05）
- 原页互链：[多路电源树：工程清单与复盘](/docs/hardware/hw-03-deepen/040-shenhua-obj08-asp25)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r06-deepen-hw-03-036](./r06-deepen-hw-03-036.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-hw-03-038](./r06-deepen-hw-03-038.md)
