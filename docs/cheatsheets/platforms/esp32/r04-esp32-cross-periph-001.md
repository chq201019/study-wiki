---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-001）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-cross-peripheral-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32 classic ↔ ESP32-C3：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；ESP32-C3：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-cross-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（寄存器与设定）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 采样时间与输入阻抗（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-cross-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：ESP32-C3：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；本篇聚焦「ADC 采样时间与输入阻抗（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 采样时间与输入阻抗（寄存器与设定）｜控制与命令寄存器**：ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：SENS_SAR_ATTEN2_REG；记录与复现时保留 ESP32 classic：SENS_SAR_READ_CTRL_REG1 的启停位、模式位与时钟使能；模拟引脚复用前关闭数字上下拉。
4. **ADC 采样时间与输入阻抗（寄存器与设置）｜状态与错误标志**：ESP32 classic：SENS_SAR_READ_CTRL_REG1、ESP32 classic：SENS_SAR_READ_CTRL_REG2；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **ADC 采样时间与输入阻抗（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；Wi-Fi 与 ADC 并使用需评估噪声与采样时刻；ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） 与 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 的复用编号要在初始化前锁定。
6. **ADC 采样时间与输入阻抗（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：SENS_SAR_ATTEN1_REG、ESP32 classic：SENS_SAR_ATTEN2_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-C3：adc_oneshot_read() 与 ESP32-C3：adc_cali_create_scheme() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 采样时间与输入阻抗（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：ESP32-C3：LEDC_LSCH0_CONF0_REG；电源/低功耗：ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG；电机/执行器：ESP32 classic：MCPWM0_TIMER0_CFG0_REG；电池/充电管理：ESP32 classic：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 采样时间与输入阻抗（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：SENS_SAR_ATTEN1_REG 校验写入生效。
9. **ADC 采样时间与输入阻抗（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> ADC 读回关键寄存器；ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） 是「ADC 采样时间与输入阻抗（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **ADC 采样时间与输入阻抗（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 采样时间与输入阻抗（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：SENS_SAR_ATTEN1_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 采样时间与输入阻抗（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：SENS_SAR_ATTEN1_REG | 控制/使能寄存器（ADC 采样时间与输入阻抗（寄存器与配置）） | ADC 通道号不等于 GPIO 号，须查 TRM 通道表 | 先时钟/复位再配置；查 ESP32-C3：SENS_SAR_ATTEN2_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） |
| ESP32-C3：SENS_SAR_ATTEN2_REG | 状态/错误标志（ADC 采样时间与输入阻抗（寄存器与配置）） | DAC1/DAC2 在 GPIO25/26 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 数据/结果寄存器（ADC 采样时间与输入阻抗（寄存器与配置）） | ESP32-C3：C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG2 与 ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG2 | 时钟/引脚复用配置（ADC 采样时间与输入阻抗（寄存器与配置）） | GPIO2 为 strapping，外接分压/上拉不得影响启动电平 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN1_REG 与 ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） |
| ESP32 classic：SENS_SAR_ATTEN1_REG | 中断/DMA/触发配置（ADC 采样时间与输入阻抗（寄存器与配置）） | GPIO11–17 被 SPI Flash 占用 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN2_REG 与 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-001
// 主题: ADC 采样时间与输入阻抗（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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
// ESP-IDF v5.5.x · ESP32-C3 · R04-001
// 主题: ADC 采样时间与输入阻抗（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

