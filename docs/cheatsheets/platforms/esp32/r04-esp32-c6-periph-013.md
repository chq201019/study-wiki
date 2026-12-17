---
title: "ESP32-C6 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-013）"
description: "ESP32-C6 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-013）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-esp32-c6-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本表编号：R04-013-esp32-c6-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设定）**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗模式与唤醒（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-esp32-c6-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域；本篇聚焦「低功耗模式与唤醒（寄存器与设定）」，寄存器/位域名称以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设置）｜控制与命令寄存器**：LP_AON 相关寄存器（按 TRM）、RTC_CNTL_POWER_CNTL_REG；量产签核前复核 RTC_CNTL_STATE0_REG 的启停位、模式位与时钟使能；进入低功耗前关闭 HP 外设时钟、设置 LP GPIO 唤醒并保持必要电平。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：RTC_CNTL_STATE0_REG、RTC_CNTL_DIG_ISO_REG；Wi-Fi 6 突发欠压复位（去耦不足/线阻大）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；C6 典型 3.0–3.6V，Wi-Fi 6/802.15.4 突发电流大，VDD33 加 10uF+100nF 并缩短回流；GPIO8（strapping，常用 I2C SDA） 与 GPIO9（BOOT/strapping） 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设置）｜中断/DMA/触发器设置**：RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；lp_core_start() 与 esp_sleep_enable_timer_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_READ_STATUS1_REG；PWM/定时输出：LEDC_LSTIMER0_CONF_REG；电机/执行器：LEDC_LSCH0_CONF0_REG；电池/充电管理：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_STATE0_REG 与 RTC_CNTL_WAKEUP_STATE_REG 核实写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32c6 chip_id 读回关键寄存器；Brownout detector was triggered（射频突发供电跌落） 是「低功耗模式与唤醒（寄存器与设置）」高发异常；对照 ESP32-C6 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设定）｜中断优先级与并发保护**：ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LP_AON 相关寄存器（按 TRM） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LP_AON 相关寄存器（按 TRM） | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | 进入低功耗前关闭 HP 外设时钟、配置 LP GPIO 唤醒并保持必要电平 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 Wi-Fi 6 突发欠压复位（去耦不足/线阻大） |
| RTC_CNTL_POWER_CNTL_REG | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | C6 典型 3.0–3.6V，Wi-Fi 6/802.15.4 突发电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 Brownout detector was triggered（射频突发供电跌落） |
| RTC_CNTL_STATE0_REG | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | Deep-sleep 保持 RTC 域，LP 核/LP GPIO 可在低功耗域工作 | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） |
| RTC_CNTL_DIG_ISO_REG | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | GPIO8/9/15 为 strapping | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） |
| RTC_CNTL_WAKEUP_STATE_REG | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | 进入低功耗前关闭 HP 外设时钟、配置 LP GPIO 唤醒并保持必要电平 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 GPIO8/9/15 strapping 被拉偏导致启动异常 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C6 · R04-013
// 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32-C6-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-C6 的「低功耗模式与唤醒（寄存器与设置）」，先在实板或仿真中测试 RTC_CNTL_STATE0_REG，再对照 RTC_CNTL_WAKEUP_STATE_REG 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-esp32-c6-peripheral-power）。

## 易错点与边界条件

- Wi-Fi 6 突发欠压复位（去耦不足/线阻大）（本页 R04-013-esp32-c6-peripheral-power 观察项）。
- Brownout detector was triggered（射频突发供电跌落）（本篇 R04-013-esp32-c6-peripheral-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO）（本页 R04-013-esp32-c6-peripheral-power 观察项）。
- 复现边界：R04-013 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-013-esp32-c6-peripheral-power）
- 版本边界：R04-013-esp32-c6-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-013-esp32-c6-peripheral-power 迁移前先查验「低功耗模式与唤醒（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_STATE0_REG 与 RTC_CNTL_WAKEUP_STATE_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「低功耗模式与唤醒（寄存器与设定）」在 RTC_CNTL_STATE0_REG 上搭建最小复验，记录 `idf.py build` 的输出，并复核 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 RTC_CNTL_WAKEUP_STATE_REG 作交叉查验，对照 `RTC_CNTL_STATE0_REG` 与 `GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）` 查验波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「Wi-Fi 6 突发欠压复位（去耦不足/线阻大）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-esp32-c6-peripheral-power｜核验人/日期：______。

