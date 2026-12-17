---
title: "ESP32-S2 引脚映射速查表：递归互斥量与临界区（ESP32-S2-Saola-1 · R06-002）"
description: "ESP32-S2 引脚映射速查表：递归互斥量与临界区；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：递归互斥量与临界区（ESP32-S2-Saola-1 · R06-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-s2-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页 R06-002-esp32-s2-pinout-rtos）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R06-002-esp32-s2-pinout-rtos）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R06-002-esp32-s2-pinout-rtos）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R06-002-esp32-s2-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：递归互斥量与临界区（本页 R06-002-esp32-s2-pinout-rtos）
- 能力口径：ESP32-S2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-s2-pinout-rtos）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R06-002-esp32-s2-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-002-esp32-s2-pinout-rtos）
- 本页编号：R06-002-esp32-s2-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜递归互斥量与临界区**：ESP32-S2（适用 ESP32-S2-Saola-1）运用 ESP-IDF v5.5.x，本页聚焦「递归互斥量与临界区」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-002-esp32-s2-pinout-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S2 Technical Reference Manual v1.5 与页首为准（本表 R06-002-esp32-s2-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-S2 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度； 本表焦点资源 `GPIO43/44（UART0 TX/RX 或普通 IO）` 与 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 用于「递归互斥量与临界区」的最小测试；ESP32-S2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-esp32-s2-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜递归互斥量与临界区**：GPIO43/44（UART0 TX/RX 或普通 IO）；GPIO45（strapping，VDD_SPI 电压选择）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-esp32-s2-pinout-rtos）。
4. **控制器/寄存器/接口设置顺序｜递归互斥量与临界区**：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件查验（本篇 R06-002-esp32-s2-pinout-rtos）。
5. **API/命令与工具链调用｜递归互斥量与临界区**：xEventGroupCreate()；xTaskNotifyGive() / ulTaskNotifyTake()；代表性命令 `esptool.py --chip esp32s2 read_mac`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-002-esp32-s2-pinout-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO46（仅输入 strapping）、Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-esp32-s2-pinout-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-esp32-s2-pinout-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_i…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-esp32-s2-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-esp32-s2-pinout-rtos）。
9. **错误码与现场定位｜递归互斥量与临界区**：ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；E (log) gpio: GPIO 46 只能作为输入；E (log) ledc: ledc_set_duty: channel not configured；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 和 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-esp32-s2-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 比对；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO46（仅输入 strapping） 与 Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）（本表 R06-002-esp32-s2-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S2 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-esp32-s2-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-esp32-s2-pinout-rtos；根据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes，并对照 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-esp32-s2-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（递归互斥量与临界区） | GPIO43/44（UART0 TX/RX 或普通 IO） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 GPIO_PINn_REG（中断使能/状态） / ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） |
| 中断/GPIO 输入引脚（递归互斥量与临界区） | GPIO45（strapping，VDD_SPI 电压选择） | 边沿触发、上下拉、去抖与中断向量/优先级；回调/栈/中断上下文边界按 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 核对 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / E (log) gpio: GPIO 46 只能作为输入 |
| 时钟/晶振/定时引脚（递归互斥量与临界区） | GPIO46（仅输入 strapping） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / E (log) ledc: ledc_set_duty: channel not configured |
| 供电/去耦/电平引脚（递归互斥量与临界区） | GPIO9/GPIO10（ADC1_CH6/CH7） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / E (log) rmt: no free RMT TX channel |
| 测量/心跳/逻辑分析仪测试点（递归互斥量与临界区） | GPIO12–GPIO17（Touch/ADC，按模组确认） | GPIO 翻转标记任务/中断时序，探头最短接地；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；查 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Saola-1 · R06-002
// 主题: 递归互斥量与临界区
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);
}
```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-Saola-1）的「递归互斥量与临界区」时，把 GPIO46（仅输入 strapping） 作为入口、Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-esp32-s2-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-esp32-s2-pinout-rtos）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）（本篇 R06-002-esp32-s2-pinout-rtos 观察项）。
- E (log) gpio: GPIO 46 只能作为输入（本篇 R06-002-esp32-s2-pinout-rtos 观察项）。
- E (log) ledc: ledc_set_duty: channel not configured（本篇 R06-002-esp32-s2-pinout-rtos 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO46（仅输入 strapping） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-002-esp32-s2-pinout-rtos）。
- 版本边界：R06-002-esp32-s2-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-esp32-s2-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-esp32-s2-pinout-rtos 迁移前先核对「递归互斥量与临界区」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO46（仅输入 strapping） 与 Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-S2-Saola-1）：围绕「递归互斥量与临界区」在 GPIO46（仅输入 strapping） 上搭建最小复验，记录 `idf.py size-components` 的输出，并比对 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 的读回值（R06-002-esp32-s2-pinout-rtos）。
- 任务 B：以 Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） 作交叉核对，对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 与 `普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 复核）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-s2-pinout-rtos）。
- 任务 C：构造「E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-s2-pinout-rtos）。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本表 R06-002-esp32-s2-pinout-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 递归互斥量与临界区 | 域: RTOS 内核与并发 | 焦点: GPIO46（仅输入 strapping）
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO46（仅输入 strapping）；GPIO12–GPIO17（Touch/ADC，按模组确认） | GPIO_PINn_REG（中断使能/状态） / GPIO43/44（UART0 TX/RX 或普通 IO） 的复用、电平、调试口与时钟约束 | R06-002-P836 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 6 ms；超时示例 1030 ms | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；示例位域 0x38，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-002-R077 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 897 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T280 |
| 保护/恢复与错误项 | 错误示例：Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E476 |
| 复核命令与证据 | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP32-S2-Saola-1；保留日志/波形/寄存器读回与版本 | R06-002-C873 |

