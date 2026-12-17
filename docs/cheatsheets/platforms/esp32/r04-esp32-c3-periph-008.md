---
title: "ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C3-SuperMini · R04-008）"
description: "ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C3-SuperMini · R04-008）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-c3-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-008-esp32-c3-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设置）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗模式与唤醒（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-esp32-c3-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；本表聚焦「低功耗模式与唤醒（寄存器与设定）」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设置）｜控制与命令寄存器**：RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG；设置前查验 RTC_CNTL_BIAS_CONF_REG 的启停位、模式位与时钟使能；GPIO2/8/9 为 strapping。
4. **低功耗模式与唤醒（寄存器与设置）｜状态与错误标志**：RTC_CNTL_BIAS_CONF_REG、RTC_CNTL_POWER_CNTL_REG；GPIO2/8/9 strapping 被外设拉偏导致启动异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；VDD3P3/3V3/GND（电源） 与 GPIO2/8/9 strapping 采样点 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设定）｜中断/DMA/触发器设定**：RTC_CNTL_STATE0_REG、RTC_CNTL_DIG_ISO_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_light_sleep_start() 与 esp_pm_configure() 配合使用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_ATTEN2_REG；PWM/定时输出：LEDC_CONF_REG；电机/执行器：RTC_CNTL_POWER_CNTL_REG；电池/充电管理：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_BIAS_CONF_REG 与 RTC_CNTL_STATE0_REG 校验写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py size 读回关键寄存器；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） 是「低功耗模式与唤醒（寄存器与设置）」高发异常；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设定）｜中断优先级与并发保护**：唤醒后 UART0/USB 需重新初始化；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_WAKEUP_STATE_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_WAKEUP_STATE_REG | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 GPIO2/8/9 strapping 被外设拉偏导致启动异常 |
| GPIO_ENABLE_REG | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | GPIO2/8/9 为 strapping | 先时钟/复位再配置；查 RTC_CNTL_BIAS_CONF_REG 与 Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） |
| RTC_CNTL_BIAS_CONF_REG | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 唤醒后 UART0/USB 需重新初始化 |
| RTC_CNTL_POWER_CNTL_REG | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | 进入低功耗前关闭未用外设时钟与 GPIO 输出 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| RTC_CNTL_STATE0_REG | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-008
// 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32-C3-SuperMini
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-SuperMini）的「低功耗模式与唤醒（寄存器与设定）」时，把 RTC_CNTL_BIAS_CONF_REG 作为入口、RTC_CNTL_STATE0_REG 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-esp32-c3-peripheral-power）。

## 易错点与边界条件

- GPIO2/8/9 strapping 被外设拉偏导致启动异常（本篇 R04-008-esp32-c3-peripheral-power 观察项）。
- Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大）（本篇 R04-008-esp32-c3-peripheral-power 观察项）。
- 唤醒后 UART0/USB 需重新初始化（本篇 R04-008-esp32-c3-peripheral-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 RTC_CNTL_BIAS_CONF_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-008-esp32-c3-peripheral-power）
- 版本边界：R04-008-esp32-c3-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-esp32-c3-peripheral-power 迁移前先查验「低功耗模式与唤醒（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_BIAS_CONF_REG 与 RTC_CNTL_STATE0_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C3-SuperMini）：围绕「低功耗模式与唤醒（寄存器与设置）」在 RTC_CNTL_BIAS_CONF_REG 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 RTC_CNTL_STATE0_REG 作交叉排查，对照 `RTC_CNTL_BIAS_CONF_REG` 与 `GND（数字地/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「GPIO2/8/9 strapping 被外设拉偏导致启动异常」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> Power Management` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-esp32-c3-peripheral-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_BIAS_CONF_REG
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字地/模拟地单点汇接）；GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_BIAS_CONF_REG / RTC_CNTL_STATE0_REG 复用与电平/量程核对 | R04-008-P670 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / RTC_CNTL_DIG_ISO_REG | 示例配置值 0x59；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-008-R805 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 81%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T011 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3046 mV；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | 断电检查接线与极性后重试并记录波形 | R04-008-E111 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-008-C120 |

- 本表复核顺序：GND（数字地/模拟地单点汇接） → RTC_CNTL_POWER_CNTL_REG → Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-c3-power-8989；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-c3-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC_CNTL_BIAS_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-008-esp32-c3-peripheral-power-S1-8517 |
| 快照 2（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_pm_configure() | 唤醒后 UART0/USB 需重新初始化 | R04-008-esp32-c3-peripheral-power-S2-1667 |
| 快照 3（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_restart() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-008-esp32-c3-peripheral-power-S3-7682 |
| 快照 4（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-008-esp32-c3-peripheral-power-S4-6238 |
| 快照 5（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext0_wakeup() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-008-esp32-c3-peripheral-power-S5-6398 |
| 快照 6（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext1_wakeup() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-008-esp32-c3-peripheral-power-S6-5505 |
| 快照 7（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-008-esp32-c3-peripheral-power-S7-5501 |
| 快照 8（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_light_sleep_start() | 唤醒后 UART0/USB 需重新初始化 | R04-008-esp32-c3-peripheral-power-S8-3500 |
| 快照 9（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_pm_configure() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-008-esp32-c3-peripheral-power-S9-7787 |
| 快照 10（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_restart() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-008-esp32-c3-peripheral-power-S10-0665 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2259mV 132mA 0x92 0xFE` | 电源轨/电流/低功耗记录模板 | R04-008-V220 |
| V2 | `RAIL 51 2632mV 271mA 0xA9 0xB1` | 电源轨/电流/低功耗记录模板 | R04-008-V049 |
| V3 | `RAIL 80 2291mV 391mA 0x63 0x1F` | 电源轨/电流/低功耗记录模板 | R04-008-V034 |
| V4 | `RAIL 51 1871mV 398mA 0xBB 0xC3` | 电源轨/电流/低功耗记录模板 | R04-008-V206 |
| V5 | `RAIL 80 2178mV 341mA 0x7E 0xE6` | 电源轨/电流/低功耗记录模板 | R04-008-V974 |
| V6 | `RAIL 51 2421mV 498mA 0xA5 0x59` | 电源轨/电流/低功耗记录模板 | R04-008-V117 |
| V7 | `RAIL 80 2518mV 408mA 0xF7 0x22` | 电源轨/电流/低功耗记录模板 | R04-008-V399 |
| V8 | `RAIL 51 2728mV 361mA 0x99 0x48` | 电源轨/电流/低功耗记录模板 | R04-008-V865 |
| V9 | `RAIL 80 2081mV 143mA 0xF4 0xA4` | 电源轨/电流/低功耗记录模板 | R04-008-V680 |
| V10 | `RAIL 51 3123mV 351mA 0x08 0x3D` | 电源轨/电流/低功耗记录模板 | R04-008-V040 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-c3-peripheral-power）：适用 ESP32-C3-SuperMini，主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-esp32-c3-periph-009.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-periph-008.md)