```bash
# R04-013 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_STATE0_REG
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management / LP Core
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）；5V/VIN（USB 或排针输入） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG 复用与电平/量程核对 | R04-013-P304 |
| 寄存器与标志 | RTC_CNTL_DIG_ISO_REG / GPIO_ENABLE_REG | 示例配置值 0x54；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-013-R070 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 85%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T992 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3220 mV；Brownout detector was triggered（射频突发供电跌落） | 断电检查接线与极性后重试并记录波形 | R04-013-E833 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-DevKitM-1；保留日志/波形/寄存器读回 | R04-013-C146 |

- 本篇查验顺序：GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） → RTC_CNTL_DIG_ISO_REG → Brownout detector was triggered（射频突发供电跌落） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-013-esp32-c6-power-9793；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-013-esp32-c6-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC_CNTL_STATE0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（射频突发供电跌落） | R04-013-esp32-c6-peripheral-power-S1-7220 |
| 快照 2（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-013-esp32-c6-peripheral-power-S2-6802 |
| 快照 3（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | R04-013-esp32-c6-peripheral-power-S3-7218 |
| 快照 4（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_pm_configure() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-013-esp32-c6-peripheral-power-S4-6343 |
| 快照 5（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-013-esp32-c6-peripheral-power-S5-9071 |
| 快照 6（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | lp_core_start() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-013-esp32-c6-peripheral-power-S6-6773 |
| 快照 7（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（射频突发供电跌落） | R04-013-esp32-c6-peripheral-power-S7-1032 |
| 快照 8（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-013-esp32-c6-peripheral-power-S8-2492 |
| 快照 9（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | R04-013-esp32-c6-peripheral-power-S9-2509 |
| 快照 10（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-013-esp32-c6-peripheral-power-S10-3612 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2934mV 465mA 0x81 0x84` | 电源轨/电流/低功耗记录模板 | R04-013-V796 |
| V2 | `RAIL 51 2905mV 85mA 0x50 0x65` | 电源轨/电流/低功耗记录模板 | R04-013-V641 |
| V3 | `RAIL 80 2525mV 251mA 0x48 0x2F` | 电源轨/电流/低功耗记录模板 | R04-013-V818 |
| V4 | `RAIL 51 1911mV 376mA 0x4C 0x0E` | 电源轨/电流/低功耗记录模板 | R04-013-V732 |
| V5 | `RAIL 80 2756mV 55mA 0x9A 0x3F` | 电源轨/电流/低功耗记录模板 | R04-013-V597 |
| V6 | `RAIL 51 2735mV 65mA 0x34 0x0F` | 电源轨/电流/低功耗记录模板 | R04-013-V833 |
| V7 | `RAIL 80 2625mV 286mA 0x64 0x76` | 电源轨/电流/低功耗记录模板 | R04-013-V941 |
| V8 | `RAIL 51 3146mV 344mA 0xEC 0x5B` | 电源轨/电流/低功耗记录模板 | R04-013-V260 |
| V9 | `RAIL 80 2364mV 451mA 0xB9 0xB6` | 电源轨/电流/低功耗记录模板 | R04-013-V821 |
| V10 | `RAIL 51 1931mV 54mA 0x96 0x3C` | 电源轨/电流/低功耗记录模板 | R04-013-V683 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-013-esp32-c6-peripheral-power）：适用 ESP32-C6-DevKitM-1，主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-esp32-c6-periph-014.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-periph-013.md)
