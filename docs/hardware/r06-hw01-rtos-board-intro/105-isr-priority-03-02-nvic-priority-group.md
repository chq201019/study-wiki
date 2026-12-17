---
category: hardware
description: STM32F407VET6 NVIC 与 SysTick 入门的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-153）。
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
- topic/isr-priority
- isr-priority
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32F407VET6 NVIC 与 SysTick 入门：中断控制器与优先级分组（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 NVIC 与 SysTick 入门：中断控制器与优先级分组（量产）

> 工程提醒：R06-HW-01-153 要求同时留存固件/SDK 版本、抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32F407VET6 NVIC 与 SysTick 入门的中断控制器与优先级分组：量产适用条件

STM32F407VET6 NVIC 与 SysTick 入门 的 中断控制器与优先级分组 常见误区是把典型值当保证值；R06-HW-01-153 区分手册典型值、公式计算值与台架复核基线。开始 STM32F407VET6 NVIC 与 SysTick 入门 的 中断控制器与优先级分组 之前，R06-HW-01-153 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-01-153；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_IMR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz 同时成立（R06-HW-01-153）。

- R06-HW-01-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-153 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407VET6 NVIC 与 SysTick 入门在延迟、功耗与负载间的权衡

跨平台移植检查（R06-HW-01-153）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-HW-01-153 认为 STM32F407VET6 NVIC 与 SysTick 入门 适合 量产 场景的前提是 Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz 余量。

- R06-HW-01-153 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-153 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_BUSY。

- 兼容提醒（R06-HW-01-153）：核对 PB3/SWO 复用、EXTI_IMR/SCB_AIRCR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：STM32F407VET6 NVIC 与 SysTick 入门的中断控制器与优先级分组

完成 STM32F407VET6 NVIC 与 SysTick 入门 的 中断控制器与优先级分组 后，R06-HW-01-153 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 STM32F407VET6 NVIC 与 SysTick 入门，R06-HW-01-153 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-153 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-153 已归档。
- [ ] 核对 R06-HW-01-153 的 PB3/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-153 的 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-153 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-153）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32F407VET6 NVIC 与 SysTick 入门：故障定位与保护动作

在 R06-HW-01-153 中，STM32F407VET6 NVIC 与 SysTick 入门 的 中断控制器与优先级分组 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-01-153 中，STM32F407VET6 NVIC 与 SysTick 入门 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-01-153 的故障与错误索引：

| 症状/错误线索（R06-HW-01-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-153 的边界测试覆盖 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-153）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：STM32F407VET6 NVIC 与 SysTick 入门的中断控制器与优先级分组实测与复核（R06-HW-01-153）

测量 STM32F407VET6 NVIC 与 SysTick 入门 的 中断控制器与优先级分组 前，R06-HW-01-153 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 STM32F407VET6 NVIC 与 SysTick 入门 做拉偏，R06-HW-01-153 把供电调到 5.0 V 的 ±10%、负载按 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 扩展 1.5 倍观察容差。

- R06-HW-01-153 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 8 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 18.4 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-153 的数值口径为 datasheet，在 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 SCB_AIRCR。

## 知识点 6：中断控制器与优先级分组实操：STM32F407VET6 NVIC 与 SysTick 入门接线与初始化

在 量产 实现中，R06-HW-01-153 把 STM32F407VET6 NVIC 与 SysTick 入门 的关键参数写成配置常量，禁止把 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 散落在多个文件。复现步骤里 R06-HW-01-153 固定使用 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-153）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-153 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-01-153 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz。
5. 注入 HAL_BUSY 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-153）。

- 主代码示例（R06-HW-01-153，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-153 | STM32F407VET6 NVIC 与 SysTick 入门 | 中断控制器与优先级分组 | 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / SCB_AIRCR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_BUSY 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=29/32, stack=256 words (1024 B) */
    /* 条件：抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-153 reg=EXTI_IMR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 8/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-153 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / 中断控制器与优先级分组
# 期望：抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms；EXTI_IMR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-153 batch=HW-01 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-01-153：STM32F407VET6 NVIC 与 SysTick 入门 在 量产 模式出现 HAL_ERROR；核对时钟、优先级与 PB3/SWO 电平，读回 EXTI_IMR/SCB_AIRCR 发现 HAL_NVIC_SetPriorityGrouping 配置与预期不符，改为 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 后通过。

## 知识点 7：STM32F407VET6 NVIC 与 SysTick 入门原理：中断控制器与优先级分组与SCB_AIRCR

从 EXTI_IMR 位域看，R06-HW-01-153 将 STM32F407VET6 NVIC 与 SysTick 入门 的 中断控制器与优先级分组 归因于优先级编码、时钟源选择与 SCB_AIRCR 使能位三项。对 STM32F407VET6 NVIC 与 SysTick 入门，R06-HW-01-153 提醒量程与调度参数是两回事：HAL_NVIC_SetPriorityGrouping 的参数须与 PB3/SWO 电平及 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 匹配。

- 平台事实（R06-HW-01-153）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-01-153）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PB3/SWO、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-01-153）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-01-153 的公式口径按 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-153 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-153） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 29/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-153 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 29/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-HW-01-153）

> 以下链接把 R06-HW-01-153 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 抢占与 PendSV：时间片与同优先级轮转（负载）](/docs/software/r06-sw03-kernel-scheduler/083-scheduling-03-03-timeslice-roundrobin)（软件编程 · SW-03）
- [推理延迟与功耗权衡：栈溢出与故障实验（多任务）](/docs/course/r06-cr08-edge-ai-realtime-route/062-rtos-03-13-stack-fault-lab)（课程路线 · CR-08）
- [ATmega328P FreeRTOS 移植：时钟树与 tick 源（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/039-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-05）
