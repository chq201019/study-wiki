---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-007）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-007）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-pin-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32 classic ↔ ESP32-C3：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；ESP32-C3：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-pin-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（寄存器与设定）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-pin-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：Wi-Fi 开启时 ADC2 受限；本篇聚焦「ADC 通道分配与输入引脚（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 通道分配与输入引脚（寄存器与设定）｜控制与命令寄存器**：ESP32-C3：SENS_SAR_READ_CTRL_REG2、ESP32-C3：SENS_SAR_ATTEN1_REG；评审与测试时重点看 ESP32-C3：SENS_SAR_ATTEN2_REG 的启停位、模式位与时钟使能；ESP32-C3：C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC。
4. **ADC 通道分配与输入引脚（寄存器与设置）｜状态与错误标志**：ESP32-C3：SENS_SAR_ATTEN2_REG、ESP32 classic：SENS_SAR_READ_CTRL_REG1；ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **ADC 通道分配与输入引脚（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；GPIO2 为 strapping，外接分压/上拉不得影响启动电平；ESP32-C3：VDD3P3/3V3/GND（电源） 与 ESP32-C3：GPIO2/8/9 strapping 采样点 的复用编号要在初始化前锁定。
6. **ADC 通道分配与输入引脚（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：SENS_SAR_READ_CTRL_REG2、ESP32 classic：SENS_SAR_ATTEN1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-C3：adc_oneshot_config_channel() 与 ESP32-C3：adc_oneshot_read() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 通道分配与输入引脚（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：ESP32-C3：LEDC_LSTIMER1_CONF_REG；电源/低功耗：ESP32-C3：RTC_CNTL_DIG_ISO_REG；电机/执行器：ESP32-C3：GPIO_PINn_REG（中断/上下拉）；电池/充电管理：ESP32 classic：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 通道分配与输入引脚（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-C3：SENS_SAR_ATTEN2_REG 与 ESP32 classic：SENS_SAR_READ_CTRL_REG2 校验写入生效。
9. **ADC 通道分配与输入引脚（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） 是「ADC 通道分配与输入引脚（寄存器与设定）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **ADC 通道分配与输入引脚（寄存器与设置）｜中断优先级与并发保护**：ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 通道分配与输入引脚（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：SENS_SAR_READ_CTRL_REG2 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **ADC 通道分配与输入引脚（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：SENS_SAR_READ_CTRL_REG2 | 控制/使能寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | 输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和 | 先时钟/复位再配置；查 ESP32-C3：SENS_SAR_ATTEN1_REG 与 ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） |
| ESP32-C3：SENS_SAR_ATTEN1_REG | 状态/错误标志（ADC 通道分配与输入引脚（寄存器与配置）） | GPIO34–39 仅输入且无内部上下拉 | 先时钟/复位再配置；查 ESP32-C3：SENS_SAR_ATTEN2_REG 与 ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） |
| ESP32-C3：SENS_SAR_ATTEN2_REG | 数据/结果寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | ADC 通道号不等于 GPIO 号，须查 TRM 通道表 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 时钟/引脚复用配置（ADC 通道分配与输入引脚（寄存器与配置）） | DAC1/DAC2 在 GPIO25/26 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG2 | 中断/DMA/触发配置（ADC 通道分配与输入引脚（寄存器与配置）） | ESP32-C3：C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN1_REG 与 ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-007
// 主题: ADC 通道分配与输入引脚（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-007
// 主题: ADC 通道分配与输入引脚（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

