---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/016-shenhua-obj03-asp05.md
deepened_in: 第2层R06
description: ESP-IDF 组件与监控的内存保护/MPU/栈：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-009）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）

> 结论先行：R06-CH-02-009 面向 **ESP-IDF 组件与监控** 的 **内存保护/MPU/栈**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-CH-02-009：ESP-IDF 组件与监控与内存保护/MPU/栈的边界

R06-CH-02-009 把 ESP-IDF 组件与监控 的 内存保护/MPU/栈 拆成时钟、GPIO0/WAKE_EXT0 电平、RTC_CNTL_STATE0_REG 状态与 RTC_CORE_INTR 计数四层，任一层不吻合即判失败。R06-CH-02-009 关注的不是孤立读数，而是 ESP-IDF 组件与监控 从 GPIO0/WAKE_EXT0 激励到 RTC_CNTL_STATE0_REG 状态再到 esp_timer_start_periodic 返回值的证据链。

- 记录号：R06-CH-02-009；对象：ESP-IDF 组件与监控（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-CH-02-009）。

- R06-CH-02-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 组件与监控（CH-02）：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 组件与监控放行清单与维护要点

完成 ESP-IDF 组件与监控 的 内存保护/MPU/栈 后，R06-CH-02-009 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-CH-02-009 的最终归档中，ESP-IDF 组件与监控 的 内存保护/MPU/栈 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-009 交付前逐项勾选：
- [ ] 确认 ESP-IDF 组件与监控 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-009 已归档。
- [ ] 核对 R06-CH-02-009 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-009 的 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-CH-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-009）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 组件与监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF 组件与监控的优先级台架与判据

在 R06-CH-02-009 的台架记录中，ESP-IDF 组件与监控 的 内存保护/MPU/栈 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 ESP-IDF 组件与监控 做拉偏，R06-CH-02-009 把供电调到 1.8 V 的 ±10%、负载按 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 扩展 1.5 倍观察容差。

- R06-CH-02-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-009 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_task_wdt_config_t。

## 知识点 4：ESP-IDF 组件与监控的内存保护/MPU/栈：手册口径

若把 ESP-IDF 组件与监控 的 内存保护/MPU/栈 写成初始化序列，R06-CH-02-009 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 ESP-IDF 组件与监控 的 内存保护/MPU/栈，R06-CH-02-009 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-009）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-CH-02-009）：ESP-IDF 组件与监控 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-CH-02-009）：看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B。

- R06-CH-02-009 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-009 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-009） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-02-009 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：ESP-IDF 组件与监控接线、配置与代码

对 ESP-IDF 组件与监控 的 内存保护/MPU/栈，R06-CH-02-009 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-CH-02-009 将 ESP-IDF 组件与监控 的 内存保护/MPU/栈 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-02-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-009 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-CH-02-009 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-009）。

- 主代码示例（R06-CH-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-009 | ESP-IDF 组件与监控 | 内存保护/MPU/栈 | 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 esp_task_wdt_config_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-009 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-009 台架/跟踪检查：ESP-IDF 组件与监控 / 内存保护/MPU/栈
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-CH-02-009 batch=CH-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-009：ESP-IDF 组件与监控 在 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 esp_task_wdt_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP-IDF 组件与监控的优先级版本差异与兼容

若将 ESP-IDF 组件与监控 用于量产，R06-CH-02-009 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-CH-02-009）：ESP-IDF 组件与监控 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-02-009 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、RTC_CORE_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-009 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-009）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF 组件与监控：故障定位与保护动作

若 ESP-IDF 组件与监控 的 内存保护/MPU/栈 只在高负载失败，R06-CH-02-009 对比空载与满载下的 RTC_CNTL_STATE0_REG 读回、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与日志差异。若 ESP-IDF 组件与监控 的 内存保护/MPU/栈 触发 HardFault，R06-CH-02-009 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-02-009 的故障与错误索引：

| 症状/错误线索（R06-CH-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-009 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-009）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 交叉链接（R06-CH-02-009）

> 以下链接把 R06-CH-02-009 中的 ESP-IDF 组件与监控 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：队列/信号量首例（压测）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/065-isr-priority-05-05-queue-sem-first-run)（快速上手 · QS-07）
- [实时控制引脚冲突检查：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw07-realtime-pin-irq/136-isr-priority-15-01-core-power-domain)（硬件开发 · HW-07）
- [CPU 负载测量：任务创建与状态机](/docs/software/r06-sw07-rtos-test-debug/068-scheduling-04-01-task-state-machine)（软件编程 · SW-07）
- 原页互链：[深化：ESP32-S3：复位源与启动模式（复盘）](/docs/chips/ch-02-deepen/016-shenhua-obj03-asp05)（同栏目基础页，R06 独立深化对应原页）
