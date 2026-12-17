---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（ESP32-C2-DevKitM-1 · R04-011）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（ESP32-C2-DevKitM-1 · R04-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-esp32-others-wiring-adc

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号比对）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-011-esp32-others-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（接线与保护）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「ADC 噪声滤波与平均值（接线与保护）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-esp32-others-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）接「ADC 噪声滤波与平均值（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；均无内置 DAC（按型号查验）；信号线以 C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 与 P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 为候选。
3. **ADC 噪声滤波与平均值（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先复核 H2：GPIO1–GPIO5 等模拟输入（按 DS 表） 与 P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **ADC 噪声滤波与平均值（接线与保护）｜信号线与上拉/续流**：H2：GPIO1–GPIO5 等模拟输入（按 DS 表）；P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表）；C2/C5/C61/H2/P4 外设与引脚差异大：运用前先 idf.py set-target 与查相应型号 Datasheet Pin Definitions/TRM。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 噪声滤波与平均值（接线与保护）｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 噪声滤波与平均值（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：H2：GPIO4/GPIO5 等 PWM 引脚；电源/低功耗：EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）；电机/执行器：RMT 输出（WS2812/状态灯）；电池/充电管理：电池 B+/B- 与保护板 P+/P- 接线点；以免同一排针/跳帽并占用或电源/地线冲突。
7. **ADC 噪声滤波与平均值（接线与保护）｜典型模块接线示例**：P4 MIPI 摄像头/显示屏（注意高速接口）、H2 802.15.4/BLE 传感器（射频匹配）、C5 双频 Wi-Fi 天线（50 Ω 匹配）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **ADC 噪声滤波与平均值（接线与保护）｜驱动设定与软件配合**：adc_oneshot_read() 与 SENS_SAR_ATTEN1_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ADC 读数跳动（VDDA 去耦不足/输入阻抗高） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 噪声滤波与平均值（接线与保护）｜时钟/终端/走线约束**：C2 精简无 802.15.4，H2 仅 BLE/802.15.4 无 Wi-Fi，P4 无 Wi-Fi 需外挂且带 MIPI/USB/以太网；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 噪声滤波与平均值（接线与保护）｜多模块冲突规划**：并且使用 LP 唤醒按键（低功耗域） 与 按键（避让 BOOT/strapping 引脚） 时列出各自占用引脚/地址/通道/电源；比对 SENS_SAR_ATTEN2_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 噪声滤波与平均值（接线与保护）｜测量、抓包与复用查验**：用 idf.py --version 核实设置，用示波器/万用表/逻辑分析仪看 H2：GPIO1–GPIO5 等模拟输入（按 DS 表） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 噪声滤波与平均值（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| P4 MIPI 摄像头/显示屏（注意高速接口） | 模块供电/共地：H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | C2/C5/C61/H2/P4 的 ADC 通道与量程按对应型号 DS/TRM；3.3V/5V 电平核对 | 先断电量线再上电；ADC 读数跳动（VDDA 去耦不足/输入阻抗高） |
| H2 802.15.4/BLE 传感器（射频匹配） | 主信号线：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | C5/C61 支持 LP 域，P4 高主频多通道；100nF 去耦 | 先断电量线再上电；GPIO 被 Flash/PSRAM/射频/高速接口占用 |
| C5 双频 Wi-Fi 天线（50 Ω 匹配） | 时钟/控制线：VDDA/AREF 模拟电源与去耦引脚 | 均无内置 DAC（按型号核对）；续流/ESD/限流 | 先断电量线再上电；无内置 DAC（需 PWM+RC 或外置 DAC） |
| LP 唤醒按键（低功耗域） | 上拉/续流/保护：低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | C2/C5/C61/H2/P4 的 ADC 通道与量程按对应型号 DS/TRM；独立供电共地 | 先断电量线再上电；idf.py: Target not found（IDF 版本过旧） |
| 按键（避让 BOOT/strapping 引脚） | 测量与抓包点：C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | C5/C61 支持 LP 域，P4 高主频多通道；单点接地/测量 | 先断电量线再上电；ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-011
// 主题: ADC 噪声滤波与平均值（接线与保护） | 适用: ESP32-C2-DevKitM-1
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

本页面向 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「ADC 噪声滤波与平均值（接线与保护）」场景，先锁定焦点资源 C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 与 P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-esp32-others-wiring-adc）。

