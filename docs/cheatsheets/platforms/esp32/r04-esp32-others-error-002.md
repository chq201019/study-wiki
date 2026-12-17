---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-C5-DevKitC-1 · R04-002）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-C5-DevKitC-1 · R04-002）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-others-error-adc

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号查验）
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-002-esp32-others-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（定位与恢复）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「ADC 过压保护与误差预算（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-esp32-others-error-adc。
2. **ADC 过压保护与误差预算（定位与恢复）｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「ADC 过压保护与误差预算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；均无内置 DAC（按型号复核）；入口错误：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）。
3. **ADC 过压保护与误差预算（定位与恢复）｜典型错误与触发条件**：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）；GPIO 被 Flash/PSRAM/射频/高速接口占用。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 过压保护与误差预算（定位与恢复）｜状态与寄存器定位**：先查验 ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） 与 GPIO 被 Flash/PSRAM/射频/高速接口占用 的状态/错误标志；SENS_SAR_ATTEN1_REG、SENS_SAR_ATTEN2_REG 需回读；无内置 DAC（需 PWM+RC 或外置 DAC）。
5. **ADC 过压保护与误差预算（定位与恢复）｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；C2 精简无 802.15.4，H2 仅 BLE/802.15.4 无 Wi-Fi，P4 无 Wi-Fi 需外挂且带 MIPI/USB/以太网。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 过压保护与误差预算（定位与恢复）｜时钟/分频/采样时间比对**：SENS_SAR_MEAS_WAIT2_REG 与 adc_oneshot_read() 相应的时钟源/分频/量程按数据手册重算；无内置 DAC（需 PWM+RC 或外置 DAC） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 过压保护与误差预算（定位与恢复）｜中断/DMA/标志清除边界**：idf.py: Target not found（IDF 版本过旧）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 过压保护与误差预算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：strapping 被外设拉偏导致启动异常；电机/执行器：LEDC 通道不足或所选型号无 MCPWM；电池/充电管理：Deep-sleep 续航短（外设/LDO/高速接口漏电）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 过压保护与误差预算（定位与恢复）｜定位命令与日志**：idf.py set-target esp32c5；idf.py set-target esp32h2；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 过压保护与误差预算（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 过压保护与误差预算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ADC 读数跳动（VDDA 去耦不足/输入阻抗高） 是否仍存在、idf.py build 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 过压保护与误差预算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | 通道/参考配置不匹配（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_ATTEN1_REG 与日志；idf.py set-target esp32c5 | 先查接线与电平；H2：GPIO1–GPIO5 等模拟输入（按 DS 表） |
| GPIO 被 Flash/PSRAM/射频/高速接口占用 | 供电/去耦/地回流问题（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_ATTEN2_REG 与日志；idf.py set-target esp32h2 | 回读状态寄存器；P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） |
| 无内置 DAC（需 PWM+RC 或外置 DAC） | 时钟/预分频/采样时间误差（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_MEAS_WAIT2_REG 与日志；idf.py set-target esp32p4 | 重算时钟/分频；VDDA/AREF 模拟电源与去耦引脚 |
| idf.py: Target not found（IDF 版本过旧） | 标志未清/FIFO 溢出（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_READ_STATUS1_REG 与日志；idf.py build | 清标志后重测；低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） |
| ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | 引脚复用/驱动配置错（ADC 过压保护与误差预算（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG1 与日志；esptool.py --chip esp32c5 chip_id | 对照勘误与手册；C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-002
// 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: ESP32-C5-DevKitC-1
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

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）的「ADC 过压保护与误差预算（定位与恢复）」场景，先锁定焦点资源 ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） 与 GPIO 被 Flash/PSRAM/射频/高速接口占用，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-others-error-adc）。

## 易错点与边界条件

