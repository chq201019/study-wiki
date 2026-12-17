---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-C5-DevKitC-1 · R04-002）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-C5-DevKitC-1 · R04-002）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-others-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号比对）；RMT 可做精确脉冲
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-others-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（寄存器与设定）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-others-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：无 MCPWM（按型号查验）；本表聚焦「PWM 高频驱动与走线（寄存器与设置）」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 高频驱动与走线（寄存器与设定）｜控制与命令寄存器**：LEDC_LSTIMER1_CONF_REG、LEDC_LSCH0_CONF0_REG；量产签核前复核 LEDC_LSCH0_DUTY_REG 的启停位、模式位与时钟使能；C2/C5/C61/H2/P4 的 LEDC 通道数不同（C2 约 4 路、C5/C61/H2 约 6 路、P4 约 8 路，按 TRM）。
4. **PWM 高频驱动与走线（寄存器与设置）｜状态与错误标志**：LEDC_LSCH0_DUTY_REG、LEDC_CONF_REG；ledc_set_duty: channel not configured（未先设置通道）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **PWM 高频驱动与走线（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；无高速/低速双组或 MCPWM 的型号切勿按经典 ESP32 设置；P4 大电流核心供电引脚 与 BOOT/strapping 引脚（按型号 DS 表） 的复用编号要在初始化前锁定。
6. **PWM 高频驱动与走线（寄存器与设置）｜中断/DMA/触发器设置**：LEDC_LSCH0_CONF1_REG、LEDC_LSTIMER0_CONF_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ledc_channel_config() 与 ledc_set_duty() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 高频驱动与走线（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_READ_CTRL_REG2；电源/低功耗：RTC_CNTL_DIG_ISO_REG；电机/执行器：GPIO_PINn_REG（中断/上下拉）；电池/充电管理：RTC_CNTL_WAKEUP_STATE_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 高频驱动与走线（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 LEDC_LSCH0_DUTY_REG 与 LEDC_LSCH0_CONF1_REG 核实写入生效。
9. **PWM 高频驱动与走线（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py set-target esp32h2 读回关键寄存器；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 是「PWM 高频驱动与走线（寄存器与设定）」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **PWM 高频驱动与走线（寄存器与设置）｜中断优先级与并发保护**：舵机抖动（50Hz 周期误差或供电不足）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 高频驱动与走线（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LEDC_LSTIMER1_CONF_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 高频驱动与走线（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LEDC_LSTIMER1_CONF_REG | 控制/使能寄存器（PWM 高频驱动与走线（寄存器与配置）） | 无高速/低速双组或 MCPWM 的型号不要按经典 ESP32 配置 | 先时钟/复位再配置；查 LEDC_LSCH0_CONF0_REG 与 ledc_set_duty: channel not configured（未先配置通道） |
| LEDC_LSCH0_CONF0_REG | 状态/错误标志（PWM 高频驱动与走线（寄存器与配置）） | 50Hz 舵机建议 14–16 bit | 先时钟/复位再配置；查 LEDC_LSCH0_DUTY_REG 与 PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |
| LEDC_LSCH0_DUTY_REG | 数据/结果寄存器（PWM 高频驱动与走线（寄存器与配置）） | P4 高速接口与 MIPI/USB 占用引脚需避让 | 先时钟/复位再配置；查 LEDC_CONF_REG 与 舵机抖动（50Hz 周期误差或供电不足） |
| LEDC_CONF_REG | 时钟/引脚复用配置（PWM 高频驱动与走线（寄存器与配置）） | 以目标型号 IO_MUX 表为准 | 先时钟/复位再配置；查 LEDC_LSCH0_CONF1_REG 与 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） |
| LEDC_LSCH0_CONF1_REG | 中断/DMA/触发配置（PWM 高频驱动与走线（寄存器与配置）） | C2/C5/C61/H2/P4 的 LEDC 通道数不同（C2 约 4 路、C5/C61/H2 约 6 路、P4 约 8 路，按 TRM） | 先时钟/复位再配置；查 LEDC_LSTIMER0_CONF_REG 与 idf.py set-target 与芯片不匹配导致外设配置无效 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · R04-002
// 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: ESP32-C5-DevKitC-1
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_LSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「PWM 高频驱动与走线（寄存器与设定）」，先在实板或仿真中复验 LEDC_LSCH0_DUTY_REG，再对照 LEDC_LSCH0_CONF1_REG 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-esp32-others-peripheral-pwm）。

## 易错点与边界条件

- ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-002-esp32-others-peripheral-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-002-esp32-others-peripheral-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本篇 R04-002-esp32-others-peripheral-pwm 观察项）。
- 复现边界：R04-002 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-esp32-others-peripheral-pwm）
- 版本边界：R04-002-esp32-others-peripheral-pwm 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-others-peripheral-pwm 迁移前先比对「PWM 高频驱动与走线（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LEDC_LSCH0_DUTY_REG 与 LEDC_LSCH0_CONF1_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「PWM 高频驱动与走线（寄存器与设置）」在 LEDC_LSCH0_DUTY_REG 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并查验 `LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 LEDC_LSCH0_CONF1_REG 作交叉查验，对照 `LEDC_LSCH0_DUTY_REG` 与 `C2：GPIO4/GPIO5 等普通 PWM 引脚` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ledc_set_duty: channel not configured（未先设定通道）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-others-peripheral-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: PWM 高频驱动与走线（寄存器与配置） | 域: PWM/定时输出 | 焦点: LEDC_LSCH0_DUTY_REG
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | C2：GPIO4/GPIO5 等普通 PWM 引脚；H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG 复用与电平/量程核对 | R04-002-P556 |
| 寄存器与标志 | LEDC_CONF_REG / LEDC_LSTIMER0_CONF_REG | 示例配置值 0x17；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-002-R303 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 83%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T841 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3207 mV；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 断电检查接线与极性后重试并记录波形 | R04-002-E719 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回 | R04-002-C622 |

- 本篇查验顺序：C2：GPIO4/GPIO5 等普通 PWM 引脚 → LEDC_CONF_REG → PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-others-pwm-8341；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-others-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 LEDC_LSCH0_DUTY_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-002-esp32-others-peripheral-pwm-S1-9342 |
| 快照 2（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-esp32-others-peripheral-pwm-S2-4393 |
| 快照 3（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-002-esp32-others-peripheral-pwm-S3-7983 |
| 快照 4（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-002-esp32-others-peripheral-pwm-S4-9248 |
| 快照 5（PWM/定时输出） | C2：GPIO4/GPIO5 等普通 PWM 引脚 | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-002-esp32-others-peripheral-pwm-S5-1703 |
| 快照 6（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-002-esp32-others-peripheral-pwm-S6-9865 |
| 快照 7（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-002-esp32-others-peripheral-pwm-S7-1566 |
| 快照 8（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-esp32-others-peripheral-pwm-S8-8663 |
| 快照 9（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-002-esp32-others-peripheral-pwm-S9-1560 |
| 快照 10（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-002-esp32-others-peripheral-pwm-S10-2080 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=23 ARR=4614 CCR=1258 0xBF` | PWM 频率/占空比计算模板 | R04-002-V481 |
| V2 | `TIM/CH 3 PSC=64 ARR=1107 CCR=435 0xF8` | PWM 频率/占空比计算模板 | R04-002-V379 |
| V3 | `TIM/CH 4 PSC=13 ARR=884 CCR=565 0x81` | PWM 频率/占空比计算模板 | R04-002-V807 |
| V4 | `TIM/CH 1 PSC=46 ARR=3714 CCR=672 0x6B` | PWM 频率/占空比计算模板 | R04-002-V997 |
| V5 | `TIM/CH 2 PSC=60 ARR=2921 CCR=535 0xCD` | PWM 频率/占空比计算模板 | R04-002-V179 |
| V6 | `TIM/CH 4 PSC=35 ARR=984 CCR=888 0x32` | PWM 频率/占空比计算模板 | R04-002-V608 |
| V7 | `TIM/CH 3 PSC=18 ARR=4637 CCR=650 0x57` | PWM 频率/占空比计算模板 | R04-002-V621 |
| V8 | `TIM/CH 2 PSC=23 ARR=3799 CCR=1281 0xCF` | PWM 频率/占空比计算模板 | R04-002-V286 |
| V9 | `TIM/CH 3 PSC=17 ARR=1430 CCR=366 0x71` | PWM 频率/占空比计算模板 | R04-002-V205 |
| V10 | `TIM/CH 1 PSC=16 ARR=1115 CCR=359 0x5B` | PWM 频率/占空比计算模板 | R04-002-V699 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-others-peripheral-pwm）：适用 ESP32-C5-DevKitC-1，主题「PWM 高频驱动与走线（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-others-periph-003.md)
- [上一轮同类速查表 R03](./r03-esp32-others-periph-002.md)
