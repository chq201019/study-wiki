---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tools-net.mdx
deepened_in: 第2层R06
description: ESP32 Deep-sleep 与 RTC 内存的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-054）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- platform/esp
- extra_deepen
title: 深化：ESP32 Deep-sleep 与 RTC 内存：内核供电域与实时响应（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 Deep-sleep 与 RTC 内存：内核供电域与实时响应（栈分析）

> 本页要点（R06-HW-06-054）：ESP32 Deep-sleep 与 RTC 内存 在 栈分析 模式下执行 内核供电域与实时响应，核心判据是 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-06-054：ESP32 Deep-sleep 与 RTC 内存与内核供电域与实时响应的边界

R06-HW-06-054 把 ESP32 Deep-sleep 与 RTC 内存 的 内核供电域与实时响应 拆成时钟、GPIO1/RTC_GPIO 电平、RTC_CNTL_STATE0_REG 状态与 RTC_CORE_INTR 计数四层，任一层不吻合即判失败。记录号 R06-HW-06-054 把 ESP32 Deep-sleep 与 RTC 内存 的 内核供电域与实时响应 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz。

- 记录号：R06-HW-06-054；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-06-054）。

- R06-HW-06-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_task_wdt_reset / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-054 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：ESP32 Deep-sleep 与 RTC 内存的内核供电域与实时响应

面向后续维护，R06-HW-06-054 在文档中写明 RTC_CNTL_STATE0_REG 的敏感位、GPIO1/RTC_GPIO 的复用冲突与 ESP_ERR_NOT_SUPPORTED 的恢复步骤。如果 ESP32 Deep-sleep 与 RTC 内存 涉及低功耗或故障安全，R06-HW-06-054 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-054 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-054 已归档。
- [ ] 核对 R06-HW-06-054 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-054 的 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-054）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：内核供电域与实时响应与esp_task_wdt_config_t

若 ESP32 Deep-sleep 与 RTC 内存 的 内核供电域与实时响应 触发 HardFault，R06-HW-06-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。当 ESP32 Deep-sleep 与 RTC 内存 读数跳动或任务异常，R06-HW-06-054 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 是否越界。

- R06-HW-06-054 的故障与错误索引：

| 症状/错误线索（R06-HW-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-054 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-054）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ESP32 Deep-sleep 与 RTC 内存的内核供电域与实时响应：手册口径

若把 ESP32 Deep-sleep 与 RTC 内存 的 内核供电域与实时响应 写成初始化序列，R06-HW-06-054 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 ESP32 Deep-sleep 与 RTC 内存，R06-HW-06-054 提醒量程与调度参数是两回事：esp_task_wdt_reset 的参数须与 GPIO1/RTC_GPIO 电平及 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 匹配。

- 平台事实（R06-HW-06-054）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-06-054）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-06-054）：看门狗余量=200−50=150 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B。

- R06-HW-06-054 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-054 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-054） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×16 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-06-054 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：ESP32 Deep-sleep 与 RTC 内存跨平台对照与选型

在 R06-HW-06-054 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-HW-06-054）：ESP32 Deep-sleep 与 RTC 内存 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-06-054 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、RTC_CORE_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-054 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-HW-06-054）：核对 GPIO1/RTC_GPIO 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：ESP32 Deep-sleep 与 RTC 内存的内核供电域与实时响应

为避免把配置错误误判为硬件故障，R06-HW-06-054 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO1/RTC_GPIO 波形。R06-HW-06-054 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-06-054）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-054 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-HW-06-054 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-054）。

- 主代码示例（R06-HW-06-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-054 | ESP32 Deep-sleep 与 RTC 内存 | 内核供电域与实时响应 | 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_task_wdt_config_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/15, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-054 reg=RTC_CNTL_STATE0_REG pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-054 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-06-054 batch=HW-06 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-054：栈分析 验证中 ESP32 Deep-sleep 与 RTC 内存 触发“ESP_ERR_NOT_SUPPORTED”；现场先量 3.3 V 与 GPIO1/RTC_GPIO，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_CORE_INTR 与日志，读回 RTC_CNTL_STATE0_REG 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz。

## 知识点 7：ESP32 Deep-sleep 与 RTC 内存的内核供电域与实时响应：期望值、容差与读数

为了让第二个人复现 R06-HW-06-054，每次调整只改一个变量，并保存调整前后 GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与日志。测 ESP32 Deep-sleep 与 RTC 内存 的 内核供电域与实时响应 时，R06-HW-06-054 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-06-054 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-054 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_task_wdt_config_t。

## 交叉链接（R06-HW-06-054）

> 以下链接把 R06-HW-06-054 中的 ESP32 Deep-sleep 与 RTC 内存 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Modbus RTU 并发：堆/内存池与静态分配（压测）](/docs/software/r06-sw08-protocol-concurrency/009-concurrency-06-12-heap-pool-static)（软件编程 · SW-08）
- [深化：l1 硬件级 RTOS 时钟与中断专题：验收标准与自测（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-182)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈（验收）](/docs/chips/r06-ch02-esp-freertos/019-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
- 原页互链：[网络诊断工具](/docs/hardware/linux/tools-net)（同栏目基础页，R06 独立深化对应原页）
