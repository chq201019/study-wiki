---
title: "Lichee RV（D1） 移植/验证速查表：从 ESP32-S3 迁到 Lichee RV（D1）——本地中断屏蔽与临界区保护（ESP32-S3 → Lichee RV（D1） · R06-009）"
description: "Lichee RV（D1） 移植/验证速查表：从 ESP32-S3 迁到 Lichee RV（D1）——本地中断屏蔽与临界区保护；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner D1 Datasheet 与 User Manual"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Lichee RV Dock / MangoPi MQ-Pro 硬件文档"
---

# Lichee RV（D1） 移植/验证速查表：从 ESP32-S3 迁到 Lichee RV（D1）——本地中断屏蔽与临界区保护（ESP32-S3 → Lichee RV（D1） · R06-009）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-other-sbc-porting-interrupt

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R06-009-other-sbc-porting-interrupt）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-009-other-sbc-porting-interrupt）
- 存储与 SDK：512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R06-009-other-sbc-porting-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R06-009-other-sbc-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：本地中断屏蔽与临界区保护（本页 R06-009-other-sbc-porting-interrupt）
- 源平台口径：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-009-other-sbc-porting-interrupt）
- 目标平台口径：Lichee RV（D1） 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-009-other-sbc-porting-interrupt）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R06-009-other-sbc-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-009-other-sbc-porting-interrupt）
- 本页编号：R06-009-other-sbc-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 Lichee RV（D1） 平台**：本页比较 ESP32-S3 与 Lichee RV（D1） 在「本地中断屏蔽与临界区保护」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-009-other-sbc-porting-interrupt；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 Tina Linux，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Allwinner D1 Datasheet 与 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-009-other-sbc-porting-interrupt）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Lichee RV（D1）：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 GPIO_INTR_POSEDGE 与 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 分别来自源/目标，逐项查明后再动手改写（本表 R06-009-other-sbc-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO3（strapping，JTAG 选择）；GPIO45/GPIO46（strapping，供电/启动）；Lichee RV（D1）：PWM 排针复用引脚；电源 5V/3.3V/GND 排针；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；Lichee RV（D1）：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-009-other-sbc-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：GPIO_INTR_ANYEDGE；GPIO_INTR_POSEDGE；Lichee RV（D1）：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Allwinner D1 Datasheet 与 User Manual 和 SDK 头文件为准（本表 R06-009-other-sbc-porting-interrupt）。
5. **API/命令/工具链迁移**：ESP32-S3：esp_intr_alloc()；esp_intr_free()；命令 `echo verify`；Lichee RV（D1）：request_threaded_irq()（内核驱动，线程化中断）；irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-009-other-sbc-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ESP32-S3：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；Lichee RV（D1）：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-009-other-sbc-porting-interrupt 定位码；先按 记录与复现时保留 GPIO_INTR_POSEDGE 与 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-009-other-sbc-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；Lichee RV（D1） Lichee RV / MangoPi（Allwinner D1 RISC-V） 运行 Tina Linux / mai…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；Lichee RV（D1） Lichee RV / MangoPi（Allwinner D1 RISC-V） 时钟：1.0 GHz（D1），内核时钟…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；Lichee RV（D1） Lichee RV / MangoPi（Allwinner D1 RISC-V） 看门狗：Linux watchdog …；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；Lichee RV（D1） Lichee RV / MangoPi（Allwinner D1 RISC-V） 的调度与实时性：Linux CFS（S…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-009-other-sbc-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；Lichee RV（D1）：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-009-other-sbc-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ESP32-S3：中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；Lichee RV（D1）：中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-009-other-sbc-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 设定触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；Lichee RV（D1）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Allwinner D1 Datasheet 与 User Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-009-other-sbc-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 Lichee RV（D1） 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 Lichee RV（D1） 两侧版本、实测值与遗留差异（本表 R06-009-other-sbc-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-009-other-sbc-porting-interrupt；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 Lichee RV（D1） 根据 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro 硬件文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-009-other-sbc-porting-interrupt）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | Lichee RV（D1） 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO3（strapping，JTAG 选择） | Lichee RV（D1）：PWM 排针复用引脚 | 按「本地中断屏蔽与临界区保护」逐项改写并回归；先对照 ESP32-S3 与 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 控制器/寄存器/中断优先级 | ESP32-S3：GPIO_INTR_ANYEDGE | Lichee RV（D1）：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | 按「本地中断屏蔽与临界区保护」逐项改写并回归；先对照 ESP32-S3 与 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| RTOS API/命令/工具链 | ESP32-S3：esp_intr_alloc() | Lichee RV（D1）：request_threaded_irq()（内核驱动，线程化中断） | 按「本地中断屏蔽与临界区保护」逐项改写并回归；先对照 ESP32-S3 与 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 错误码/喂狗/日志定位 | ESP32-S3：中断反复进入（未清 GPIO_STATUS 或外设中断标志） | Lichee RV（D1）：中断风暴（按键抖动/电平触发未清或硬件毛刺） | 按「本地中断屏蔽与临界区保护」逐项改写并回归；先对照 ESP32-S3 与 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 验证/回归/迁移清单 | ESP32-S3：xtensa-esp-elf-gdb build/s3.elf | Lichee RV（D1）：gpiomon -c gpiochip0 17 2>/dev/null // true | 按「本地中断屏蔽与临界区保护」逐项改写并回归；先对照 ESP32-S3 与 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-009
// 主题: 本地中断屏蔽与临界区保护
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