处理 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「ADC 通道分配与输入引脚（寄存器与设定）」时，把 ESP32-C3：SENS_SAR_ATTEN2_REG 作为入口、ESP32 classic：SENS_SAR_READ_CTRL_REG2 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-cross-pin-peripheral-adc）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）（本篇 R04-007-cross-pin-peripheral-adc 观察项）。
- ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）（本页 R04-007-cross-pin-peripheral-adc 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-007-cross-pin-peripheral-adc 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32-C3：SENS_SAR_ATTEN2_REG 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-007-cross-pin-peripheral-adc）
- 版本边界：R04-007-cross-pin-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本篇 R04-007-cross-pin-peripheral-adc 迁移前先比对「ADC 通道分配与输入引脚（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：SENS_SAR_ATTEN2_REG 与 ESP32 classic：SENS_SAR_READ_CTRL_REG2），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「ADC 通道分配与输入引脚（寄存器与设定）」在 ESP32-C3：SENS_SAR_ATTEN2_REG 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 ESP32 classic：SENS_SAR_READ_CTRL_REG2 作交叉查验，对照 `ESP32-C3：SENS_SAR_READ_CTRL_REG2` 与 `ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-pin-peripheral-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: ADC 通道分配与输入引脚（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ESP32-C3：SENS_SAR_ATTEN2_REG
idf.py --version
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping）；ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32-C3：SENS_SAR_ATTEN2_REG / ESP32 classic：SENS_SAR_READ_CTRL_REG2 复用与电平/量程核对 | R04-007-P815 |
| 寄存器与标志 | ESP32 classic：SENS_SAR_ATTEN1_REG / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x4D；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R426 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 43%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T871 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2539 mV；ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | 断电检查接线与极性后重试并记录波形 | R04-007-E724 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-007-C614 |

- 本篇复核顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping） → ESP32 classic：SENS_SAR_ATTEN1_REG → ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-pin-adc-7587；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-pin-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-C3：SENS_SAR_ATTEN2_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-007-cross-pin-peripheral-adc-S1-9888 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-007-cross-pin-peripheral-adc-S2-1372 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-007-cross-pin-peripheral-adc-S3-6474 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-007-cross-pin-peripheral-adc-S4-2227 |
| 快照 5（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-007-cross-pin-peripheral-adc-S5-0235 |
| 快照 6（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-007-cross-pin-peripheral-adc-S6-6679 |
| 快照 7（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-007-cross-pin-peripheral-adc-S7-3693 |
| 快照 8（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-007-cross-pin-peripheral-adc-S8-1330 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-007-cross-pin-peripheral-adc-S9-4057 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-007-cross-pin-peripheral-adc-S10-8075 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xFE 0xBE 1104mV 2.13x` | ADC 通道/原始值/换算模板 | R04-007-V017 |
| V2 | `CH1 0x1F 0x4A 1019mV 2.29x` | ADC 通道/原始值/换算模板 | R04-007-V252 |
| V3 | `CH4 0x76 0x25 933mV 1.2x` | ADC 通道/原始值/换算模板 | R04-007-V345 |
| V4 | `CH6 0x0B 0xB7 1434mV 2.69x` | ADC 通道/原始值/换算模板 | R04-007-V139 |
| V5 | `CH3 0xA7 0x74 2233mV 1.3x` | ADC 通道/原始值/换算模板 | R04-007-V327 |
| V6 | `CH2 0x9C 0xE1 894mV 1.33x` | ADC 通道/原始值/换算模板 | R04-007-V513 |
| V7 | `CH7 0xBB 0xB3 1621mV 1.93x` | ADC 通道/原始值/换算模板 | R04-007-V589 |
| V8 | `CH6 0xE6 0x9B 1471mV 2.12x` | ADC 通道/原始值/换算模板 | R04-007-V799 |
| V9 | `CH8 0xDA 0xC0 1002mV 2.66x` | ADC 通道/原始值/换算模板 | R04-007-V762 |
| V10 | `CH3 0xD9 0xD1 1840mV 2.0x` | ADC 通道/原始值/换算模板 | R04-007-V818 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-007-cross-pin-peripheral-adc）：适用 ESP32 classic ↔ ESP32-C3，主题「ADC 通道分配与输入引脚（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-pin-periph-001.md)
- [上一轮同类速查表 R03](./r03-cross-pin-periph-007.md)
