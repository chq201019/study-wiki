---
title: "树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——设备树中断映射与触发沿（ESP32-S3 → 树莓派 5 · R06-015）"
description: "树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——设备树中断映射与触发沿；适用 Raspberry Pi 5 (8GB) 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 5 / Raspberry Pi 5 (8GB) / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
---

# 树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——设备树中断映射与触发沿（ESP32-S3 → 树莓派 5 · R06-015）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-015 ｜ **本页**：R06-015-rpi-porting-interrupt

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R06-015-rpi-porting-interrupt）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-015-rpi-porting-interrupt）
- 存储与 SDK：4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-015-rpi-porting-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-015-rpi-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：设备树中断映射与触发沿（本页 R06-015-rpi-porting-interrupt）
- 源平台口径：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-015-rpi-porting-interrupt）
- 目标平台口径：树莓派 5 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-015-rpi-porting-interrupt）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-015-rpi-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-015-rpi-porting-interrupt）
- 本页编号：R06-015-rpi-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 树莓派 5 平台**：本页比较 ESP32-S3 与 树莓派 5 在「设备树中断映射与触发沿」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-015-rpi-porting-interrupt；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-015-rpi-porting-interrupt）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 GPIO_INTR_POSEDGE 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 分别来自源/目标，逐项核实后再动手改写（本表 R06-015-rpi-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；GPIO0（strapping/BOOT）；树莓派 5：物理 2/4：5V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-015-rpi-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；树莓派 5：/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；设备树：interrupt-parent / interrupts 属性与触发类型；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-015-rpi-porting-interrupt）。
5. **API/命令/工具链迁移**：ESP32-S3：xTaskNotifyFromISR() / vTaskNotifyGiveFromISR()；portYIELD_FROM_ISR()；命令 `echo verify`；树莓派 5：libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify；gpio_keys（设备树输入子系统，wakeup-source）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-015-rpi-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ESP32-S3：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；树莓派 5：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-015-rpi-porting-interrupt 定位码；先按 设置前排查 GPIO_INTR_POSEDGE 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-015-rpi-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-015-rpi-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ESP32-S3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；树莓派 5：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-015-rpi-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；树莓派 5：gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-015-rpi-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；树莓派 5：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-015-rpi-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 5 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 树莓派 5 两侧版本、实测值与遗留差异（本表 R06-015-rpi-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-015-rpi-porting-interrupt；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 树莓派 5 依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-015-rpi-porting-interrupt）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 树莓派 5：物理 2/4：5V | 按「设备树中断映射与触发沿」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-015） |
| 控制器/寄存器/中断优先级 | ESP32-S3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | 树莓派 5：/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | 按「设备树中断映射与触发沿」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-015） |
| RTOS API/命令/工具链 | ESP32-S3：xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | 树莓派 5：libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 按「设备树中断映射与触发沿」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-015） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | 树莓派 5：gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | 按「设备树中断映射与触发沿」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-015） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py menuconfig | 树莓派 5：gpiomon -c gpiochip0 17 2>/dev/null // true | 按「设备树中断映射与触发沿」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-015） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-015
// 主题: 设备树中断映射与触发沿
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

### 树莓派 5 侧片段

```bash
# R06-015 · 树莓派 5 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 设备树中断映射与触发沿 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
vcgencmd measure_temp
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
cat /proc/interrupts | head -20
echo 'verify R06-015 interrupt rpi done'
```

## 使用与核验建议

联调 树莓派 5（Raspberry Pi 5 (8GB)）的「设备树中断映射与触发沿」前，先读清 物理 7：GPIO4（1-Wire/普通 IO） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-015-rpi-porting-interrupt）。 本页给出从 ESP32-S3 平台迁到 树莓派 5 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-015 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-015-rpi-porting-interrupt）。

## 易错点与边界条件

- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）（本表 R06-015-rpi-porting-interrupt 观察项）。
- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本篇 R06-015-rpi-porting-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-015-rpi-porting-interrupt 观察项）。
- 复现边界：R06-015 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-015-rpi-porting-interrupt）。
- 版本边界：R06-015-rpi-porting-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-015-rpi-porting-interrupt）。

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 物理 7：GPIO4（1-Wire/普通 IO） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 的目标接口差异（R06-015-rpi-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 改写为目标侧 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-015-rpi-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() 改写为目标侧 libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify，重写任务/队列/信号量/定时器/中断/看门狗与 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 的错误恢复（R06-015-rpi-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiomon -c gpiochip0 17 2>/dev/null // true` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-015-rpi-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 5 版本、实测数据与遗留差异（R06-015-rpi-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-015）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「设备树中断映射与触发沿」在 物理 7：GPIO4（1-Wire/普通 IO） 上搭建最小复验，记录 `cat /proc/interrupts / head -30` 的输出，并查验 `设备树：interrupt-parent / interrupts 属性与触发类型` 的读回值（R06-015-rpi-porting-interrupt）。
- 任务 B：以 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 作交叉查验，对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-015 实测数据与日志（R06-015-rpi-porting-interrupt）。
- 任务 C：构造「gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图（R06-015-rpi-porting-interrupt）。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-015｜本表 R06-015-rpi-porting-interrupt｜核验人/日期：______。

```bash
# R06-015 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 设备树中断映射与触发沿 | 域: 中断优先级与响应 | 焦点: 物理 7：GPIO4（1-Wire/普通 IO）
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-015 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 1/17：3.3V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / 物理 2/4：5V 的复用、电平、调试口与时钟约束 | R06-015-P326 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 19 ms；超时示例 1675 ms | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；示例位域 0x13，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-015-R937 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2012 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-015-T993 |
| 保护/恢复与错误项 | 错误示例：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-015-E618 |
| 复核命令与证据 | `vcgencmd measure_temp` | ESP32-S3 → 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-015-C489 |

- 本页核对顺序：物理 1/17：3.3V → libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll → 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） → `vcgencmd measure_temp`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-015-rpi-porting-interrupt）。
- 本页唯一编号：R06-015-rpi-porting-interrupt-1310；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 2/4：5V（本页 R06-015-rpi-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-015-rpi-porting-interrupt-S1-2885 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-015-rpi-porting-interrupt-S2-9705 |
| 快照 3（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-015-rpi-porting-interrupt-S3-9667 |
| 快照 4（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpiodetect` | R06-015-rpi-porting-interrupt-S4-1594 |
| 快照 5（中断优先级与响应） | 物理 1/17：3.3V | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioinfo` | R06-015-rpi-porting-interrupt-S5-9686 |
| 快照 6（中断优先级与响应） | 物理 2/4：5V | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioget -c gpiochip0 17` | R06-015-rpi-porting-interrupt-S6-0789 |
| 快照 7（中断优先级与响应） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 17` | R06-015-rpi-porting-interrupt-S7-0454 |
| 快照 8（中断优先级与响应） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `pinctrl get 12` | R06-015-rpi-porting-interrupt-S8-3903 |
| 快照 9（中断优先级与响应） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `vcgencmd measure_temp` | R06-015-rpi-porting-interrupt-S9-0822 |
| 快照 10（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /boot/firmware/config.txt / tail -30` | R06-015-rpi-porting-interrupt-S10-7356 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=4 GROUP=NVIC_3 LAT=12us FLAGS=0x49` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V232 |
| V2 | `IRQ=EXTI13 PRIO=12 GROUP=NVIC_3 LAT=25us FLAGS=0x82` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V151 |
| V3 | `IRQ=EXTI7 PRIO=12 GROUP=NVIC_0 LAT=38us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V484 |
| V4 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_1 LAT=25us FLAGS=0x55` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V484 |
| V5 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_0 LAT=46us FLAGS=0xE4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V557 |
| V6 | `IRQ=EXTI1 PRIO=11 GROUP=NVIC_1 LAT=40us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V248 |
| V7 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_3 LAT=25us FLAGS=0xA2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V241 |
| V8 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_0 LAT=29us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V461 |
| V9 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_0 LAT=21us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V051 |
| V10 | `IRQ=EXTI0 PRIO=3 GROUP=NVIC_0 LAT=6us FLAGS=0x47` | 中断源/优先级/分组/延迟/标志记录模板 | R06-015-V290 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-015-rpi-porting-interrupt）：适用 Raspberry Pi 5 (8GB)，主题「设备树中断映射与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-rpi-porting-001.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-015.md)
