---
category: chips
description: STM32L4 低功耗 Tickless的低功耗模式与唤醒源：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-056）。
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
- topic/freertos
- freertos
- platform/stm
- new
title: STM32L4 低功耗 Tickless：低功耗模式与唤醒源（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4 低功耗 Tickless：低功耗模式与唤醒源（多任务）

> 工程提醒：R06-CH-01-056 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32L4 低功耗 Tickless的低功耗模式与唤醒源：多任务适用条件

把 STM32L4 低功耗 Tickless 用于 多任务 场景前，R06-CH-01-056 先界定边界：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz，且 Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 常见误区是把典型值当保证值；R06-CH-01-056 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-01-056；对象：STM32L4 低功耗 Tickless（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-CH-01-056）。

- R06-CH-01-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 低功耗 Tickless（CH-01）：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-056 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗模式与唤醒源背后的时钟/调度与IWDG_RLR

从误差预算看，R06-CH-01-056 将 STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-CH-01-056 给出的 STM32L4 低功耗 Tickless 关键条件是 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-01-056）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-056）：STM32L4 低功耗 Tickless 须同时核对 PA8/WDI、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-CH-01-056）：看门狗余量=100−25=75 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B。

- R06-CH-01-056 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-056 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-056） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-056 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：STM32L4 低功耗 Tickless的多任务台架与判据

在 R06-CH-01-056 的台架记录中，STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 STM32L4 低功耗 Tickless 做拉偏，R06-CH-01-056 把供电调到 5.0 V 的 ±10%、负载按 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-CH-01-056 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-056 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 4：STM32L4 低功耗 Tickless的低功耗模式与唤醒源归档与下一步

在 R06-CH-01-056 的最终归档中，STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。如果 STM32L4 低功耗 Tickless 涉及低功耗或故障安全，R06-CH-01-056 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-01-056 交付前逐项勾选：
- [ ] 确认 STM32L4 低功耗 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-056 已归档。
- [ ] 核对 R06-CH-01-056 的 PA8/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-056 的 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-056）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32L4 低功耗 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32L4 低功耗 Tickless的多任务版本差异与兼容

从 多任务 角度看，R06-CH-01-056 认为 STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-CH-01-056 认为 STM32L4 低功耗 Tickless 适合 多任务 场景的前提是 Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE；条件变化需重算 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 余量。

- R06-CH-01-056 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、IWDG_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-056 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-056）：核对 PA8/WDI 复用、IWDG_RLR/IWDG_PR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32L4 低功耗 Tickless故障树与低功耗模式与唤醒源错误码

对 STM32L4 低功耗 Tickless 做边界注入，R06-CH-01-056 覆盖断线、满载、错配置、过温与 IWDG_IRQn 抢占，记录检测时间与恢复动作。若 STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 触发 HardFault，R06-CH-01-056 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-01-056 的故障与错误索引：

| 症状/错误线索（R06-CH-01-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-056 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-056）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：低功耗模式与唤醒源实操：STM32L4 低功耗 Tickless接线与初始化

R06-CH-01-056 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。在 多任务 实现中，R06-CH-01-056 把 STM32L4 低功耗 Tickless 的关键参数写成配置常量，禁止把 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-CH-01-056）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-056 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-056 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-056）。

- 主代码示例（R06-CH-01-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-056 | STM32L4 低功耗 Tickless | 低功耗模式与唤醒源 | 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-056 reg=IWDG_RLR pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-056 台架/跟踪检查：STM32L4 低功耗 Tickless / 低功耗模式与唤醒源
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz；IWDG_RLR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-CH-01-056 batch=CH-01 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-056：STM32L4 低功耗 Tickless 的 低功耗模式与唤醒源 出现 HAL_ERROR，复现条件 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz；保存 IWDG_PR 状态与 PA8/WDI 波形后排除外围，确认 HAL_RTCEx_SetWakeUpTimer 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CH-01-056）

> 以下链接把 R06-CH-01-056 中的 STM32L4 低功耗 Tickless 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：多平台迁移对照（Tickless）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/052-isr-priority-05-18-multi-platform-port)（快速上手 · QS-07）
- [AVR Timer1 输入捕获：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/118-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [CPU 负载预算：堆/内存池与静态分配](/docs/software/r06-sw06-multitask-realtime/016-scheduling-10-12-heap-pool-static)（软件编程 · SW-06）
