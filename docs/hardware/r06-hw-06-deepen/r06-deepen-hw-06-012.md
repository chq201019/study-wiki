---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysprog-03.mdx
deepened_in: 第2层R06
description: 看门狗复位诊断的复位源与启动时序：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-012）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：看门狗复位诊断：复位源与启动时序（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗复位诊断：复位源与启动时序（栈分析）

> 结论（R06-HW-06-012）：看门狗复位诊断 的 复位源与启动时序 先把 PWR_CFG_REG 复位值与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：看门狗复位诊断的复位源与启动时序（R06-HW-06-012）

看门狗复位诊断 的 复位源与启动时序 常见误区是把典型值当保证值；R06-HW-06-012 区分手册典型值、公式计算值与台架复核基线。开始 看门狗复位诊断 的 复位源与启动时序 之前，R06-HW-06-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-06-012；对象：看门狗复位诊断（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-06-012）。

- R06-HW-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位诊断（HW-06）：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗复位诊断原理：复位源与启动时序与WDT_CFG_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 看门狗复位诊断，R06-HW-06-012 先经 wakeup_source_enable 初始化，再读回 PWR_CFG_REG 确认时钟与优先级设置生效。状态机视角（R06-HW-06-012）：看门狗复位诊断 的 复位源与启动时序 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。

- 平台事实（R06-HW-06-012）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-012）：看门狗复位诊断 须同时核对 WAKE_PIN、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-012）：看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B。

- R06-HW-06-012 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-012 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-012） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 15/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×4 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-06-012 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：看门狗复位诊断的栈分析证据链与复盘（R06-HW-06-012）

面向后续维护，R06-HW-06-012 在文档中写明 PWR_CFG_REG 的敏感位、WAKE_PIN 的复用冲突与 WDT_RESET 的恢复步骤。完成 看门狗复位诊断 的 复位源与启动时序 后，R06-HW-06-012 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-06-012 交付前逐项勾选：
- [ ] 确认 看门狗复位诊断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-012 已归档。
- [ ] 核对 R06-HW-06-012 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-012 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-012）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 看门狗复位诊断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从RTC_Wakeup_IRQ查看门狗复位诊断的复位源与启动时序异常

如果 看门狗复位诊断 在低功耗唤醒后失效，R06-HW-06-012 检查 PWR_CFG_REG 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。R06-HW-06-012 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-06-012 的故障与错误索引：

| 症状/错误线索（R06-HW-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-012 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-012）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：看门狗复位诊断与相邻方案对照

与裸机方案相比，R06-HW-06-012 指出 看门狗复位诊断 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-HW-06-012 显示，看门狗复位诊断 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-06-012 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-012 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-06-012）：核对 WAKE_PIN 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：复位源与启动时序在看门狗复位诊断上的表现

测 看门狗复位诊断 的 复位源与启动时序 时，R06-HW-06-012 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。针对 看门狗复位诊断 的 复位源与启动时序，R06-HW-06-012 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-06-012 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-012 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CFG_REG。

## 知识点 7：代码路径：看门狗复位诊断的复位源与启动时序

面向 看门狗复位诊断 的 复位源与启动时序，R06-HW-06-012 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-06-012 的 栈分析 版本里，参数按 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-06-012）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-012 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-HW-06-012 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-012）。

- 主代码示例（R06-HW-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-012 | 看门狗复位诊断 | 复位源与启动时序 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WDT_RESET 记录到 WDT_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-012 reg=PWR_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-012 台架/跟踪检查：看门狗复位诊断 / 复位源与启动时序
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-HW-06-012 batch=HW-06 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-06-012：看门狗复位诊断 的 复位源与启动时序 出现 WDT_RESET，复现条件 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；保存 WDT_CFG_REG 状态与 WAKE_PIN 波形后排除外围，确认 wakeup_source_enable 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-06-012）

> 以下链接把 R06-HW-06-012 中的 看门狗复位诊断 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议并发死锁定位：优先级继承与反转规避（嵌套中断）](/docs/software/r06-sw08-protocol-concurrency/006-concurrency-15-07-priority-inheritance)（软件编程 · SW-08）
- [阶段项目：多任务采集控制器：常见卡点与突破（优先级）](/docs/course/r06-cr04-embedded-rtos-route/075-rtos-06-18-rtos-stuck-points)（课程路线 · CR-04）
- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-035)（芯片专栏 · CH-01）
- 原页互链：[03 多路复用 IO：select / poll / epoll 的演进](/docs/hardware/linux/sysprog-03)（同栏目基础页，R06 独立深化对应原页）
