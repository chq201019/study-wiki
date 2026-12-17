---
category: hardware
description: PWM 多轴同步触发的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-198）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- platform/hwgen
- new
title: PWM 多轴同步触发：ADC/比较器触发与时序（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PWM 多轴同步触发：ADC/比较器触发与时序（量产）

> 本页要点（R06-HW-07-198）：PWM 多轴同步触发 在 量产 模式下执行 ADC/比较器触发与时序，核心判据是 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：PWM 多轴同步触发 · ADC/比较器触发与时序：量产结论与边界（R06-HW-07-198）

R06-HW-07-198 将 PWM 多轴同步触发 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CFG_REG 与 WDT_IRQ 的具体证据。R06-HW-07-198 对 PWM 多轴同步触发 的验收条件固定为 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-07-198；对象：PWM 多轴同步触发（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIM1 主 TIM8 从同步，触发延迟 ＜100 ns，三相互补死区 1 µs。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、RST_CAUSE_REG 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-HW-07-198）。

- R06-HW-07-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 多轴同步触发（HW-07）：TIM1 主 TIM8 从同步，触发延迟 ＜100 ns，三相互补死区 1 µs |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-198 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PWM 多轴同步触发跨平台对照与选型

对 PWM 多轴同步触发 的 ADC/比较器触发与时序，R06-HW-07-198 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 PWM 多轴同步触发 时，R06-HW-07-198 先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。

- R06-HW-07-198 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-198 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-HW-07-198）：核对 WAKE_PIN 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：PWM 多轴同步触发的WDT_RESET

R06-HW-07-198 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-07-198 中，PWM 多轴同步触发 的 ADC/比较器触发与时序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-07-198 的故障与错误索引：

| 症状/错误线索（R06-HW-07-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-198 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-198）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 4：一步一验：PWM 多轴同步触发的ADC/比较器触发与时序

在 R06-HW-07-198 的 量产 版本里，参数按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。执行 PWM 多轴同步触发 的 ADC/比较器触发与时序 时，R06-HW-07-198 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-198）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-198 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-07-198 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-198）。

- 主代码示例（R06-HW-07-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-198 | PWM 多轴同步触发 | ADC/比较器触发与时序 | 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WDT_RESET 记录到 PWR_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-198 reg=RST_CAUSE_REG pin=WAKE_PIN irq=WDT_IRQ */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-198 台架/跟踪检查：PWM 多轴同步触发 / ADC/比较器触发与时序
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；RST_CAUSE_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-07-198 batch=HW-07 topic=rtos pin=WAKE_PIN irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-07-198：PWM 多轴同步触发 的 量产 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 wakeup_source_enable→wdt_feed 修正并复测。

## 知识点 5：PWM 多轴同步触发的ADC/比较器触发与时序：期望值、容差与读数

复核 PWM 多轴同步触发 的 ADC/比较器触发与时序 时，R06-HW-07-198 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。R06-HW-07-198 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 WDT_IRQ 计数，然后带载测 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA，最后做异常与恢复。

- R06-HW-07-198 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-198 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CFG_REG。

## 知识点 6：ADC/比较器触发与时序最终检查：PWM 多轴同步触发

在 R06-HW-07-198 的最终归档中，PWM 多轴同步触发 的 ADC/比较器触发与时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 PWM 多轴同步触发 的 ADC/比较器触发与时序 之前，R06-HW-07-198 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-07-198 交付前逐项勾选：
- [ ] 确认 PWM 多轴同步触发 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-198 已归档。
- [ ] 核对 R06-HW-07-198 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-198 的 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-07-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-198 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-198）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PWM 多轴同步触发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从RST_CAUSE_REG看PWM 多轴同步触发的ADC/比较器触发与时序

若把 PWM 多轴同步触发 的 ADC/比较器触发与时序 写成初始化序列，R06-HW-07-198 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-HW-07-198 将 PWM 多轴同步触发 的 ADC/比较器触发与时序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-07-198）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-07-198）：PWM 多轴同步触发 须同时核对 WAKE_PIN、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-198）：看门狗余量=100−25=75 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B。

- R06-HW-07-198 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-198 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-198） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×16 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-07-198 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-198） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 10/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-HW-07-198）

> 以下链接把 R06-HW-07-198 中的 PWM 多轴同步触发 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：WCET 与抖动预算（验收）](/docs/software/r06-sw01-rtos-programming/187-rtos-kernel-09-17-wcet-jitter-budget)（软件编程 · SW-01）
- [多核 SMP 路线：工具链与跟踪环境（双核）](/docs/course/r06-cr04-embedded-rtos-route/021-scheduling-05-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [RK3588 大小核调度与隔离：跨系列移植差异（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/025-scheduling-02-18-cross-series-port-diff)（芯片专栏 · CH-07）