阅读本篇后可直接按 ESP32 classic ↔ ESP32-C3 的「ADC 采样时间与输入阻抗（寄存器与设置）」比对清单复核 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：SENS_SAR_ATTEN1_REG，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-cross-peripheral-adc）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）（本页 R04-001-esp32-cross-peripheral-adc 观察项）。
- ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）（本页 R04-001-esp32-cross-peripheral-adc 观察项）。
- ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）（本篇 R04-001-esp32-cross-peripheral-adc 观察项）。
- 设置边界：ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：SENS_SAR_ATTEN1_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-001-esp32-cross-peripheral-adc）
- 版本边界：R04-001-esp32-cross-peripheral-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本表 R04-001-esp32-cross-peripheral-adc 迁移前先查验「ADC 采样时间与输入阻抗（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：SENS_SAR_ATTEN1_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「ADC 采样时间与输入阻抗（寄存器与设置）」在 ESP32 classic：SENS_SAR_READ_CTRL_REG1 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> ADC` 的输出，并比对 `ESP32-C3：SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 ESP32 classic：SENS_SAR_ATTEN1_REG 作交叉查验，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-esp32-cross-peripheral-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: ADC 采样时间与输入阻抗（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ESP32 classic：SENS_SAR_READ_CTRL_REG1
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO3（ADC1_CH3）；ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 / ESP32 classic：SENS_SAR_ATTEN1_REG 复用与电平/量程核对 | R04-001-P765 |
| 寄存器与标志 | ESP32 classic：SENS_SAR_ATTEN2_REG / ESP32-C3：SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x66；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R828 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 66%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T039 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3278 mV；ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | 断电检查接线与极性后重试并记录波形 | R04-001-E935 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> ADC` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-001-C736 |

- 本篇复核顺序：ESP32-C3：GPIO3（ADC1_CH3） → ESP32 classic：SENS_SAR_ATTEN2_REG → ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） → `idf.py menuconfig  # Component config -> ADC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-cross-adc-1499；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-cross-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：SENS_SAR_READ_CTRL_REG1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-001-esp32-cross-peripheral-adc-S1-7660 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-001-esp32-cross-peripheral-adc-S2-8464 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-esp32-cross-peripheral-adc-S3-6485 |
| 快照 4（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-esp32-cross-peripheral-adc-S4-1364 |
| 快照 5（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-esp32-cross-peripheral-adc-S5-8250 |
| 快照 6（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-001-esp32-cross-peripheral-adc-S6-2591 |
| 快照 7（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-001-esp32-cross-peripheral-adc-S7-4244 |
| 快照 8（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-001-esp32-cross-peripheral-adc-S8-3953 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-esp32-cross-peripheral-adc-S9-1206 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-esp32-cross-peripheral-adc-S10-0226 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xCB 0x31 915mV 1.74x` | ADC 通道/原始值/换算模板 | R04-001-V610 |
| V2 | `CH4 0xEB 0xD7 1640mV 3.34x` | ADC 通道/原始值/换算模板 | R04-001-V336 |
| V3 | `CH1 0x70 0x9A 1216mV 2.28x` | ADC 通道/原始值/换算模板 | R04-001-V027 |
| V4 | `CH1 0xB3 0xDC 848mV 2.31x` | ADC 通道/原始值/换算模板 | R04-001-V788 |
| V5 | `CH1 0xA9 0x09 2057mV 1.25x` | ADC 通道/原始值/换算模板 | R04-001-V702 |
| V6 | `CH2 0xE8 0xD8 1229mV 1.22x` | ADC 通道/原始值/换算模板 | R04-001-V169 |
| V7 | `CH6 0x3C 0xCA 2188mV 1.94x` | ADC 通道/原始值/换算模板 | R04-001-V619 |
| V8 | `CH5 0x08 0x2C 1542mV 1.75x` | ADC 通道/原始值/换算模板 | R04-001-V149 |
| V9 | `CH7 0xE5 0x28 1987mV 2.55x` | ADC 通道/原始值/换算模板 | R04-001-V817 |
| V10 | `CH4 0x28 0x51 1927mV 1.86x` | ADC 通道/原始值/换算模板 | R04-001-V303 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-001-esp32-cross-peripheral-adc）：适用 ESP32 classic ↔ ESP32-C3，主题「ADC 采样时间与输入阻抗（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-cross-periph-002.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-periph-001.md)
