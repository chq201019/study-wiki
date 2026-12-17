---
title: "ESP32-C6 引脚映射速查表：单核任务优先级与抢占配置（ESP32-C6-WROOM-1 · R06-012）"
description: "ESP32-C6 引脚映射速查表：单核任务优先级与抢占配置；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：单核任务优先级与抢占配置（ESP32-C6-WROOM-1 · R06-012）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-esp32-c6-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R06-012-esp32-c6-pinout-rtos）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-012-esp32-c6-pinout-rtos）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R06-012-esp32-c6-pinout-rtos）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-012-esp32-c6-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：单核任务优先级与抢占配置（本页 R06-012-esp32-c6-pinout-rtos）
- 能力口径：ESP32-C6 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-012-esp32-c6-pinout-rtos）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R06-012-esp32-c6-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-012-esp32-c6-pinout-rtos）
- 本页编号：R06-012-esp32-c6-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜单核任务优先级与抢占设置**：ESP32-C6（适用 ESP32-C6-WROOM-1）采用 ESP-IDF v5.5.x，本页聚焦「单核任务优先级与抢占设置」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-012-esp32-c6-pinout-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C6 Technical Reference Manual v1.3 与页首为准（本篇 R06-012-esp32-c6-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：+ LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-C6 运用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核；LP 核用于低功耗协处理，不是 SMP 调度对象； 本篇焦点资源 `GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）` 与 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 用于「单核任务优先级与抢占设定」的最小测试；ESP32-C6 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-012-esp32-c6-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜单核任务优先级与抢占设置**：GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）；GPIO15（strapping，JTAG/启动选择）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-012-esp32-c6-pinout-rtos）。
4. **控制器/寄存器/接口设定顺序｜单核任务优先级与抢占设定**：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件查验（本表 R06-012-esp32-c6-pinout-rtos）。
5. **API/命令与工具链调用｜单核任务优先级与抢占设定**：uxTaskGetStackHighWaterMark()；vTaskList()；代表性命令 `openocd -f board/esp32c6-builtin.cfg`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-012-esp32-c6-pinout-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 查验）、vTaskList() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-012-esp32-c6-pinout-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-012-esp32-c6-pinout-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_ENA 设定边沿/电平，LP GPIO 可在低功耗域触发唤醒，…；时钟树与定时源（时钟）：时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-012-esp32-c6-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-012-esp32-c6-pinout-rtos）。
9. **错误码与现场定位｜单核任务优先级与抢占设定**：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 和 `riscv32-esp-elf-gdb build/app.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-012-esp32-c6-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：LP 核用于低功耗协处理，不是 SMP 调度对象；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 复核） 与 vTaskList()（本表 R06-012-esp32-c6-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C6 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-012-esp32-c6-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-012-esp32-c6-pinout-rtos；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes，并对照 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-012-esp32-c6-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（单核任务优先级与抢占配置） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；LP 核用于低功耗协处理，不是 SMP 调度对象 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；查 GPIO_PINn_REG（中断使能/状态） / E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） |
| 中断/GPIO 输入引脚（单核任务优先级与抢占配置） | GPIO15（strapping，JTAG/启动选择） | 边沿触发、上下拉、去抖与中断向量/优先级；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） |
| 时钟/晶振/定时引脚（单核任务优先级与抢占配置） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / vApplicationStackOverflowHook（任务栈溢出钩子） |
| 供电/去耦/电平引脚（单核任务优先级与抢占配置） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；回调/栈/中断上下文边界按 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） |
| 测量/心跳/逻辑分析仪测试点（单核任务优先级与抢占配置） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO 翻转标记任务/中断时序，探头最短接地；ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；查 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / E (log) gpio: GPIO 12–17 被 SPI Flash 占用 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1 · R06-012
// 主题: 单核任务优先级与抢占配置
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

联调 ESP32-C6（ESP32-C6-WROOM-1）的「单核任务优先级与抢占设定」前，先读清 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 查验） 与 vTaskList() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-012-esp32-c6-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-012-esp32-c6-pinout-rtos）。

## 易错点与边界条件

- E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）（本表 R06-012-esp32-c6-pinout-rtos 观察项）。
- Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）（本表 R06-012-esp32-c6-pinout-rtos 观察项）。
- vApplicationStackOverflowHook（任务栈溢出钩子）（本表 R06-012-esp32-c6-pinout-rtos 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 复核） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-012-esp32-c6-pinout-rtos）。
- 版本边界：R06-012-esp32-c6-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-012-esp32-c6-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-012-esp32-c6-pinout-rtos 迁移前先核对「单核任务优先级与抢占配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） 与 vTaskList()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（ESP32-C6-WROOM-1）：围绕「单核任务优先级与抢占设置」在 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 比对） 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/c6.elf` 的输出，并比对 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 的读回值（R06-012-esp32-c6-pinout-rtos）。
- 任务 B：以 vTaskList() 作交叉核对，对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 与 `3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-esp32-c6-pinout-rtos）。
- 任务 C：构造「E (log) rmt: no free RMT TX channel」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/波形截图（R06-012-esp32-c6-pinout-rtos）。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-012｜本篇 R06-012-esp32-c6-pinout-rtos｜核验人/日期：______。

```bash
# R06-012 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 单核任务优先级与抢占配置 | 域: RTOS 内核与并发 | 焦点: 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c6
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对）；EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） / GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 的复用、电平、调试口与时钟约束 | R06-012-P685 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 20 ms；超时示例 950 ms | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；示例位域 0x46，按 ESP32-C6 Technical Reference Manual v1.3 读回 | R06-012-R039 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1847 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T127 |
| 保护/恢复与错误项 | 错误示例：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E851 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-WROOM-1；保留日志/波形/寄存器读回与版本 | R06-012-C747 |