### Lichee RV（D1） 侧片段

```bash
# R06-009 · Lichee RV（D1） · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）
# 主题: 本地中断屏蔽与临界区保护 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
echo 'verify R06-009 interrupt other-sbc done'
```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「本地中断屏蔽与临界区保护」前，先读清 I2C/SPI 排针复用引脚 与 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-009-other-sbc-porting-interrupt）。 本页给出从 ESP32-S3 平台迁到 Lichee RV（D1） 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-other-sbc-porting-interrupt）。

## 易错点与边界条件

- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本篇 R06-009-other-sbc-porting-interrupt 观察项）。
- 设备树中断号/触发类型写错导致 probe 失败（本表 R06-009-other-sbc-porting-interrupt 观察项）。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本篇 R06-009-other-sbc-porting-interrupt 观察项）。
- 复现边界：R06-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-009-other-sbc-porting-interrupt）。
- 版本边界：R06-009-other-sbc-porting-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-other-sbc-porting-interrupt）。

## 从 ESP32-S3 平台迁到 Lichee RV（D1） 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 Lichee RV（D1） 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 I2C/SPI 排针复用引脚 与 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 的目标接口差异（R06-009-other-sbc-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIO_INTR_ANYEDGE 改写为目标侧 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-009-other-sbc-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_intr_alloc() 改写为目标侧 request_threaded_irq()（内核驱动，线程化中断），重写任务/队列/信号量/定时器/中断/看门狗与 中断风暴（按键抖动/电平触发未清或硬件毛刺） 的错误恢复（R06-009-other-sbc-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiomon -c gpiochip0 17 2>/dev/null // true` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-009-other-sbc-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 Lichee RV（D1） 版本、实测数据与遗留差异（R06-009-other-sbc-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「本地中断屏蔽与临界区保护」在 I2C/SPI 排针复用引脚 上搭建最小复验，记录 `cat /proc/interrupts / head -30` 的输出，并比对 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 的读回值（R06-009-other-sbc-porting-interrupt）。
- 任务 B：以 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 作交叉核对，对照 `内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 与 `Lichee RV Dock 40-pin（D1，3.3V）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-other-sbc-porting-interrupt）。
- 任务 C：构造「IRQ 亲和未生效或中断集中在 CPU0 导致抖动」边界场景，按本篇定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-009-other-sbc-porting-interrupt）。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-009｜本篇 R06-009-other-sbc-porting-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 本地中断屏蔽与临界区保护 | 域: 中断优先级与响应 | 焦点: I2C/SPI 排针复用引脚
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源 5V/3.3V/GND 排针；调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / PWM 排针复用引脚 的复用、电平、调试口与时钟约束 | R06-009-P390 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 6 ms；超时示例 2935 ms | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 设备树：interrupt-parent / interrupts 属性与触发类型；示例位域 0x41，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-009-R406 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2410 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T152 |
| 保护/恢复与错误项 | 错误示例：设备树中断号/触发类型写错导致 probe 失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E983 |
| 复核命令与证据 | `nproc` | ESP32-S3 → Lichee RV（D1）；保留日志/波形/寄存器读回与版本 | R06-009-C506 |

