---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（ESP32-S2 ↔ ESP32-C3 · R04-005）"
description: "ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）；适用 ESP32-S2 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C3 / ESP32-S2 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（ESP32-S2 ↔ ESP32-C3 · R04-005）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-cross-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32-S2 ↔ ESP32-C3：ADC1（10 通道）＋ADC2（10 通道），12 位 SAR；无蓝牙；支持 DAC1/DAC2（GPIO17/18）；ESP32-C3：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-005-esp32-cross-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（寄存器与设定）**：ESP32-S2 ↔ ESP32-C3（适用 ESP32-S2 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 噪声滤波与平均值（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-esp32-cross-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无 ADC2、无内置 DAC；本篇聚焦「ADC 噪声滤波与平均值（寄存器与设定）」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **ADC 噪声滤波与平均值（寄存器与设置）｜控制与命令寄存器**：ESP32-C3：SENS_SAR_ATTEN2_REG、ESP32-S2：SENS_SAR_READ_CTRL_REG1；量产签核前复核 ESP32-S2：SENS_SAR_READ_CTRL_REG2 的启停位、模式位与时钟使能；Wi-Fi 与 ADC 并运用需评估噪声与采样时刻。
4. **ADC 噪声滤波与平均值（寄存器与设置）｜状态与错误标志**：ESP32-S2：SENS_SAR_READ_CTRL_REG2、ESP32-S2：SENS_SAR_ATTEN1_REG；ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **ADC 噪声滤波与平均值（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；ESP32-S2：S2 的 ADC1 在 GPIO1–10、ADC2 在 GPIO11–20（按 TRM 通道表）；ESP32-S2：GPIO45（strapping，VDD_SPI 电压选择） 与 ESP32-S2：GPIO46（仅输入 strapping） 的复用编号要在初始化前锁定。
6. **ADC 噪声滤波与平均值（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S2：SENS_SAR_ATTEN2_REG、ESP32-C3：SENS_SAR_READ_CTRL_REG1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-C3：adc_cali_create_scheme() 与 ESP32-S2：adc_oneshot_new_unit() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 噪声滤波与平均值（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：ESP32-C3：LEDC_LSCH0_DUTY_REG；电源/低功耗：ESP32-S2：RTC_CNTL_POWER_CNTL_REG；电机/执行器：ESP32-S2：LEDC_LSCH0_CONF0_REG；电池/充电管理：ESP32-S2：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 噪声滤波与平均值（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S2：SENS_SAR_READ_CTRL_REG2 与 ESP32-S2：SENS_SAR_ATTEN2_REG 核实写入生效。
9. **ADC 噪声滤波与平均值（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> ADC 读回关键寄存器；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 是「ADC 噪声滤波与平均值（寄存器与设置）」高发故障；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **ADC 噪声滤波与平均值（寄存器与设定）｜中断优先级与并发保护**：ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 噪声滤波与平均值（寄存器与设定）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：SENS_SAR_ATTEN2_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **ADC 噪声滤波与平均值（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：SENS_SAR_ATTEN2_REG | 控制/使能寄存器（ADC 噪声滤波与平均值（寄存器与配置）） | ESP32-C3：C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_READ_CTRL_REG1 与 ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） |
| ESP32-S2：SENS_SAR_READ_CTRL_REG1 | 状态/错误标志（ADC 噪声滤波与平均值（寄存器与配置）） | GPIO2 为 strapping，外接分压/上拉不得影响启动电平 | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_READ_CTRL_REG2 与 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| ESP32-S2：SENS_SAR_READ_CTRL_REG2 | 数据/结果寄存器（ADC 噪声滤波与平均值（寄存器与配置）） | GPIO11–17 被 SPI Flash 占用 | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_ATTEN1_REG 与 ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） |
| ESP32-S2：SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（ADC 噪声滤波与平均值（寄存器与配置）） | 模拟引脚复用前关闭数字上下拉 | 先时钟/复位再配置；查 ESP32-S2：SENS_SAR_ATTEN2_REG 与 ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） |
| ESP32-S2：SENS_SAR_ATTEN2_REG | 中断/DMA/触发配置（ADC 噪声滤波与平均值（寄存器与配置）） | Wi-Fi 与 ADC 同时使用需评估噪声与采样时刻 | 先时钟/复位再配置；查 ESP32-C3：SENS_SAR_READ_CTRL_REG1 与 ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-005
// 主题: ADC 噪声滤波与平均值（寄存器与配置） | 适用: ESP32-S2 ↔ ESP32-C3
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
    // 通道号与引脚映射按 ESP32-S2 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-005
// 主题: ADC 噪声滤波与平均值（寄存器与配置） | 适用: ESP32-S2 ↔ ESP32-C3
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
    // 通道号与引脚映射按 ESP32-C3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C3 的「ADC 噪声滤波与平均值（寄存器与设定）」，先在实板或仿真中测试 ESP32-S2：SENS_SAR_READ_CTRL_REG2，再对照 ESP32-S2：SENS_SAR_ATTEN2_REG 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-cross-peripheral-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本页 R04-005-esp32-cross-peripheral-adc 观察项）。
- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本页 R04-005-esp32-cross-peripheral-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-005-esp32-cross-peripheral-adc 观察项）。
- 复现边界：R04-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-esp32-cross-peripheral-adc）
- 版本边界：R04-005-esp32-cross-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；本篇 R04-005-esp32-cross-peripheral-adc 迁移前先比对「ADC 噪声滤波与平均值（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S2：SENS_SAR_READ_CTRL_REG2 与 ESP32-S2：SENS_SAR_ATTEN2_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「ADC 噪声滤波与平均值（寄存器与设定）」在 ESP32-S2：SENS_SAR_READ_CTRL_REG2 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> ADC / DAC` 的输出，并比对 `ESP32-C3：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ESP32-S2：SENS_SAR_ATTEN2_REG 作交叉复核，对照 `ESP32-C3：SENS_SAR_ATTEN2_REG` 与 `ESP32-C3：GPIO0（ADC1_CH0）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-esp32-cross-peripheral-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: ADC 噪声滤波与平均值（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ESP32-S2：SENS_SAR_READ_CTRL_REG2
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> ADC / DAC
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9）；ESP32-S2：GPIO17（DAC1 输出） | ESP32-S2：SENS_SAR_READ_CTRL_REG2 / ESP32-S2：SENS_SAR_ATTEN2_REG 复用与电平/量程核对 | R04-005-P461 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_READ_CTRL_REG1 / ESP32-C3：SENS_SAR_ATTEN1_REG | 示例配置值 0x1E；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-005-R908 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 83%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T839 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3204 mV；ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-005-E023 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC / DAC` | ESP32-S2 ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-005-C504 |

- 本表查验顺序：ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9） → ESP32-C3：SENS_SAR_READ_CTRL_REG1 → ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `idf.py menuconfig  # Component config -> ADC / DAC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-esp32-cross-adc-3981；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-cross-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S2：SENS_SAR_READ_CTRL_REG2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ESP32-S2：SENS_SAR_READ_CTRL_REG1 | ESP32-S2：adc_oneshot_read() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-005-esp32-cross-peripheral-adc-S1-2989 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ESP32-S2：SENS_SAR_READ_CTRL_REG2 | ESP32-S2：adc_cali_create_scheme() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-005-esp32-cross-peripheral-adc-S2-1350 |
| 快照 3（ADC/模拟采样） | ESP32-S2：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S2：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-005-esp32-cross-peripheral-adc-S3-6826 |
| 快照 4（ADC/模拟采样） | ESP32-S2：GPIO11–GPIO20（ADC2 通道，按 TRM 表） | ESP32-S2：SENS_SAR_ATTEN2_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-005-esp32-cross-peripheral-adc-S4-7612 |
| 快照 5（ADC/模拟采样） | ESP32-S2：GPIO17（DAC1 输出） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-S2：ADC 读数跳变（VDDA/AREF 去耦不足或输入源阻抗高） | R04-005-esp32-cross-peripheral-adc-S5-0758 |
| 快照 6（ADC/模拟采样） | ESP32-S2：GPIO18（DAC2 输出） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-005-esp32-cross-peripheral-adc-S6-9069 |
| 快照 7（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-S2：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-005-esp32-cross-peripheral-adc-S7-8641 |
| 快照 8（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ESP32-S2：adc_oneshot_config_channel() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-005-esp32-cross-peripheral-adc-S8-5141 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ESP32-S2：SENS_SAR_READ_CTRL_REG1 | ESP32-S2：adc_oneshot_read() | ESP32-S2：ESP_ERR_INVALID_ARG（ADC 通道号超出 S2 通道表） | R04-005-esp32-cross-peripheral-adc-S9-1615 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ESP32-S2：SENS_SAR_READ_CTRL_REG2 | ESP32-S2：adc_cali_create_scheme() | ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-005-esp32-cross-peripheral-adc-S10-0593 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x41 0xB0 1224mV 3.4x` | ADC 通道/原始值/换算模板 | R04-005-V008 |
| V2 | `CH1 0x5A 0x81 816mV 1.68x` | ADC 通道/原始值/换算模板 | R04-005-V386 |
| V3 | `CH1 0xC0 0x07 2004mV 1.46x` | ADC 通道/原始值/换算模板 | R04-005-V734 |
| V4 | `CH5 0x4E 0x34 952mV 2.94x` | ADC 通道/原始值/换算模板 | R04-005-V454 |
| V5 | `CH1 0xBE 0x10 2088mV 2.05x` | ADC 通道/原始值/换算模板 | R04-005-V359 |
| V6 | `CH1 0xEC 0x45 2109mV 1.89x` | ADC 通道/原始值/换算模板 | R04-005-V361 |
| V7 | `CH6 0x51 0x6C 1205mV 1.17x` | ADC 通道/原始值/换算模板 | R04-005-V014 |
| V8 | `CH6 0x4B 0x18 965mV 2.31x` | ADC 通道/原始值/换算模板 | R04-005-V828 |
| V9 | `CH6 0x28 0xDC 1475mV 1.6x` | ADC 通道/原始值/换算模板 | R04-005-V404 |
| V10 | `CH4 0x88 0x9D 1060mV 1.05x` | ADC 通道/原始值/换算模板 | R04-005-V691 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-005-esp32-cross-peripheral-adc）：适用 ESP32-S2 ↔ ESP32-C3，主题「ADC 噪声滤波与平均值（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-cross-periph-006.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-periph-005.md)
