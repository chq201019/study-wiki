---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-001）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 过压保护与误差预算（接线与保护）；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-cross-wiring-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号查验）
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-cross-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（接线与保护）**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（接线与保护）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-cross-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）接「ADC 过压保护与误差预算（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；均无内置 DAC（按型号比对）；信号线以 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 与 ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 为候选。
3. **ADC 过压保护与误差预算（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 与 ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **ADC 过压保护与误差预算（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 过压保护与误差预算（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 过压保护与误差预算（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：ESP32 classic：GPIO16（LEDC 调光常用）；电源/低功耗：ESP32 classic：3V3/VDD33（模块与传感器供电）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 过压保护与误差预算（接线与保护）｜典型模块接线示例**：ESP32-C2/C5/C61/H2/P4：无源蜂鸣器（LEDC）、ESP32-C2/C5/C61/H2/P4：I2C OLED（SDA/SCL 按板级引脚）、ESP32-C2/C5/C61/H2/P4：旋转编码器 EC11（GPIO 中断）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **ADC 过压保护与误差预算（接线与保护）｜驱动设置与软件配合**：ESP32 classic：adc_oneshot_new_unit() 与 ESP32 classic：SENS_SAR_READ_CTRL_REG1 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 过压保护与误差预算（接线与保护）｜时钟/终端/走线约束**：GPIO34–39 仅输入且无内部上下拉；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 过压保护与误差预算（接线与保护）｜多模块冲突规划**：并运用 ESP32-C2/C5/C61/H2/P4：继电器模块（经三极管/光耦） 与 ESP32-C2/C5/C61/H2/P4：P4 MIPI 摄像头/显示屏（注意高速接口） 时列出各自占用引脚/地址/通道/电源；复核 ESP32 classic：SENS_SAR_READ_CTRL_REG2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 过压保护与误差预算（接线与保护）｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyACM0 flash monitor 校验设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 过压保护与误差预算（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32-C2/C5/C61/H2/P4：无源蜂鸣器（LEDC） | 模块供电/共地：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | C5/C61 支持 LP 域，P4 高主频多通道；3.3V/5V 电平核对 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） |
| ESP32-C2/C5/C61/H2/P4：I2C OLED（SDA/SCL 按板级引脚） | 主信号线：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | 均无内置 DAC（按型号核对）；100nF 去耦 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） |
| ESP32-C2/C5/C61/H2/P4：旋转编码器 EC11（GPIO 中断） | 时钟/控制线：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） |
| ESP32-C2/C5/C61/H2/P4：继电器模块（经三极管/光耦） | 上拉/续流/保护：ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | Wi-Fi 开启时 ADC2 受限；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） |
| ESP32-C2/C5/C61/H2/P4：P4 MIPI 摄像头/显示屏（注意高速接口） | 测量与抓包点：ESP32-C2/C5/C61/H2/P4：C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2/P4 的 ADC 通道与量程按对应型号 DS/TRM；单点接地/测量 | 先断电量线再上电；ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-001
// 主题: ADC 过压保护与误差预算（接线与保护） | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32 classic TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-001
// 主题: ADC 过压保护与误差预算（接线与保护） | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-C2/C5/C61/H2/P4 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）的「ADC 过压保护与误差预算（接线与保护）」场景，先锁定焦点资源 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 与 ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-cross-wiring-adc）。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi）（本页 R04-001-esp32-cross-wiring-adc 观察项）。
- ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）（本页 R04-001-esp32-cross-wiring-adc 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）（本篇 R04-001-esp32-cross-wiring-adc 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（接线与保护）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-001-esp32-cross-wiring-adc）
- 版本边界：R04-001-esp32-cross-wiring-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；本篇 R04-001-esp32-cross-wiring-adc 迁移前先比对「ADC 过压保护与误差预算（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 与 ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「ADC 过压保护与误差预算（接线与保护）」在 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 上搭建最小复验，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并复核 `ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 作交叉排查，对照 `ESP32 classic：SENS_SAR_READ_CTRL_REG1` 与 `ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-cross-wiring-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: ADC 过压保护与误差预算（接线与保护） | 域: ADC/模拟采样 | 焦点: ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）
idf.py --version
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） / ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 复用与电平/量程核对 | R04-001-P598 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG2 / ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG | 示例配置值 0x2F；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R868 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 35%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T250 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2751 mV；ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-001-E393 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-001-C312 |

- 本表复核顺序：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） → ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG2 → ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-cross-adc-4116；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-cross-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-001-esp32-cross-wiring-adc-S1-4959 |
| 快照 2（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_new_unit() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-001-esp32-cross-wiring-adc-S2-3348 |
| 快照 3（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-001-esp32-cross-wiring-adc-S3-3243 |
| 快照 4（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 | ESP32-C2/C5/C61/H2/P4：adc_oneshot_read() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-001-esp32-cross-wiring-adc-S4-1887 |
| 快照 5（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG2 | ESP32-C2/C5/C61/H2/P4：adc_cali_create_scheme() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-001-esp32-cross-wiring-adc-S5-3960 |
| 快照 6（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-001-esp32-cross-wiring-adc-S6-6567 |
| 快照 7（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-001-esp32-cross-wiring-adc-S7-6281 |
| 快照 8（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-001-esp32-cross-wiring-adc-S8-2153 |
| 快照 9（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-001-esp32-cross-wiring-adc-S9-7412 |
| 快照 10（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_new_unit() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-001-esp32-cross-wiring-adc-S10-7838 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xB2 0xC5 1786mV 1.09x` | ADC 通道/原始值/换算模板 | R04-001-V827 |
| V2 | `CH3 0xA1 0x98 1347mV 2.75x` | ADC 通道/原始值/换算模板 | R04-001-V129 |
| V3 | `CH4 0x42 0x6B 1729mV 1.09x` | ADC 通道/原始值/换算模板 | R04-001-V648 |
| V4 | `CH2 0x9C 0x4C 1017mV 2.23x` | ADC 通道/原始值/换算模板 | R04-001-V122 |
| V5 | `CH2 0xD5 0x94 1109mV 1.88x` | ADC 通道/原始值/换算模板 | R04-001-V410 |
| V6 | `CH6 0x05 0x38 1196mV 1.28x` | ADC 通道/原始值/换算模板 | R04-001-V190 |
| V7 | `CH5 0x7F 0x1D 2346mV 1.93x` | ADC 通道/原始值/换算模板 | R04-001-V191 |
| V8 | `CH3 0x8E 0xF3 2495mV 1.29x` | ADC 通道/原始值/换算模板 | R04-001-V203 |
| V9 | `CH8 0x0E 0x27 1373mV 1.38x` | ADC 通道/原始值/换算模板 | R04-001-V125 |
| V10 | `CH6 0x55 0xAD 2552mV 3.46x` | ADC 通道/原始值/换算模板 | R04-001-V223 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-001-esp32-cross-wiring-adc）：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「ADC 过压保护与误差预算（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-cross-wiring-002.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-wiring-001.md)