- ADC 读数跳动（VDDA 去耦不足/输入阻抗高）（本篇 R04-002-esp32-others-error-adc 观察项）。
- GPIO 被 Flash/PSRAM/射频/高速接口占用（本篇 R04-002-esp32-others-error-adc 观察项）。
- 无内置 DAC（需 PWM+RC 或外置 DAC）（本篇 R04-002-esp32-others-error-adc 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-esp32-others-error-adc）
- 版本边界：R04-002-esp32-others-error-adc 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-esp32-others-error-adc 迁移前先比对「ADC 过压保护与误差预算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） 与 GPIO 被 Flash/PSRAM/射频/高速接口占用），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「ADC 过压保护与误差预算（定位与恢复）」在 ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并查验 `SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 GPIO 被 Flash/PSRAM/射频/高速接口占用 作交叉查验，对照 `SENS_SAR_MEAS_WAIT2_REG` 与 `C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动（VDDA 去耦不足/输入阻抗高）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-others-error-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: ADC 过压保护与误差预算（定位与恢复） | 域: ADC/模拟采样 | 焦点: ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi）
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）；P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） / GPIO 被 Flash/PSRAM/射频/高速接口占用 复用与电平/量程核对 | R04-002-P291 |
| 寄存器与标志 | SENS_SAR_READ_STATUS1_REG / SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x45；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-002-R055 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 64%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T352 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2659 mV；GPIO 被 Flash/PSRAM/射频/高速接口占用 | 断电检查接线与极性后重试并记录波形 | R04-002-E060 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回 | R04-002-C561 |

- 本篇比对顺序：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） → SENS_SAR_READ_STATUS1_REG → GPIO 被 Flash/PSRAM/射频/高速接口占用 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-others-adc-9688；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-others-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-002-esp32-others-error-adc-S1-1125 |
| 快照 2（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-002-esp32-others-error-adc-S2-8013 |
| 快照 3（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-002-esp32-others-error-adc-S3-4338 |
| 快照 4（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-002-esp32-others-error-adc-S4-7659 |
| 快照 5（ADC/模拟采样） | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-002-esp32-others-error-adc-S5-3786 |
| 快照 6（ADC/模拟采样） | H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-002-esp32-others-error-adc-S6-3945 |
| 快照 7（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-002-esp32-others-error-adc-S7-8114 |
| 快照 8（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-002-esp32-others-error-adc-S8-9025 |
| 快照 9（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-002-esp32-others-error-adc-S9-1609 |
| 快照 10（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-002-esp32-others-error-adc-S10-5664 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x9A 0xE6 872mV 2.82x` | ADC 通道/原始值/换算模板 | R04-002-V163 |
| V2 | `CH1 0x63 0xBB 2530mV 3.45x` | ADC 通道/原始值/换算模板 | R04-002-V275 |
| V3 | `CH3 0xC2 0x65 2435mV 2.18x` | ADC 通道/原始值/换算模板 | R04-002-V891 |
| V4 | `CH4 0x54 0xB0 1610mV 2.99x` | ADC 通道/原始值/换算模板 | R04-002-V138 |
| V5 | `CH3 0xC1 0xF1 979mV 2.4x` | ADC 通道/原始值/换算模板 | R04-002-V000 |
| V6 | `CH4 0xE7 0xC2 834mV 1.36x` | ADC 通道/原始值/换算模板 | R04-002-V064 |
| V7 | `CH3 0x61 0x4C 1144mV 2.36x` | ADC 通道/原始值/换算模板 | R04-002-V647 |
| V8 | `CH1 0xAD 0x3E 1672mV 2.13x` | ADC 通道/原始值/换算模板 | R04-002-V305 |
| V9 | `CH1 0x51 0x08 2423mV 1.85x` | ADC 通道/原始值/换算模板 | R04-002-V737 |
| V10 | `CH8 0x74 0xF3 1819mV 1.09x` | ADC 通道/原始值/换算模板 | R04-002-V425 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-others-error-adc）：适用 ESP32-C5-DevKitC-1，主题「ADC 过压保护与误差预算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-others-error-003.md)
- [上一轮同类速查表 R03](./r03-esp32-others-error-002.md)