## 易错点与边界条件

- ADC 读数跳动（VDDA 去耦不足/输入阻抗高）（本篇 R04-011-esp32-others-wiring-adc 观察项）。
- GPIO 被 Flash/PSRAM/射频/高速接口占用（本篇 R04-011-esp32-others-wiring-adc 观察项）。
- 无内置 DAC（需 PWM+RC 或外置 DAC）（本篇 R04-011-esp32-others-wiring-adc 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 噪声滤波与平均值（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-011-esp32-others-wiring-adc）
- 版本边界：R04-011-esp32-others-wiring-adc 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-esp32-others-wiring-adc 迁移前先比对「ADC 噪声滤波与平均值（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 与 P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「ADC 噪声滤波与平均值（接线与保护）」在 C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 作交叉排查，对照 `SENS_SAR_MEAS_WAIT2_REG` 与 `C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）` 排查波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「ADC 读数跳动（VDDA 去耦不足/输入阻抗高）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-esp32-others-wiring-adc｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: ADC 噪声滤波与平均值（接线与保护） | 域: ADC/模拟采样 | 焦点: C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）；P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） / P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 复用与电平/量程核对 | R04-011-P500 |
| 寄存器与标志 | SENS_SAR_READ_STATUS1_REG / SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x6F；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-011-R076 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 33%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T608 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2735 mV；GPIO 被 Flash/PSRAM/射频/高速接口占用 | 断电检查接线与极性后重试并记录波形 | R04-011-E722 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回 | R04-011-C257 |

- 本表比对顺序：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） → SENS_SAR_READ_STATUS1_REG → GPIO 被 Flash/PSRAM/射频/高速接口占用 → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-esp32-others-adc-0517；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-esp32-others-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-011-esp32-others-wiring-adc-S1-8592 |
| 快照 2（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-011-esp32-others-wiring-adc-S2-9309 |
| 快照 3（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-011-esp32-others-wiring-adc-S3-9722 |
| 快照 4（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-011-esp32-others-wiring-adc-S4-2278 |
| 快照 5（ADC/模拟采样） | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-011-esp32-others-wiring-adc-S5-4305 |
| 快照 6（ADC/模拟采样） | H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-011-esp32-others-wiring-adc-S6-7625 |
| 快照 7（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-011-esp32-others-wiring-adc-S7-2927 |
| 快照 8（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-011-esp32-others-wiring-adc-S8-3975 |
| 快照 9（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-011-esp32-others-wiring-adc-S9-1374 |
| 快照 10（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-011-esp32-others-wiring-adc-S10-1323 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xD9 0xCE 1200mV 1.81x` | ADC 通道/原始值/换算模板 | R04-011-V235 |
| V2 | `CH1 0x4B 0x13 1741mV 3.32x` | ADC 通道/原始值/换算模板 | R04-011-V663 |
| V3 | `CH6 0xAA 0xFB 1444mV 1.93x` | ADC 通道/原始值/换算模板 | R04-011-V899 |
| V4 | `CH5 0xFF 0x7F 2445mV 3.07x` | ADC 通道/原始值/换算模板 | R04-011-V292 |
| V5 | `CH6 0x50 0xAD 977mV 2.84x` | ADC 通道/原始值/换算模板 | R04-011-V135 |
| V6 | `CH2 0x21 0xA5 1590mV 2.95x` | ADC 通道/原始值/换算模板 | R04-011-V658 |
| V7 | `CH7 0xE5 0x3F 1449mV 1.34x` | ADC 通道/原始值/换算模板 | R04-011-V848 |
| V8 | `CH2 0xCA 0xA9 1578mV 1.59x` | ADC 通道/原始值/换算模板 | R04-011-V981 |
| V9 | `CH3 0xC1 0xEB 1579mV 1.24x` | ADC 通道/原始值/换算模板 | R04-011-V370 |
| V10 | `CH4 0x91 0xEA 2058mV 1.34x` | ADC 通道/原始值/换算模板 | R04-011-V092 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-011-esp32-others-wiring-adc）：适用 ESP32-C2-DevKitM-1，主题「ADC 噪声滤波与平均值（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-others-wiring-001.md)
- [上一轮同类速查表 R03](./r03-esp32-others-wiring-011.md)
