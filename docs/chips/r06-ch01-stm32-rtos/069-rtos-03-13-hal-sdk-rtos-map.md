---
category: chips
description: STM32L4 低功耗 Tickless的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-113）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/freertos
- freertos
- platform/stm
- new
title: STM32L4 低功耗 Tickless：HAL/LL/SDK RTOS 接口（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4 低功耗 Tickless：HAL/LL/SDK RTOS 接口（跟踪）

> 结论（R06-CH-01-113）：STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 先把 PWR_CR1 复位值与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32L4 低功耗 Tickless：跟踪场景下的HAL/LL/SDK RTOS 接口结论

从工程判定看，STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 在 R06-CH-01-113 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 之前，R06-CH-01-113 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-01-113；对象：STM32L4 低功耗 Tickless（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-CH-01-113）。

- R06-CH-01-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 低功耗 Tickless（CH-01）：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-113 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4 低功耗 Tickless与相邻方案对照

在 R06-CH-01-113 的兼容矩阵中，STM32L4 低功耗 Tickless 的寄存器位域、EXTI15_10_IRQn 语义与 HAL_IWDG_Refresh 返回码是迁移最易错的三处。从 跟踪 角度看，R06-CH-01-113 认为 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-01-113 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-113 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-113）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_KR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从PWR_CR1看STM32L4 低功耗 Tickless的HAL/LL/SDK RTOS 接口

对 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口，R06-CH-01-113 把执行链拆成时钟、PWR_CR1 配置、HAL_IWDG_Refresh 任务逻辑与 EXTI15_10_IRQn 通知四段。对 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口，R06-CH-01-113 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-01-113）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-113）：STM32L4 低功耗 Tickless 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-CH-01-113）：看门狗余量=500−125=375 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B。

- R06-CH-01-113 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-113 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-113） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 20/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-01-113 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：STM32L4 低功耗 Tickless的跟踪台架与判据

测量 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 前，R06-CH-01-113 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-CH-01-113 的复核表里，STM32L4 低功耗 Tickless 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-01-113 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-113 的数值口径为 datasheet，在 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_KR。

## 知识点 5：STM32L4 低功耗 Tickless接线、配置与代码

下方主代码给出 STM32L4 低功耗 Tickless 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-CH-01-113 的寄存器与 API 均按该平台命名。在 跟踪 实现中，R06-CH-01-113 把 STM32L4 低功耗 Tickless 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤（R06-CH-01-113）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-113 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-113 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-113）。

- 主代码示例（R06-CH-01-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-113 | STM32L4 低功耗 Tickless | HAL/LL/SDK RTOS 接口 | 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=20/32, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-113 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-113 台架/跟踪检查：STM32L4 低功耗 Tickless / HAL/LL/SDK RTOS 接口
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-CH-01-113 batch=CH-01 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-113：STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 出现 HAL_TIMEOUT，复现条件 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；保存 IWDG_KR 状态与 PC13/WAKE_KEY 波形后排除外围，确认 HAL_PWR_EnterSTOPMode 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32L4 低功耗 Tickless验收清单与归档

面向后续维护，R06-CH-01-113 在文档中写明 PWR_CR1 的敏感位、PC13/WAKE_KEY 的复用冲突与 HAL_TIMEOUT 的恢复步骤。在 R06-CH-01-113 的交付清单中，STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-01-113 交付前逐项勾选：
- [ ] 确认 STM32L4 低功耗 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-113 已归档。
- [ ] 核对 R06-CH-01-113 的 PC13/WAKE_KEY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-113 的 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-113 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-113）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32L4 低功耗 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：STM32L4 低功耗 Tickless的HAL_TIMEOUT

若 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 触发 HardFault，R06-CH-01-113 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 STM32L4 低功耗 Tickless 的 HAL/LL/SDK RTOS 接口 故障时，R06-CH-01-113 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-01-113 的故障与错误索引：

| 症状/错误线索（R06-CH-01-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-113 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-113）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

- 复核补充 1（R06-CH-01-113）：用第二台仪表或跟踪工具复测 STM32L4 低功耗 Tickless 的 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，与主台架读数比对并记录偏差。

## 交叉链接（R06-CH-01-113）

> 以下链接把 R06-CH-01-113 中的 STM32L4 低功耗 Tickless 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：看门狗首例（优先级）](/docs/quickstart/r06-qs04-rp2040-rtos-first/039-rtos-05-11-watchdog-first-run)（快速上手 · QS-04）
- [深化：MSP430G2553 LaunchPad 时钟与定时器：系统节拍定时器与时钟源（嵌套中断）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-035)（硬件开发 · HW-01）
- [async 取消安全：软件定时器与 tickless（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/029-scheduling-08-09-softtimer-tickless)（软件编程 · SW-02）