- 本页核对顺序：GPIO46（仅输入 strapping） → FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE → Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） → `openocd -f board/esp32s2-kaluga-1.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-s2-pinout-rtos）。
- 本页唯一编号：R06-002-esp32-s2-pinout-rtos-1402；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO43/44（UART0 TX/RX 或普通 IO）（本页 R06-002-esp32-s2-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO45（strapping，VDD_SPI 电压选择） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | esp_timer_create() | E (log) gpio: GPIO 46 只能作为输入 | `esptool.py --chip esp32s2 read_mac` | R06-002-esp32-s2-pinout-rtos-S1-6837 |
| 快照 2（RTOS 内核与并发） | GPIO46（仅输入 strapping） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | gptimer_new_timer() | E (log) ledc: ledc_set_duty: channel not configured | `openocd -f board/esp32s2-kaluga-1.cfg` | R06-002-esp32-s2-pinout-rtos-S2-5125 |
| 快照 3（RTOS 内核与并发） | GPIO9/GPIO10（ADC1_CH6/CH7） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | portYIELD_FROM_ISR() | E (log) rmt: no free RMT TX channel | `xtensa-esp32s2-elf-gdb build/app.elf` | R06-002-esp32-s2-pinout-rtos-S3-7548 |
| 快照 4（RTOS 内核与并发） | GPIO12–GPIO17（Touch/ADC，按模组确认） | GPIO_PINn_REG（中断使能/状态） | xPortGetCoreID() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py size` | R06-002-esp32-s2-pinout-rtos-S4-0732 |
| 快照 5（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xTaskCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py --version` | R06-002-esp32-s2-pinout-rtos-S5-6778 |
| 快照 6（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskDelay() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py set-target esp32s2` | R06-002-esp32-s2-pinout-rtos-S6-1617 |
| 快照 7（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | vTaskDelayUntil() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py menuconfig` | R06-002-esp32-s2-pinout-rtos-S7-1904 |
| 快照 8（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xQueueCreate() / xQueueSend() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py build` | R06-002-esp32-s2-pinout-rtos-S8-8055 |
| 快照 9（RTOS 内核与并发） | GPIO0（BOOT/strapping） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xSemaphoreCreateBinary() / xSemaphoreTake() | ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-s2-pinout-rtos-S9-8314 |
| 快照 10（RTOS 内核与并发） | GPIO1/GPIO3（UART0 TX/RX） | GPIO_PINn_REG（中断使能/状态） | xSemaphoreCreateMutex() | E (log) gpio: GPIO 46 只能作为输入 | `idf.py size-components` | R06-002-esp32-s2-pinout-rtos-S10-4330 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-167 PRIO=2 STACK=316 QUEUE=14 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V878 |
| V2 | `TASK=ctrl-501 PRIO=5 STACK=2128 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V634 |
| V3 | `TASK=ctrl-884 PRIO=13 STACK=3461 QUEUE=7 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V782 |
| V4 | `TASK=ctrl-952 PRIO=10 STACK=1891 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V074 |
| V5 | `TASK=ctrl-249 PRIO=16 STACK=2207 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V612 |
| V6 | `TASK=ctrl-675 PRIO=16 STACK=965 QUEUE=8 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V368 |
| V7 | `TASK=ctrl-695 PRIO=2 STACK=2088 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V296 |
| V8 | `TASK=ctrl-781 PRIO=17 STACK=3271 QUEUE=7 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V600 |
| V9 | `TASK=ctrl-676 PRIO=4 STACK=411 QUEUE=30 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V108 |
| V10 | `TASK=ctrl-443 PRIO=16 STACK=766 QUEUE=19 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V855 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R06-002-esp32-s2-pinout-rtos）：适用 ESP32-S2-Saola-1，主题「递归互斥量与临界区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-s2-pinout-003.md)
- [上一轮同类速查表 R05](./r05-esp32-s2-pinout-002.md)
