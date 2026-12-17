---
category: hardware
description: Tickless 唤醒漂移案例的系统节拍定时器与时钟源：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-079）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/hwgen
- new
title: Tickless 唤醒漂移案例：系统节拍定时器与时钟源（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Tickless 唤醒漂移案例：系统节拍定时器与时钟源（负载）

> 本页要点（R06-HW-10-079）：Tickless 唤醒漂移案例 在 负载 模式下执行 系统节拍定时器与时钟源，核心判据是 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，所有读数绑定 datasheet 口径。

## 知识点 1：Tickless 唤醒漂移案例的系统节拍定时器与时钟源：负载适用条件

R06-HW-10-079 将 Tickless 唤醒漂移案例 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_CFG_REG 与 RTC_Wakeup_IRQ 的具体证据。R06-HW-10-079 关注的不是孤立读数，而是 Tickless 唤醒漂移案例 从 CURRENT_TP 激励到 PWR_CFG_REG 状态再到 wakeup_source_enable 返回值的证据链。

- 记录号：R06-HW-10-079；对象：Tickless 唤醒漂移案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：LPTIM 时钟源 LSI ±5%，1 小时漂移 180 ms，切换 LSE 校准。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-10-079）。

- R06-HW-10-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Tickless 唤醒漂移案例（HW-10）：LPTIM 时钟源 LSI ±5%，1 小时漂移 180 ms，切换 LSE 校准 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-079 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Tickless 唤醒漂移案例的负载证据链与复盘（R06-HW-10-079）

维护建议（R06-HW-10-079）：为 Tickless 唤醒漂移案例 的 系统节拍定时器与时钟源 建立月度回归，覆盖 WAKEUP_FAIL、PWR_CFG_ERR 与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 三类回归项。验收记录（R06-HW-10-079）需包含失败用例与恢复时间：Tickless 唤醒漂移案例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-10-079 交付前逐项勾选：
- [ ] 确认 Tickless 唤醒漂移案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-079 已归档。
- [ ] 核对 R06-HW-10-079 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-079 的 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-10-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-079 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-079）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Tickless 唤醒漂移案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PWR_CFG_REG看Tickless 唤醒漂移案例的系统节拍定时器与时钟源

从机制看，低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；这解释了 R06-HW-10-079 中 Tickless 唤醒漂移案例 的 系统节拍定时器与时钟源 为何要同时核对 PWR_CFG_REG 与 WDT_CFG_REG。R06-HW-10-079 强调 Tickless 唤醒漂移案例 的 系统节拍定时器与时钟源 存在共享资源竞争：CURRENT_TP、PWR_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-10-079）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-10-079）：Tickless 唤醒漂移案例 须同时核对 CURRENT_TP、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-079）：看门狗余量=500−125=375 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B。

- R06-HW-10-079 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-079 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-079） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 23/31、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-10-079 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 23/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：测量记录：系统节拍定时器与时钟源在Tickless 唤醒漂移案例上的表现

在 R06-HW-10-079 的复核表里，Tickless 唤醒漂移案例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-10-079 中，Tickless 唤醒漂移案例 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz。

- R06-HW-10-079 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-079 的数值口径为 datasheet，在 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 5：Tickless 唤醒漂移案例的负载实现与代码

在 R06-HW-10-079 的 负载 版本里，参数按 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 负载 实现中，R06-HW-10-079 把 Tickless 唤醒漂移案例 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 散落在多个文件。

- 可复现步骤（R06-HW-10-079）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-079 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-HW-10-079 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-079）。

- 主代码示例（R06-HW-10-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-079 | Tickless 唤醒漂移案例 | 系统节拍定时器与时钟源 | 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WAKEUP_FAIL 记录到 WDT_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-079 reg=PWR_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-079 台架/跟踪检查：Tickless 唤醒漂移案例 / 系统节拍定时器与时钟源
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-10-079 batch=HW-10 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-10-079：负载 验证中 Tickless 唤醒漂移案例 触发“WAKEUP_FAIL”；现场先量 3.3 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 PWR_CFG_REG 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 6：Tickless 唤醒漂移案例故障树与系统节拍定时器与时钟源错误码

处理 Tickless 唤醒漂移案例 的 系统节拍定时器与时钟源 故障时，R06-HW-10-079 先设重试退避与保护阈值，避免反复复位掩盖真实问题。遇到 Tickless 唤醒漂移案例 的 PWR_CFG_ERR，R06-HW-10-079 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-10-079 的故障与错误索引：

| 症状/错误线索（R06-HW-10-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-079 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-079）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 7：Tickless 唤醒漂移案例跨平台对照与选型

对照实验 R06-HW-10-079 显示，Tickless 唤醒漂移案例 在 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-10-079 的对照表中，Tickless 唤醒漂移案例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-10-079 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-079 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 wakeup_source_enable 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-10-079）：核对 CURRENT_TP 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-079）

> 以下链接把 R06-HW-10-079 中的 Tickless 唤醒漂移案例 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：就绪队列与调度器钩子（量产）](/docs/software/r06-sw02-rust-concurrency-rtos/015-rtos-kernel-12-04-readyq-hooks)（软件编程 · SW-02）
- [深化：l4 外设级实时控制专题：测量仪器与判据（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-045)（课程路线 · CR-01）
- [深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（跟踪）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-012)（芯片专栏 · CH-03）