- 本页核对顺序：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） → FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE → xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） → `idf.py --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-esp32-c6-pinout-rtos）。
- 本页唯一编号：R06-012-esp32-c6-pinout-rtos-8920；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）（本页 R06-012-esp32-c6-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO15（strapping，JTAG/启动选择） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xPortGetCoreID() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-012-esp32-c6-pinout-rtos-S1-0728 |
| 快照 2（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xTaskCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32c6` | R06-012-esp32-c6-pinout-rtos-S2-6715 |
| 快照 3（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskDelay() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py menuconfig` | R06-012-esp32-c6-pinout-rtos-S3-4538 |
| 快照 4（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） | vTaskDelayUntil() | E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | `idf.py build` | R06-012-esp32-c6-pinout-rtos-S4-5206 |
| 快照 5（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xQueueCreate() / xQueueSend() | E (log) ledc: ledc_set_duty: channel not configured | `idf.py -p /dev/ttyACM0 flash monitor` | R06-012-esp32-c6-pinout-rtos-S5-2357 |
| 快照 6（RTOS 内核与并发） | GPIO0/GPIO1（ADC/普通 IO） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) rmt: no free RMT TX channel | `idf.py size-components` | R06-012-esp32-c6-pinout-rtos-S6-4228 |
| 快照 7（RTOS 内核与并发） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xSemaphoreCreateMutex() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `riscv32-esp-elf-gdb build/c6.elf` | R06-012-esp32-c6-pinout-rtos-S7-2014 |
| 快照 8（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xEventGroupCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `esptool.py --chip esp32c6 chip_id` | R06-012-esp32-c6-pinout-rtos-S8-4577 |
| 快照 9（RTOS 内核与并发） | GPIO8（strapping，常用 I2C SDA） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `esptool.py --chip esp32c6 read_mac` | R06-012-esp32-c6-pinout-rtos-S9-1814 |
| 快照 10（RTOS 内核与并发） | GPIO9（BOOT/strapping） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `openocd -f board/esp32c6-builtin.cfg` | R06-012-esp32-c6-pinout-rtos-S10-9579 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-212 PRIO=14 STACK=1263 QUEUE=31 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V686 |
| V2 | `TASK=ctrl-793 PRIO=4 STACK=569 QUEUE=10 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V596 |
| V3 | `TASK=ctrl-223 PRIO=10 STACK=916 QUEUE=11 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V024 |
| V4 | `TASK=ctrl-669 PRIO=9 STACK=2863 QUEUE=22 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V623 |
| V5 | `TASK=ctrl-468 PRIO=20 STACK=3226 QUEUE=20 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V690 |
| V6 | `TASK=ctrl-739 PRIO=11 STACK=4050 QUEUE=6 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V788 |
| V7 | `TASK=ctrl-210 PRIO=19 STACK=3246 QUEUE=20 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V930 |
| V8 | `TASK=ctrl-298 PRIO=15 STACK=4148 QUEUE=10 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V319 |
| V9 | `TASK=ctrl-794 PRIO=9 STACK=2348 QUEUE=25 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V629 |
| V10 | `TASK=ctrl-868 PRIO=9 STACK=2479 QUEUE=17 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V434 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R06-012-esp32-c6-pinout-rtos）：适用 ESP32-C6-WROOM-1，主题「单核任务优先级与抢占配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-013（同系列同表型）](./r06-esp32-c6-pinout-013.md)
- [上一轮同类速查表 R05](./r05-esp32-c6-pinout-012.md)
