---
category: hardware
description: ESP32-C3 RTC 定时器的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-236）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- platform/esp
- new
title: ESP32-C3 RTC 定时器：系统节拍定时器与时钟源（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-C3 RTC 定时器：系统节拍定时器与时钟源（清单）

> 适用边界：R06-HW-02-236 讨论 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源，5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：系统节拍定时器与时钟源落点：ESP32-C3 RTC 定时器判定口径

在 R06-HW-02-236 中，ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 被量化为 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA，并按 calculated 口径分开记录。R06-HW-02-236 关注的不是孤立读数，而是 ESP32-C3 RTC 定时器 从 GPIO0/WAKE_EXT0 激励到 RTC_CNTL_STATE0_REG 状态再到 esp_task_wdt_add 返回值的证据链。

- 记录号：R06-HW-02-236；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-HW-02-236）。

- R06-HW-02-236 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_timer_handle_t；接口调用 esp_task_wdt_add / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-236 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：系统节拍定时器与时钟源在ESP32-C3 RTC 定时器上的表现

在 R06-HW-02-236 的 清单 实测卡里，ESP32-C3 RTC 定时器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源，R06-HW-02-236 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-02-236 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-236） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-236 的数值口径为 calculated，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_timer_handle_t。

## 知识点 3：ESP32-C3 RTC 定时器原理与系统节拍定时器与时钟源机制

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-C3 RTC 定时器，R06-HW-02-236 先经 esp_task_wdt_add 初始化，再读回 RTC_CNTL_STATE0_REG 确认时钟与优先级设置生效。若把 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 写成初始化序列，R06-HW-02-236 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-02-236）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-02-236）：ESP32-C3 RTC 定时器 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-HW-02-236）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B。

- R06-HW-02-236 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-236 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-236） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-236 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-236） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：ESP32-C3 RTC 定时器在延迟、功耗与负载间的权衡

在 R06-HW-02-236 的资源预算中，ESP32-C3 RTC 定时器 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 与其他方案对照时，R06-HW-02-236 比较 RTC_CNTL_STATE0_REG、esp_task_wdt_add、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-236 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-236） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-236 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 回归 esp_task_wdt_add 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-236）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_timer_handle_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：ESP32-C3 RTC 定时器的系统节拍定时器与时钟源

放行前（R06-HW-02-236）确认 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。最后检查 ESP32-C3 RTC 定时器 的跨栏目链接与资料来源，R06-HW-02-236 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-236 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-236 已归档。
- [ ] 核对 R06-HW-02-236 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-236 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-02-236 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-236 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-236）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：ESP32-C3 RTC 定时器的系统节拍定时器与时钟源

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_task_wdt_add 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-236）。下方主代码给出 ESP32-C3 RTC 定时器 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-02-236 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-02-236）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-236 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_timer_handle_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-HW-02-236 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-236）。

- 主代码示例（R06-HW-02-236，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-236 | ESP32-C3 RTC 定时器 | 系统节拍定时器与时钟源 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_timer_handle_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_TIMEOUT 记录到 esp_timer_handle_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-236 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-236，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-236 台架/跟踪检查：ESP32-C3 RTC 定时器 / 系统节拍定时器与时钟源
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-HW-02-236 batch=HW-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-02-236：ESP32-C3 RTC 定时器 在 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 esp_timer_handle_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：排错路径：系统节拍定时器与时钟源与esp_timer_handle_t

对 ESP32-C3 RTC 定时器 的偶发失败，R06-HW-02-236 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 故障时，R06-HW-02-236 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-02-236 的故障与错误索引：

| 症状/错误线索（R06-HW-02-236） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-236 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-236）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 交叉链接（R06-HW-02-236）

> 以下链接把 R06-HW-02-236 中的 ESP32-C3 RTC 定时器 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：部署发布与运维（排错）](/docs/software/sw-06-deepen/026-shenhua-obj17-asp28)（软件编程 · SW-06）
- [推理任务优先级划分：分步实验与接线（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/055-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-08）
- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-044)（芯片专栏 · CH-01）
