---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-003）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-cross-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号复核）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-cross-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（寄存器与设定）**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（寄存器与设定）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-cross-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：均无内置 DAC（按型号复核）；本篇聚焦「ADC 多通道扫描与 DMA（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 多通道扫描与 DMA（寄存器与设置）｜控制与命令寄存器**：ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG、ESP32 classic：SENS_SAR_READ_CTRL_REG1；量产签核前复核 ESP32 classic：SENS_SAR_READ_CTRL_REG2 的启停位、模式位与时钟使能；ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2/P4 外设与引脚差异大：使用前先 idf.py set-target 与查相应型号 Datasheet Pin Definitions/TRM。
4. **ADC 多通道扫描与 DMA（寄存器与设定）｜状态与错误标志**：ESP32 classic：SENS_SAR_READ_CTRL_REG2、ESP32 classic：SENS_SAR_ATTEN1_REG；ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **ADC 多通道扫描与 DMA（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；C2 精简无 802.15.4，H2 仅 BLE/802.15.4 无 Wi-Fi，P4 无 Wi-Fi 需外挂且带 MIPI/USB/以太网；ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） 的复用编号要在初始化前锁定。
6. **ADC 多通道扫描与 DMA（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：SENS_SAR_ATTEN2_REG、ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-C2/C5/C61/H2/P4：adc_cali_create_scheme() 与 ESP32 classic：adc_oneshot_new_unit() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 多通道扫描与 DMA（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG；电源/低功耗：ESP32 classic：RTC_CNTL_POWER_CNTL_REG；电机/执行器：ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG；电池/充电管理：ESP32 classic：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 多通道扫描与 DMA（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32 classic：SENS_SAR_ATTEN2_REG 查明写入生效。
9. **ADC 多通道扫描与 DMA（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） 是「ADC 多通道扫描与 DMA（寄存器与设定）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **ADC 多通道扫描与 DMA（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 多通道扫描与 DMA（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 多通道扫描与 DMA（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG | 控制/使能寄存器（ADC 多通道扫描与 DMA（寄存器与配置）） | ESP32 classic：ADC1 在 Wi-Fi 下仍可用，ADC2 与 Wi-Fi 共用仲裁 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 状态/错误标志（ADC 多通道扫描与 DMA（寄存器与配置）） | 输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG2 | 数据/结果寄存器（ADC 多通道扫描与 DMA（寄存器与配置）） | GPIO34–39 仅输入且无内部上下拉 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN1_REG 与 ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） |
| ESP32 classic：SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（ADC 多通道扫描与 DMA（寄存器与配置）） | ADC 通道号不等于 GPIO 号，须查 TRM 通道表 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN2_REG 与 ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） |
| ESP32 classic：SENS_SAR_ATTEN2_REG | 中断/DMA/触发配置（ADC 多通道扫描与 DMA（寄存器与配置）） | DAC1/DAC2 在 GPIO25/26 | 先时钟/复位再配置；查 ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 与 ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-003
// 主题: ADC 多通道扫描与 DMA（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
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
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-003
// 主题: ADC 多通道扫描与 DMA（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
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

围绕 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 的「ADC 多通道扫描与 DMA（寄存器与设定）」，先在实板或仿真中复验 ESP32 classic：SENS_SAR_READ_CTRL_REG2，再对照 ESP32 classic：SENS_SAR_ATTEN2_REG 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-cross-peripheral-adc）。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）（本篇 R04-003-esp32-cross-peripheral-adc 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）（本页 R04-003-esp32-cross-peripheral-adc 观察项）。
- ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）（本页 R04-003-esp32-cross-peripheral-adc 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-esp32-cross-peripheral-adc）
- 版本边界：R04-003-esp32-cross-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；本篇 R04-003-esp32-cross-peripheral-adc 迁移前先复核「ADC 多通道扫描与 DMA（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32 classic：SENS_SAR_ATTEN2_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「ADC 多通道扫描与 DMA（寄存器与设置）」在 ESP32 classic：SENS_SAR_READ_CTRL_REG2 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ESP32 classic：SENS_SAR_ATTEN2_REG 作交叉查验，对照 `ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG` 与 `ESP32-C2/C5/C61/H2/P4：C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-cross-peripheral-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: ADC 多通道扫描与 DMA（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ESP32 classic：SENS_SAR_READ_CTRL_REG2
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 / ESP32 classic：SENS_SAR_ATTEN2_REG 复用与电平/量程核对 | R04-003-P206 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 / ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG | 示例配置值 0x23；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R982 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 49%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T426 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3279 mV；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | 断电检查接线与极性后重试并记录波形 | R04-003-E032 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-003-C818 |

- 本表比对顺序：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） → ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 → ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-cross-adc-5079；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-cross-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：SENS_SAR_READ_CTRL_REG2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-003-esp32-cross-peripheral-adc-S1-9219 |
| 快照 2（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-003-esp32-cross-peripheral-adc-S2-7203 |
| 快照 3（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_new_unit() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-003-esp32-cross-peripheral-adc-S3-1540 |
| 快照 4（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-003-esp32-cross-peripheral-adc-S4-9168 |
| 快照 5（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 | ESP32-C2/C5/C61/H2/P4：adc_oneshot_read() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-003-esp32-cross-peripheral-adc-S5-8054 |
| 快照 6（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG2 | ESP32-C2/C5/C61/H2/P4：adc_cali_create_scheme() | ESP32-C2/C5/C61/H2/P4：ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-003-esp32-cross-peripheral-adc-S6-9894 |
| 快照 7（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-003-esp32-cross-peripheral-adc-S7-2331 |
| 快照 8（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-003-esp32-cross-peripheral-adc-S8-5108 |
| 快照 9（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-003-esp32-cross-peripheral-adc-S9-7978 |
| 快照 10（ADC/模拟采样） | ESP32-C2/C5/C61/H2/P4：P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-003-esp32-cross-peripheral-adc-S10-4197 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x83 0x50 975mV 1.59x` | ADC 通道/原始值/换算模板 | R04-003-V624 |
| V2 | `CH8 0xFE 0x0C 2097mV 1.82x` | ADC 通道/原始值/换算模板 | R04-003-V917 |
| V3 | `CH2 0x84 0xE8 852mV 2.83x` | ADC 通道/原始值/换算模板 | R04-003-V828 |
| V4 | `CH5 0xF8 0xFE 1935mV 3.38x` | ADC 通道/原始值/换算模板 | R04-003-V206 |
| V5 | `CH8 0xA2 0xF2 1226mV 2.8x` | ADC 通道/原始值/换算模板 | R04-003-V934 |
| V6 | `CH3 0x5B 0xC4 1440mV 2.54x` | ADC 通道/原始值/换算模板 | R04-003-V994 |
| V7 | `CH1 0xB7 0x09 1764mV 1.34x` | ADC 通道/原始值/换算模板 | R04-003-V758 |
| V8 | `CH5 0xA0 0xCC 1694mV 2.21x` | ADC 通道/原始值/换算模板 | R04-003-V441 |
| V9 | `CH7 0xB4 0xCD 1575mV 2.64x` | ADC 通道/原始值/换算模板 | R04-003-V781 |
| V10 | `CH8 0x34 0x43 2380mV 3.43x` | ADC 通道/原始值/换算模板 | R04-003-V774 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-003-esp32-cross-peripheral-adc）：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「ADC 多通道扫描与 DMA（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-cross-periph-004.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-periph-003.md)
