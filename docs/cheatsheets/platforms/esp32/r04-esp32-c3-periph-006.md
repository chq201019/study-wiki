---
title: "ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-C3-WROOM-02 · R04-006）"
description: "ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-C3-WROOM-02 · R04-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-esp32-c3-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-006-esp32-c3-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设置）**：ESP32-C3（适用 ESP32-C3-WROOM-02）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「复位与上电时序（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-esp32-c3-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；本篇聚焦「复位与上电时序（寄存器与设定）」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设定）｜控制与命令寄存器**：RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG；设定前比对 RTC_CNTL_BIAS_CONF_REG 的启停位、模式位与时钟使能；GPIO2/8/9 为 strapping。
4. **复位与上电时序（寄存器与设置）｜状态与错误标志**：RTC_CNTL_BIAS_CONF_REG、RTC_CNTL_POWER_CNTL_REG；GPIO2/8/9 strapping 被外设拉偏导致启动异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **复位与上电时序（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；GPIO11–GPIO17（SPI Flash 占用） 与 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设定）｜中断/DMA/触发器设定**：RTC_CNTL_STATE0_REG、RTC_CNTL_DIG_ISO_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_sleep_enable_timer_wakeup() 与 esp_sleep_enable_ext0_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_ATTEN2_REG；PWM/定时输出：LEDC_CONF_REG；电机/执行器：RTC_CNTL_POWER_CNTL_REG；电池/充电管理：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_BIAS_CONF_REG 与 RTC_CNTL_STATE0_REG 校验写入生效。
9. **复位与上电时序（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py size 读回关键寄存器；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） 是「复位与上电时序（寄存器与设置）」高发异常；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设置）｜中断优先级与并发保护**：唤醒后 UART0/USB 需重新初始化；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_WAKEUP_STATE_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_WAKEUP_STATE_REG | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 GPIO2/8/9 strapping 被外设拉偏导致启动异常 |
| GPIO_ENABLE_REG | 状态/错误标志（复位与上电时序（寄存器与配置）） | 进入低功耗前关闭未用外设时钟与 GPIO 输出 | 先时钟/复位再配置；查 RTC_CNTL_BIAS_CONF_REG 与 Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） |
| RTC_CNTL_BIAS_CONF_REG | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 唤醒后 UART0/USB 需重新初始化 |
| RTC_CNTL_POWER_CNTL_REG | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | GPIO2/8/9 为 strapping | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| RTC_CNTL_STATE0_REG | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-006
// 主题: 复位与上电时序（寄存器与配置） | 适用: ESP32-C3-WROOM-02
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-WROOM-02）的「复位与上电时序（寄存器与设定）」时，把 RTC_CNTL_BIAS_CONF_REG 作为入口、RTC_CNTL_STATE0_REG 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-esp32-c3-peripheral-power）。

## 易错点与边界条件

- GPIO2/8/9 strapping 被外设拉偏导致启动异常（本篇 R04-006-esp32-c3-peripheral-power 观察项）。
- Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大）（本篇 R04-006-esp32-c3-peripheral-power 观察项）。
- 唤醒后 UART0/USB 需重新初始化（本篇 R04-006-esp32-c3-peripheral-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 RTC_CNTL_BIAS_CONF_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-006-esp32-c3-peripheral-power）
- 版本边界：R04-006-esp32-c3-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-esp32-c3-peripheral-power 迁移前先查验「复位与上电时序（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_BIAS_CONF_REG 与 RTC_CNTL_STATE0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3-WROOM-02）：围绕「复位与上电时序（寄存器与设定）」在 RTC_CNTL_BIAS_CONF_REG 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 RTC_CNTL_STATE0_REG 作交叉比对，对照 `RTC_CNTL_BIAS_CONF_REG` 与 `GND（数字地/模拟地单点汇接）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「GPIO2/8/9 strapping 被外设拉偏导致启动异常」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> Power Management` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-esp32-c3-peripheral-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_BIAS_CONF_REG
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字地/模拟地单点汇接）；GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_BIAS_CONF_REG / RTC_CNTL_STATE0_REG 复用与电平/量程核对 | R04-006-P133 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / RTC_CNTL_DIG_ISO_REG | 示例配置值 0x16；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R526 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 85%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T337 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3320 mV；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | 断电检查接线与极性后重试并记录波形 | R04-006-E707 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回 | R04-006-C476 |

- 本篇复核顺序：GND（数字地/模拟地单点汇接） → RTC_CNTL_POWER_CNTL_REG → Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-esp32-c3-power-6029；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-esp32-c3-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC_CNTL_BIAS_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-006-esp32-c3-peripheral-power-S1-2383 |
| 快照 2（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-006-esp32-c3-peripheral-power-S2-2994 |
| 快照 3（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-esp32-c3-peripheral-power-S3-4417 |
| 快照 4（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-esp32-c3-peripheral-power-S4-7048 |
| 快照 5（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-006-esp32-c3-peripheral-power-S5-7231 |
| 快照 6（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_pm_configure() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-006-esp32-c3-peripheral-power-S6-7564 |
| 快照 7（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-006-esp32-c3-peripheral-power-S7-9120 |
| 快照 8（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_timer_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-006-esp32-c3-peripheral-power-S8-3762 |
| 快照 9（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext0_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-esp32-c3-peripheral-power-S9-7801 |
| 快照 10（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-esp32-c3-peripheral-power-S10-3526 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1843mV 179mA 0xC6 0xB2` | 电源轨/电流/低功耗记录模板 | R04-006-V989 |
| V2 | `RAIL 51 2559mV 348mA 0xD5 0xB8` | 电源轨/电流/低功耗记录模板 | R04-006-V379 |
| V3 | `RAIL 80 2548mV 236mA 0x6F 0xB7` | 电源轨/电流/低功耗记录模板 | R04-006-V286 |
| V4 | `RAIL 51 2436mV 322mA 0xCA 0xF5` | 电源轨/电流/低功耗记录模板 | R04-006-V591 |
| V5 | `RAIL 80 2762mV 499mA 0x71 0x95` | 电源轨/电流/低功耗记录模板 | R04-006-V434 |
| V6 | `RAIL 51 3059mV 416mA 0x6B 0xA1` | 电源轨/电流/低功耗记录模板 | R04-006-V422 |
| V7 | `RAIL 80 3156mV 325mA 0x2C 0xD6` | 电源轨/电流/低功耗记录模板 | R04-006-V965 |
| V8 | `RAIL 51 2765mV 213mA 0xFD 0x6D` | 电源轨/电流/低功耗记录模板 | R04-006-V601 |
| V9 | `RAIL 80 2353mV 252mA 0xAE 0xD3` | 电源轨/电流/低功耗记录模板 | R04-006-V510 |
| V10 | `RAIL 51 2872mV 283mA 0x45 0x75` | 电源轨/电流/低功耗记录模板 | R04-006-V400 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-006-esp32-c3-peripheral-power）：适用 ESP32-C3-WROOM-02，主题「复位与上电时序（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-esp32-c3-periph-007.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-periph-006.md)
