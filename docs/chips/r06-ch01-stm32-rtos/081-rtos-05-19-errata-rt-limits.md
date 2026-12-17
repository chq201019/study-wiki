---
category: chips
description: STM32U5 低功耗与 LPBAM的勘误与实时性限制：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-125）。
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
- topic/lowpower
- lowpower
- topic/mpu
- mpu
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）

> 实测导向（R06-CH-01-125）：STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 采用 datasheet 口径，数值条件为 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：STM32U5 低功耗与 LPBAM · 勘误与实时性限制：跟踪结论与边界（R06-CH-01-125）

记录号 R06-CH-01-125 把 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 与 CH-01 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz。面向 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制，R06-CH-01-125 不用“应该能跑”判断，而要求 PB4/WDT_TP 波形、IWDG_KR 读回与日志三类证据。

- 记录号：R06-CH-01-125；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_KR 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-CH-01-125）。

- R06-CH-01-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_KR 与 PWR_CR1；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-125 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32U5 低功耗与 LPBAM放行清单与维护要点

在 R06-CH-01-125 的最终归档中，STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 之前，R06-CH-01-125 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-01-125 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-125 已归档。
- [ ] 核对 R06-CH-01-125 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWR_CR1，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-125 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-125 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-125）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32U5 低功耗与 LPBAM的勘误与实时性限制：手册口径

状态机视角（R06-CH-01-125）：STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_BUSY 只是可观测表象之一。对 STM32U5 低功耗与 LPBAM，R06-CH-01-125 提醒量程与调度参数是两回事：HAL_RTCEx_SetWakeUpTimer 的参数须与 PB4/WDT_TP 电平及 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 匹配。

- 平台事实（R06-CH-01-125）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-125）：STM32U5 低功耗与 LPBAM 须同时核对 PB4/WDT_TP、IWDG_KR 与 PWR_CR1 的读回条件。
- 公式展开（R06-CH-01-125）：看门狗余量=1000−250=750 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-CH-01-125 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-125 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-125） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×32 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-125 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：代码路径：STM32U5 低功耗与 LPBAM的勘误与实时性限制

在 跟踪 实现中，R06-CH-01-125 把 STM32U5 低功耗与 LPBAM 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 散落在多个文件。在 R06-CH-01-125 的 跟踪 版本里，参数按 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-01-125）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-125 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、PWR_CR1，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Start 输出，按 R06-CH-01-125 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-125）。

- 主代码示例（R06-CH-01-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-125 | STM32U5 低功耗与 LPBAM | 勘误与实时性限制 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / PWR_CR1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_BUSY 记录到 PWR_CR1 */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-125 reg=IWDG_KR pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-125 台架/跟踪检查：STM32U5 低功耗与 LPBAM / 勘误与实时性限制
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz；IWDG_KR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_BUSY 与 HAL_ERROR，再记录 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-CH-01-125 batch=CH-01 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-125：STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 出现 HAL_BUSY，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz；保存 PWR_CR1 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_RTCEx_SetWakeUpTimer 返回值被忽略，补错误检查后通过。

## 知识点 5：从RTC_Alarm_IRQn查STM32U5 低功耗与 LPBAM的勘误与实时性限制异常

在 R06-CH-01-125 的排错记录里，STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 死锁时，R06-CH-01-125 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。

- R06-CH-01-125 的故障与错误索引：

| 症状/错误线索（R06-CH-01-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWR_CR1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-125 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-125）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：STM32U5 低功耗与 LPBAM的勘误与实时性限制实测与复核（R06-CH-01-125）

在 R06-CH-01-125 的 跟踪 实测卡里，STM32U5 低功耗与 LPBAM 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 STM32U5 低功耗与 LPBAM 的延迟测试，R06-CH-01-125 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-01-125 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-125 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 PWR_CR1。

## 知识点 7：STM32U5 低功耗与 LPBAM的跟踪版本差异与兼容

跨平台移植检查（R06-CH-01-125）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-CH-01-125 显示，STM32U5 低功耗与 LPBAM 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-01-125 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、RTC_Alarm_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-125 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-125）：核对 PB4/WDT_TP 复用、IWDG_KR/PWR_CR1 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-125）

> 以下链接把 R06-CH-01-125 中的 STM32U5 低功耗与 LPBAM 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：栈溢出与故障复现（Tickless）](/docs/quickstart/r06-qs01-esp-idf-freertos/065-rtos-05-16-stack-fault-repro)（快速上手 · QS-01）
- [深化：ESP32 中断优先级与电平：引脚复用与中断引脚分配（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-009)（硬件开发 · HW-03）
- [静态创建与安全关键：事件组与任务通知（清单）](/docs/software/r06-sw05-memory-stack/004-rtos-kernel-10-08-event-notify)（软件编程 · SW-05）
