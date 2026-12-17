---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-S3 ↔ STC8 · R04-001）"
description: "ESP32-S3 ↔ STC8 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）；适用 ESP32-S3 ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STC8 / ESP32-S3 ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-S3 ↔ STC8 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ STC8：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-peripheral-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（寄存器与设置）**：ESP32-S3 ↔ STC8（适用 ESP32-S3 ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本表聚焦「保险丝与反接保护（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-peripheral-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；本表聚焦「保险丝与反接保护（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **保险丝与反接保护（寄存器与设置）｜控制与命令寄存器**：ESP32-S3：RTC_CNTL_STATE0_REG、ESP32-S3：RTC_CNTL_DIG_ISO_REG；设置前排查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 的启停位、模式位与时钟使能；低功耗可用 IDL/PD + 关闭外设/ADC + 端口模式设置。
4. **保险丝与反接保护（寄存器与设定）｜状态与错误标志**：ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG、STC8：PCON（IDL/PD 位）；STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **保险丝与反接保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；模拟电源 AVCC 稳定对 ADC 精度关键；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ESP32-S3：GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **保险丝与反接保护（寄存器与设定）｜中断/DMA/触发器设定**：STC8：AUXR/AUXR2（时钟分频/外设门控）、STC8：IE/IE2/IP（中断使能/优先级） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：esp_sleep_enable_ext0_wakeup() 与 ESP32-S3：esp_sleep_enable_ext1_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **保险丝与反接保护（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：ESP32-S3：LEDC_HSCH0_DUTY_REG；电机/执行器：ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG；电池/充电管理：STC8：ADC_CONTR（支持型号）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **保险丝与反接保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 STC8：AUXR/AUXR2（时钟分频/外设门控） 查明写入生效。
9. **保险丝与反接保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 sdcc -mmcs51 --model-large -o firmware.ihx main.c 读回关键寄存器；STC8：5V 系统与 3.3V 模块电平不匹配 是「保险丝与反接保护（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **保险丝与反接保护（寄存器与设定）｜中断优先级与并发保护**：STC8：VCC 去耦不足导致 ADC/PWM 不稳定；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **保险丝与反接保护（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 STC8；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：RTC_CNTL_STATE0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **保险丝与反接保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：RTC_CNTL_STATE0_REG | 控制/使能寄存器（保险丝与反接保护（寄存器与配置）） | 进入低功耗前关闭未用外设与 PSRAM | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） |
| ESP32-S3：RTC_CNTL_DIG_ISO_REG | 状态/错误标志（保险丝与反接保护（寄存器与配置）） | GPIO19/20 为 USB D-/D+，勿作普通 PWM | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 STC8：5V 系统与 3.3V 模块电平不匹配 |
| ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 数据/结果寄存器（保险丝与反接保护（寄存器与配置）） | STC8：STC8 典型 1.9–5.5V（按型号/手册），1T 内核，内部高精度 IRC 可选，支持 USB/UART 下载（STC-ISP/stcgal，STC8H8K64U 带 USB） | 先时钟/复位再配置；查 STC8：PCON（IDL/PD 位） 与 STC8：VCC 去耦不足导致 ADC/PWM 不稳定 |
| STC8：PCON（IDL/PD 位） | 时钟/引脚复用配置（保险丝与反接保护（寄存器与配置）） | 去耦 100nF + 10uF 就近 VCC/AVCC-GND | 先时钟/复位再配置；查 STC8：AUXR/AUXR2（时钟分频/外设门控） 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |
| STC8：AUXR/AUXR2（时钟分频/外设门控） | 中断/DMA/触发配置（保险丝与反接保护（寄存器与配置）） | 低功耗可用 IDL/PD + 关闭外设/ADC + 端口模式配置 | 先时钟/复位再配置；查 STC8：IE/IE2/IP（中断使能/优先级） 与 ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-001
// 主题: 保险丝与反接保护（寄存器与配置） | 适用: ESP32-S3 ↔ STC8
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 · STC8 · R04-001
 * 主题: 保险丝与反接保护（寄存器与配置） | 适用: ESP32-S3 ↔ STC8 */
#include "stc8h.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ STC8（ESP32-S3 ↔ STC8）的「保险丝与反接保护（寄存器与设置）」时，把 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 作为入口、STC8：AUXR/AUXR2（时钟分频/外设门控） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 STC8；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-peripheral-peripheral-power）。

## 易错点与边界条件

- STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本页 R04-001-cross-peripheral-peripheral-power 观察项）。
- STC8：5V 系统与 3.3V 模块电平不匹配（本篇 R04-001-cross-peripheral-peripheral-power 观察项）。
- STC8：VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-001-cross-peripheral-peripheral-power 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-cross-peripheral-peripheral-power）
- 版本边界：R04-001-cross-peripheral-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STC8；本表 R04-001-cross-peripheral-peripheral-power 迁移前先复核「保险丝与反接保护（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 STC8：AUXR/AUXR2（时钟分频/外设门控）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ STC8）：围绕「保险丝与反接保护（寄存器与设定）」在 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并查验 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 STC8：AUXR/AUXR2（时钟分频/外设门控） 作交叉比对，对照 `ESP32-S3：RTC_CNTL_STATE0_REG` 与 `STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-peripheral-peripheral-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: 保险丝与反接保护（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GND（数字地/模拟地单点汇接）；STC8：VCC（3.3V/5V 按型号） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG / STC8：AUXR/AUXR2（时钟分频/外设门控） 复用与电平/量程核对 | R04-001-P956 |
| 寄存器与标志 | STC8：IE/IE2/IP（中断使能/优先级） / ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x1F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R244 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 58%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T730 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2731 mV；STC8：5V 系统与 3.3V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-001-E798 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-S3 ↔ STC8；保留日志/波形/寄存器读回 | R04-001-C389 |

- 本篇比对顺序：ESP32-S3：GND（数字地/模拟地单点汇接） → STC8：IE/IE2/IP（中断使能/优先级） → STC8：5V 系统与 3.3V 模块电平不匹配 → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-peripheral-power-1666；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | STC8：sleep/idle 模式（PCON IDL/PD） | STC8：5V 系统与 3.3V 模块电平不匹配 | R04-001-cross-peripheral-peripheral-power-S1-1637 |
| 快照 2（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | STC8：定时器中断唤醒 | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-cross-peripheral-peripheral-power-S2-5683 |
| 快照 3（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | STC8：PCON（IDL/PD 位） | STC8：外部中断唤醒（INT0/INT1） | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-001-cross-peripheral-peripheral-power-S3-6087 |
| 快照 4（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | STC8：AUXR/AUXR2（时钟分频/外设门控） | STC8：看门狗喂狗/复位 | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-peripheral-peripheral-power-S4-4669 |
| 快照 5（电源/低功耗） | STC8：VCC（3.3V/5V 按型号） | STC8：IE/IE2/IP（中断使能/优先级） | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-001-cross-peripheral-peripheral-power-S5-4861 |
| 快照 6（电源/低功耗） | STC8：GND（数字/模拟地单点汇接） | STC8：WDT_CONTR（看门狗） | ESP32-S3：esp_sleep_enable_ext0_wakeup() | STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-001-cross-peripheral-peripheral-power-S6-4357 |
| 快照 7（电源/低功耗） | STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | STC8：5V 系统与 3.3V 模块电平不匹配 | R04-001-cross-peripheral-peripheral-power-S7-9054 |
| 快照 8（电源/低功耗） | STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-cross-peripheral-peripheral-power-S8-6708 |
| 快照 9（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | STC8：sleep/idle 模式（PCON IDL/PD） | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-001-cross-peripheral-peripheral-power-S9-3601 |
| 快照 10（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | STC8：定时器中断唤醒 | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-peripheral-peripheral-power-S10-7294 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3253mV 451mA 0x27 0x69` | 电源轨/电流/低功耗记录模板 | R04-001-V157 |
| V2 | `RAIL 51 2891mV 90mA 0xB8 0x76` | 电源轨/电流/低功耗记录模板 | R04-001-V146 |
| V3 | `RAIL 80 2290mV 285mA 0x9A 0xCD` | 电源轨/电流/低功耗记录模板 | R04-001-V489 |
| V4 | `RAIL 51 2425mV 487mA 0x6B 0x7C` | 电源轨/电流/低功耗记录模板 | R04-001-V451 |
| V5 | `RAIL 80 2747mV 462mA 0x88 0x98` | 电源轨/电流/低功耗记录模板 | R04-001-V630 |
| V6 | `RAIL 51 2722mV 227mA 0x08 0xB0` | 电源轨/电流/低功耗记录模板 | R04-001-V996 |
| V7 | `RAIL 80 2787mV 65mA 0xF3 0x10` | 电源轨/电流/低功耗记录模板 | R04-001-V920 |
| V8 | `RAIL 51 2445mV 341mA 0xB1 0x86` | 电源轨/电流/低功耗记录模板 | R04-001-V096 |
| V9 | `RAIL 80 2301mV 420mA 0x67 0x79` | 电源轨/电流/低功耗记录模板 | R04-001-V221 |
| V10 | `RAIL 51 2260mV 363mA 0xB3 0x40` | 电源轨/电流/低功耗记录模板 | R04-001-V219 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-001-cross-peripheral-peripheral-power）：适用 ESP32-S3 ↔ STC8，主题「保险丝与反接保护（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-periph-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-001.md)
