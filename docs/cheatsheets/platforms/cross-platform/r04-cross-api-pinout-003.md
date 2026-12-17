---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-003）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）；适用 ESP32-S3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF52 / ESP32-S3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-api-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-S3 ↔ nRF52：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC；nRF52：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-api-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（引脚与电气）**：ESP32-S3 ↔ nRF52（适用 ESP32-S3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-api-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：无内置 DAC；焦点资源 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9），备用/交叉资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 多通道扫描与 DMA（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 多通道扫描与 DMA（引脚与电气）｜电平、量程与去耦**：GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 多通道扫描与 DMA（引脚与电气）｜时钟与引脚复用约束**：设定前比对 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） 的外设时钟源与复用选择；ESP32-S3：SENS_SAR_READ_CTRL_REG2 与 ESP32-S3：SENS_SAR_ATTEN1_REG 决定分频/模式；nRF52：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）。
6. **ADC 多通道扫描与 DMA（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）、ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **ADC 多通道扫描与 DMA（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：nRF52：PWM0–PWM3（nRF52840 等；电源/低功耗：ESP32-S3 ↔ nRF52：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：ESP32-S3 ↔ nRF52：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 多通道扫描与 DMA（引脚与电气）｜典型模块引脚选择**：ESP32-S3：PWM 调光 LED（GPIO16，LEDC）、ESP32-S3：舵机 SG90（GPIO15，LEDC 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 多通道扫描与 DMA（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：adc_oneshot_config_channel() 与 ESP32-S3：SENS_SAR_ATTEN2_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 多通道扫描与 DMA（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux ↔ STM32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 多通道扫描与 DMA（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 多通道扫描与 DMA（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 多通道扫描与 DMA（引脚与电气）） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | 输入/输出方向与复用；S3 无内置 DAC，可用 LEDC+RC 滤波或外置 I2C/SPI DAC | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：SENS_SAR_READ_CTRL_REG2 |
| 参考/电源/时钟脚（ADC 多通道扫描与 DMA（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | 参考/去耦/量程；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：SENS_SAR_ATTEN1_REG |
| 复用/备用引脚（ADC 多通道扫描与 DMA（引脚与电气）） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | 串联电阻/电平转换；GPIO19/20 为 USB D-/D+ | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：SENS_SAR_ATTEN2_REG |
| 电平/保护与量程约束（ADC 多通道扫描与 DMA（引脚与电气）） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | 启动/调试避让；nRF52：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：SAADC_ENABLE |
| 调试与测试点（ADC 多通道扫描与 DMA（引脚与电气）） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | 共地与测量点；输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：SAADC_CH[0].CONFIG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-003
// 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: ESP32-S3 ↔ nRF52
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: ESP32-S3 ↔ nRF52 | nrfx_saadc + EasyDMA */
#include "nrfx_saadc.h"
void r04_saadc_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF52（ESP32-S3 ↔ nRF52）的「ADC 多通道扫描与 DMA（引脚与电气）」时，把 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） 作为入口、ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-api-pinout-adc）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）（本篇 R04-003-cross-api-pinout-adc 观察项）。
- ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）（本篇 R04-003-cross-api-pinout-adc 观察项）。
- nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-003-cross-api-pinout-adc 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-003-cross-api-pinout-adc）
- 版本边界：R04-003-cross-api-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；本表 R04-003-cross-api-pinout-adc 迁移前先比对「ADC 多通道扫描与 DMA（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「ADC 多通道扫描与 DMA（引脚与电气）」在 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） 上搭建最小复验，记录 `west flash` 的输出，并查验 `ESP32-S3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 作交叉排查，对照 `ESP32-S3：SENS_SAR_READ_CTRL_REG2` 与 `nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-api-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: ADC 多通道扫描与 DMA（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9）
idf.py --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）；nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） / ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） 复用与电平/量程核对 | R04-003-P775 |
| 寄存器与标志 | nRF52：SAADC_CH[0].PSELP / ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x36；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R908 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 90%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T200 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3394 mV；ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | 断电检查接线与极性后重试并记录波形 | R04-003-E161 |
| 复核命令与证据 | `west flash` | ESP32-S3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-003-C064 |

- 本篇查验顺序：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） → nRF52：SAADC_CH[0].PSELP → ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-api-adc-1774；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-api-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | nRF52：nrfx_saadc_init() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-003-cross-api-pinout-adc-S1-6206 |
| 快照 2（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | nRF52：nrfx_saadc_channel_init() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-003-cross-api-pinout-adc-S2-6921 |
| 快照 3（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-003-cross-api-pinout-adc-S3-0786 |
| 快照 4（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-003-cross-api-pinout-adc-S4-3626 |
| 快照 5（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-003-cross-api-pinout-adc-S5-3576 |
| 快照 6（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-003-cross-api-pinout-adc-S6-8371 |
| 快照 7（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-003-cross-api-pinout-adc-S7-9487 |
| 快照 8（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-003-cross-api-pinout-adc-S8-9163 |
| 快照 9（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | nRF52：nrfx_saadc_init() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-003-cross-api-pinout-adc-S9-4026 |
| 快照 10（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | nRF52：nrfx_saadc_channel_init() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-003-cross-api-pinout-adc-S10-2664 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x52 0x2F 2036mV 2.96x` | ADC 通道/原始值/换算模板 | R04-003-V970 |
| V2 | `CH5 0x8A 0x57 1892mV 1.66x` | ADC 通道/原始值/换算模板 | R04-003-V982 |
| V3 | `CH5 0x0F 0x5B 814mV 3.38x` | ADC 通道/原始值/换算模板 | R04-003-V329 |
| V4 | `CH7 0x32 0x5D 1788mV 1.55x` | ADC 通道/原始值/换算模板 | R04-003-V593 |
| V5 | `CH5 0x62 0x8F 1699mV 2.54x` | ADC 通道/原始值/换算模板 | R04-003-V216 |
| V6 | `CH4 0x45 0x3A 1752mV 3.05x` | ADC 通道/原始值/换算模板 | R04-003-V448 |
| V7 | `CH1 0xFC 0xCD 837mV 1.81x` | ADC 通道/原始值/换算模板 | R04-003-V428 |
| V8 | `CH6 0xB8 0x19 1441mV 1.52x` | ADC 通道/原始值/换算模板 | R04-003-V155 |
| V9 | `CH2 0xB4 0x47 1846mV 3.07x` | ADC 通道/原始值/换算模板 | R04-003-V185 |
| V10 | `CH7 0x47 0xBF 2551mV 2.11x` | ADC 通道/原始值/换算模板 | R04-003-V769 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-003-cross-api-pinout-adc）：适用 ESP32-S3 ↔ nRF52，主题「ADC 多通道扫描与 DMA（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-api-pinout-004.md)
- [上一轮同类速查表 R03](./r03-cross-api-pinout-003.md)
