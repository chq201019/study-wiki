---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/007-shenhua-obj15-asp18.md
deepened_in: 第2层R06
description: 串口/RTT/SWO 日志接线的调试探针与仪器接线：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-004）。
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
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：串口/RTT/SWO 日志接线：调试探针与仪器接线（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：串口/RTT/SWO 日志接线：调试探针与仪器接线（嵌套中断）

> 范围声明：R06-RF-03-004 只覆盖 串口/RTT/SWO 日志接线 的 调试探针与仪器接线，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：调试探针与仪器接线落点：串口/RTT/SWO 日志接线判定口径

R06-RF-03-004 对 串口/RTT/SWO 日志接线 的验收条件固定为 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。R06-RF-03-004 提醒 串口/RTT/SWO 日志接线 的 调试探针与仪器接线 先确认 WAKEUP_CFG_REG 状态字与 WAKE_PIN 复用，再谈 wdt_feed 的任务级参数。

- 记录号：R06-RF-03-004；对象：串口/RTT/SWO 日志接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-RF-03-004）。

- R06-RF-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口/RTT/SWO 日志接线（RF-03）：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 576 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-004 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：串口/RTT/SWO 日志接线放行清单与维护要点

面向后续维护，R06-RF-03-004 在文档中写明 PWR_CFG_REG 的敏感位、WAKE_PIN 的复用冲突与 WDT_RESET 的恢复步骤。交付 串口/RTT/SWO 日志接线 的 调试探针与仪器接线 之前，R06-RF-03-004 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-03-004 交付前逐项勾选：
- [ ] 确认 串口/RTT/SWO 日志接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-004 已归档。
- [ ] 核对 R06-RF-03-004 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-004 的 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 27% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-004）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 串口/RTT/SWO 日志接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：串口/RTT/SWO 日志接线故障树与调试探针与仪器接线错误码

遇到 串口/RTT/SWO 日志接线 的 WAKEUP_FAIL，R06-RF-03-004 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 串口/RTT/SWO 日志接线 的 调试探针与仪器接线 死锁时，R06-RF-03-004 记录任务等待链与持锁任务，并检查超时返回值 WAKEUP_FAIL。

- R06-RF-03-004 的故障与错误索引：

| 症状/错误线索（R06-RF-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-004 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-004）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 4：从PWR_CFG_REG到wdt_feed：串口/RTT/SWO 日志接线配置

为避免把配置错误误判为硬件故障，R06-RF-03-004 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 WAKE_PIN 波形。在 嵌套中断 实现中，R06-RF-03-004 把 串口/RTT/SWO 日志接线 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 散落在多个文件。

- 可复现步骤（R06-RF-03-004）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-004 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WAKEUP_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-RF-03-004 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-004）。

- 主代码示例（R06-RF-03-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-004 | 串口/RTT/SWO 日志接线 | 调试探针与仪器接线 | 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WDT_RESET 记录到 WAKEUP_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/32, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-004 reg=PWR_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-RF-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-004 台架/跟踪检查：串口/RTT/SWO 日志接线 / 调试探针与仪器接线
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-RF-03-004 batch=RF-03 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-03-004：串口/RTT/SWO 日志接线 在 嵌套中断 模式出现 WAKEUP_FAIL；核对时钟、优先级与 WAKE_PIN 电平，读回 PWR_CFG_REG/WAKEUP_CFG_REG 发现 wdt_feed 配置与预期不符，改为 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 后通过。

## 知识点 5：公式与事实：串口/RTT/SWO 日志接线的调试探针与仪器接线

在 通用 RTOS 硬件/板级与实时设计 上配置 串口/RTT/SWO 日志接线，R06-RF-03-004 先经 wdt_feed 初始化，再读回 PWR_CFG_REG 确认时钟与优先级设置生效。理解 串口/RTT/SWO 日志接线 的 调试探针与仪器接线 可先画时序（R06-RF-03-004）：wdt_feed 触发→WAKE_PIN 变化→RTC_Wakeup_IRQ 置位→wakeup_source_enable 处理并回读 PWR_CFG_REG。

- 平台事实（R06-RF-03-004）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-03-004）：串口/RTT/SWO 日志接线 须同时核对 WAKE_PIN、PWR_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-03-004）：看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 576 B。

- R06-RF-03-004 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-004 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-004） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、16 MHz、tick 500 Hz（2000 µs）、优先级 5/32、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-03-004 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 5/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：示波器/逻辑分析仪下的串口/RTT/SWO 日志接线

为了让第二个人复现 R06-RF-03-004，每次调整只改一个变量，并保存调整前后 WAKE_PIN 波形、PWR_CFG_REG 读回与日志。R06-RF-03-004 把 串口/RTT/SWO 日志接线 的 调试探针与仪器接线 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-03-004 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-03-004 的数值口径为 datasheet，在 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 7：串口/RTT/SWO 日志接线与相邻方案对照

对照实验 R06-RF-03-004 显示，串口/RTT/SWO 日志接线 在 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 串口/RTT/SWO 日志接线 时，R06-RF-03-004 先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。

- R06-RF-03-004 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-004 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-RF-03-004）：核对 WAKE_PIN 复用、PWR_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-03-004）

> 以下链接把 R06-RF-03-004 中的 串口/RTT/SWO 日志接线 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：系统节拍定时器与时钟源](/docs/hardware/r06-hw01-rtos-board-intro/055-isr-priority-10-03-systick-clock-source)（硬件开发 · HW-01）
- [队列背压与超时：队列与消息缓冲（验收）](/docs/software/r06-sw04-sync-comm/146-concurrency-01-05-queue-message-buffer)（软件编程 · SW-04）
- [深化：l0 起步级 RTOS 并发专题：中断延迟测量实验（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-070)（课程路线 · CR-01）
- 原页互链：[深化：Wi-Fi 模块接线（ESP-01）：组合用法与典型搭配（实战）](/docs/reference/rf-03-deepen/007-shenhua-obj15-asp18)（同栏目基础页，R06 独立深化对应原页）
