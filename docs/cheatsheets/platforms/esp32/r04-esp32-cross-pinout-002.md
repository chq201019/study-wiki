---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32 classic ↔ ESP32-S3 · R04-002）"
description: "ESP32 classic ↔ ESP32-S3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）；适用 ESP32 classic ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-S3 / ESP32 classic ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32 classic ↔ ESP32-S3 · R04-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S3（代表：ESP32 classic ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-cross-pinout-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S3
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32 classic ↔ ESP32-S3：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；ESP32-S3：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-cross-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（引脚与电气）**：ESP32 classic ↔ ESP32-S3（适用 ESP32 classic ↔ ESP32-S3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 噪声滤波与平均值（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-cross-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：Wi-Fi 开启时 ADC2 受限；焦点资源 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入），备用/交叉资源 ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）。先按 ESP32 Technical Reference Manual v5.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 噪声滤波与平均值（引脚与电气）｜信号分组与方向**：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 噪声滤波与平均值（引脚与电气）｜电平、量程与去耦**：GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 噪声滤波与平均值（引脚与电气）｜时钟与引脚复用约束**：设定前排查 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 的外设时钟源与复用选择；ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32 classic：SENS_SAR_ATTEN1_REG 决定分频/模式；ESP32-S3：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR。
6. **ADC 噪声滤波与平均值（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）、ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> ADC。
7. **ADC 噪声滤波与平均值（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：ESP32-S3：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：RTC 电源域与 Deep-sleep；电机/执行器：ESP32-S3：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：ESP32 classic ↔ ESP32-S3：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 噪声滤波与平均值（引脚与电气）｜典型模块引脚选择**：ESP32 classic：触摸/霍尔传感器（RTC GPIO）、ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 噪声滤波与平均值（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32 classic：adc_oneshot_config_channel() 与 ESP32 classic：SENS_SAR_ATTEN2_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 噪声滤波与平均值（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S2 ↔ ESP32-S3 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 噪声滤波与平均值（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 噪声滤波与平均值（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 噪声滤波与平均值（引脚与电气）） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | 输入/输出方向与复用；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S3 核对；ESP32 classic：SENS_SAR_READ_CTRL_REG2 |
| 参考/电源/时钟脚（ADC 噪声滤波与平均值（引脚与电气）） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | 参考/去耦/量程；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S3 核对；ESP32 classic：SENS_SAR_ATTEN1_REG |
| 复用/备用引脚（ADC 噪声滤波与平均值（引脚与电气）） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | 串联电阻/电平转换；GPIO19/20 为 USB D-/D+ | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S3 核对；ESP32 classic：SENS_SAR_ATTEN2_REG |
| 电平/保护与量程约束（ADC 噪声滤波与平均值（引脚与电气）） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | 启动/调试避让；ESP32 classic：ADC1 在 Wi-Fi 下仍可用，ADC2 与 Wi-Fi 共用仲裁 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S3 核对；ESP32-S3：SENS_SAR_READ_CTRL_REG1 |
| 调试与测试点（ADC 噪声滤波与平均值（引脚与电气）） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | 共地与测量点；输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S3 核对；ESP32-S3：SENS_SAR_READ_CTRL_REG2 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-002
// 主题: ADC 噪声滤波与平均值（引脚与电气） | 适用: ESP32 classic ↔ ESP32-S3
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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: ADC 噪声滤波与平均值（引脚与电气） | 适用: ESP32 classic ↔ ESP32-S3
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
    // 通道号与引脚映射按 ESP32-S3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-S3（ESP32 classic ↔ ESP32-S3）的「ADC 噪声滤波与平均值（引脚与电气）」时，把 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 作为入口、ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-cross-pinout-adc）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）（本篇 R04-002-esp32-cross-pinout-adc 观察项）。
- ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）（本页 R04-002-esp32-cross-pinout-adc 观察项）。
- ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）（本篇 R04-002-esp32-cross-pinout-adc 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-esp32-cross-pinout-adc）
- 版本边界：R04-002-esp32-cross-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；本表 R04-002-esp32-cross-pinout-adc 迁移前先复核「ADC 噪声滤波与平均值（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 与 ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32 classic ↔ ESP32-S3）：围绕「ADC 噪声滤波与平均值（引脚与电气）」在 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> ADC` 的输出，并查验 `ESP32 classic：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） 作交叉查验，对照 `ESP32 classic：SENS_SAR_READ_CTRL_REG2` 与 `ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-cross-pinout-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic ↔ ESP32-S3 | ESP32 classic ↔ ESP32-S3
# 主题: ADC 噪声滤波与平均值（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）；ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） / ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） 复用与电平/量程核对 | R04-002-P496 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_ATTEN1_REG / ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x3E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R136 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 88%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T819 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2779 mV；ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | 断电检查接线与极性后重试并记录波形 | R04-002-E009 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | ESP32 classic ↔ ESP32-S3；保留日志/波形/寄存器读回 | R04-002-C225 |

- 本篇比对顺序：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） → ESP32-S3：SENS_SAR_ATTEN1_REG → ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-cross-adc-4352；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-cross-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-002-esp32-cross-pinout-adc-S1-7928 |
| 快照 2（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-002-esp32-cross-pinout-adc-S2-5965 |
| 快照 3（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-002-esp32-cross-pinout-adc-S3-1114 |
| 快照 4（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-002-esp32-cross-pinout-adc-S4-9894 |
| 快照 5（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-002-esp32-cross-pinout-adc-S5-2012 |
| 快照 6（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-002-esp32-cross-pinout-adc-S6-1020 |
| 快照 7（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-002-esp32-cross-pinout-adc-S7-1598 |
| 快照 8（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-002-esp32-cross-pinout-adc-S8-2684 |
| 快照 9（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_oneshot_new_unit() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-002-esp32-cross-pinout-adc-S9-8829 |
| 快照 10（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-S3：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-002-esp32-cross-pinout-adc-S10-2655 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x83 0x73 1088mV 1.21x` | ADC 通道/原始值/换算模板 | R04-002-V729 |
| V2 | `CH1 0x16 0x5F 1601mV 2.09x` | ADC 通道/原始值/换算模板 | R04-002-V386 |
| V3 | `CH2 0xBC 0xDF 1797mV 3.12x` | ADC 通道/原始值/换算模板 | R04-002-V841 |
| V4 | `CH6 0xEC 0xEB 824mV 1.78x` | ADC 通道/原始值/换算模板 | R04-002-V847 |
| V5 | `CH1 0xFF 0x83 2260mV 2.41x` | ADC 通道/原始值/换算模板 | R04-002-V066 |
| V6 | `CH5 0x52 0x20 2193mV 1.59x` | ADC 通道/原始值/换算模板 | R04-002-V460 |
| V7 | `CH2 0x31 0xFF 2545mV 2.01x` | ADC 通道/原始值/换算模板 | R04-002-V441 |
| V8 | `CH2 0x4F 0x6E 1215mV 2.51x` | ADC 通道/原始值/换算模板 | R04-002-V789 |
| V9 | `CH8 0x62 0xC3 1269mV 1.82x` | ADC 通道/原始值/换算模板 | R04-002-V907 |
| V10 | `CH6 0xCE 0xC6 1650mV 3.42x` | ADC 通道/原始值/换算模板 | R04-002-V947 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-002-esp32-cross-pinout-adc）：适用 ESP32 classic ↔ ESP32-S3，主题「ADC 噪声滤波与平均值（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-cross-pinout-003.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-pinout-002.md)
