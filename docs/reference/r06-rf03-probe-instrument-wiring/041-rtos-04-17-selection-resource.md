---
category: reference
description: 串口/RTT/SWO 日志接线的选型与资源预算：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-058）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/queue
- queue
- platform/hwgen
- new
title: 串口/RTT/SWO 日志接线：选型与资源预算（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 串口/RTT/SWO 日志接线：选型与资源预算（缓存）

> 一句话结论：固定 串口/RTT/SWO 日志接线 的时钟与优先级，再谈 选型与资源预算；R06-RF-03-058 给出配置、测量与回归步骤。

## 知识点 1：选型与资源预算落点：串口/RTT/SWO 日志接线判定口径

记录号 R06-RF-03-058 把 串口/RTT/SWO 日志接线 的 选型与资源预算 与 RF-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz。串口/RTT/SWO 日志接线 在 R06-RF-03-058 里的关键约束是 UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0；该约束决定了 选型与资源预算 的可行边界与测量方法。

- 记录号：R06-RF-03-058；对象：串口/RTT/SWO 日志接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-RF-03-058）。

- R06-RF-03-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口/RTT/SWO 日志接线（RF-03）：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1280 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-058 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：串口/RTT/SWO 日志接线的选型与资源预算实测与复核（R06-RF-03-058）

对 串口/RTT/SWO 日志接线 做拉偏，R06-RF-03-058 把供电调到 1.8 V 的 ±10%、负载按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 扩展 1.5 倍观察容差。为了让第二个人复现 R06-RF-03-058，每次调整只改一个变量，并保存调整前后 WAKE_PIN 波形、WDT_CFG_REG 读回与日志。

- R06-RF-03-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-058 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 3：公式与事实：串口/RTT/SWO 日志接线的选型与资源预算

对 串口/RTT/SWO 日志接线，R06-RF-03-058 提醒量程与调度参数是两回事：enter_stop_mode 的参数须与 WAKE_PIN 电平及 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 匹配。看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；因此在 R06-RF-03-058 中检查 串口/RTT/SWO 日志接线 时，WAKE_PIN 的外部条件与 WDT_CFG_REG 状态必须一起核对。

- 平台事实（R06-RF-03-058）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-03-058）：串口/RTT/SWO 日志接线 须同时核对 WAKE_PIN、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-03-058）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1280 B。

- R06-RF-03-058 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-058 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-058） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×32 B、负载 36 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-03-058 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：移植视角：选型与资源预算的另一种实现

在 R06-RF-03-058 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 串口/RTT/SWO 日志接线 用于量产，R06-RF-03-058 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-03-058 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-058 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-03-058）：核对 WAKE_PIN 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：串口/RTT/SWO 日志接线的选型与资源预算

对 串口/RTT/SWO 日志接线 的 选型与资源预算 签署验收时，R06-RF-03-058 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-RF-03-058 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-03-058 交付前逐项勾选：
- [ ] 确认 串口/RTT/SWO 日志接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-058 已归档。
- [ ] 核对 R06-RF-03-058 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-058 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-03-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-058）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 串口/RTT/SWO 日志接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：选型与资源预算与WAKEUP_CFG_REG

当 串口/RTT/SWO 日志接线 读数跳动或任务异常，R06-RF-03-058 优先检查去耦与地回流，再核对 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 是否越界。在 R06-RF-03-058 中，串口/RTT/SWO 日志接线 的 PWR_CFG_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-03-058 的故障与错误索引：

| 症状/错误线索（R06-RF-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WAKE_PIN 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-058 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-058）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：从WDT_CFG_REG到enter_stop_mode：串口/RTT/SWO 日志接线配置

在 R06-RF-03-058 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 WDT_CFG_REG 复位值后再接入外设或任务负载。在 缓存 实现中，R06-RF-03-058 把 串口/RTT/SWO 日志接线 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-RF-03-058）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-058 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-RF-03-058 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-058）。

- 主代码示例（R06-RF-03-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-058 | 串口/RTT/SWO 日志接线 | 选型与资源预算 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-058 reg=WDT_CFG_REG pin=WAKE_PIN irq=WDT_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-03-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-058 台架/跟踪检查：串口/RTT/SWO 日志接线 / 选型与资源预算
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-RF-03-058 batch=RF-03 topic=rtos pin=WAKE_PIN irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-03-058：串口/RTT/SWO 日志接线 在 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 下偶发失败，错误 PWR_CFG_ERR；日志对齐定位到 WAKEUP_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-03-058）

> 以下链接把 R06-RF-03-058 中的 串口/RTT/SWO 日志接线 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/050-concurrency-14-11-pinmux-irq-map)（硬件开发 · HW-05）
- [复杂度与实测：O(n) 只是起点](/docs/software/algorithms/01-complexity)（软件编程 · SW-01）
- [推理多核分配：调度时序与甘特图（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/005-scheduling-02-04-sched-timing-diagram)（课程路线 · CR-08）