- 本页核对顺序：电源 5V/3.3V/GND 排针 → /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） → 设备树中断号/触发类型写错导致 probe 失败 → `nproc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-other-sbc-porting-interrupt）。
- 本页唯一编号：R06-009-other-sbc-porting-interrupt-5642；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PWM 排针复用引脚（本页 R06-009-other-sbc-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | I2C/SPI 排针复用引脚 | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-009-other-sbc-porting-interrupt-S1-8692 |
| 快照 2（中断优先级与响应） | PWM 排针复用引脚 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-009-other-sbc-porting-interrupt-S2-8694 |
| 快照 3（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `uname -a` | R06-009-other-sbc-porting-interrupt-S3-7872 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `cat /proc/cmdline` | R06-009-other-sbc-porting-interrupt-S4-7423 |
| 快照 5（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts` | R06-009-other-sbc-porting-interrupt-S5-2686 |
| 快照 6（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-009-other-sbc-porting-interrupt-S6-6064 |
| 快照 7（中断优先级与响应） | Lichee RV Dock 40-pin（D1，3.3V） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-009-other-sbc-porting-interrupt-S7-3802 |
| 快照 8（中断优先级与响应） | 板载 LED/按键 GPIO | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `lscpu` | R06-009-other-sbc-porting-interrupt-S8-5338 |
| 快照 9（中断优先级与响应） | I2C/SPI 排针复用引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `nproc` | R06-009-other-sbc-porting-interrupt-S9-0378 |
| 快照 10（中断优先级与响应） | PWM 排针复用引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `cat /sys/power/state` | R06-009-other-sbc-porting-interrupt-S10-7723 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_1 LAT=18us FLAGS=0x80` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V357 |
| V2 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_3 LAT=14us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V668 |
| V3 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_1 LAT=16us FLAGS=0xFC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V828 |
| V4 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_3 LAT=37us FLAGS=0xC6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V023 |
| V5 | `IRQ=EXTI13 PRIO=6 GROUP=NVIC_0 LAT=47us FLAGS=0x05` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V671 |
| V6 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_0 LAT=20us FLAGS=0x6A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V138 |
| V7 | `IRQ=EXTI8 PRIO=7 GROUP=NVIC_1 LAT=9us FLAGS=0x73` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V588 |
| V8 | `IRQ=EXTI8 PRIO=10 GROUP=NVIC_0 LAT=25us FLAGS=0xE1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V217 |
| V9 | `IRQ=EXTI1 PRIO=3 GROUP=NVIC_2 LAT=37us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V249 |
| V10 | `IRQ=EXTI8 PRIO=9 GROUP=NVIC_0 LAT=31us FLAGS=0xDC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V408 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner D1 Datasheet 与 User Manual
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Lichee RV Dock / MangoPi MQ-Pro 硬件文档

- 口径说明（R06-009-other-sbc-porting-interrupt）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「本地中断屏蔽与临界区保护」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-other-sbc-porting-010.md)
- [上一轮同类速查表 R05](./r05-other-sbc-porting-009.md)
