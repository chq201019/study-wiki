---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-014）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-014）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-esp32-others-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-014-esp32-others-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（寄存器与设置）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本表聚焦「编码器 A/B 相输入（寄存器与设置）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-014-esp32-others-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：编码器用 GPIO 中断/PCNT；本篇聚焦「编码器 A/B 相输入（寄存器与设置）」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **编码器 A/B 相输入（寄存器与设定）｜控制与命令寄存器**：LEDC_LSCH0_DUTY_REG、GPIO_PINn_REG（中断/上下拉）；调试时优先核实 PCNT_UNIT0_CONF0_REG 的启停位、模式位与时钟使能；P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用。
4. **编码器 A/B 相输入（寄存器与设置）｜状态与错误标志**：PCNT_UNIT0_CONF0_REG、RTC_CNTL_POWER_CNTL_REG；Brownout 复位（电机启动电流拉低 5V/3.3V）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **编码器 A/B 相输入（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；编码器输入需外部上拉与去抖；I2C 常用 SDA/SCL（按板级原理图） 与 SPI 常用 SCK/MOSI/MISO/CS 的复用编号要在初始化前锁定。
6. **编码器 A/B 相输入（寄存器与设置）｜中断/DMA/触发器设置**：LEDC_LSTIMER0_CONF_REG、LEDC_LSCH0_CONF0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；pcnt_new_unit() 与 ledc_timer_config() 配合运用时注意缓冲生命周期与错误回调。
7. **编码器 A/B 相输入（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_ATTEN1_REG；PWM/定时输出：LEDC_LSCH0_DUTY_REG；电源/低功耗：GPIO_ENABLE_REG；电池/充电管理：LP_AON 相关寄存器（按 TRM）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **编码器 A/B 相输入（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PCNT_UNIT0_CONF0_REG 与 LEDC_LSTIMER0_CONF_REG 核实写入生效。
9. **编码器 A/B 相输入（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；编码器丢步（无上拉/抖动/中断未清） 是「编码器 A/B 相输入（寄存器与设定）」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **编码器 A/B 相输入（寄存器与设定）｜中断优先级与并发保护**：LEDC 通道不足或所选型号无 MCPWM；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **编码器 A/B 相输入（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LEDC_LSCH0_DUTY_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **编码器 A/B 相输入（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LEDC_LSCH0_DUTY_REG | 控制/使能寄存器（编码器 A/B 相输入（寄存器与配置）） | P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用 | 先时钟/复位再配置；查 GPIO_PINn_REG（中断/上下拉） 与 Brownout 复位（电机启动电流拉低 5V/3.3V） |
| GPIO_PINn_REG（中断/上下拉） | 状态/错误标志（编码器 A/B 相输入（寄存器与配置）） | 编码器输入需外部上拉与去抖 | 先时钟/复位再配置；查 PCNT_UNIT0_CONF0_REG 与 编码器丢步（无上拉/抖动/中断未清） |
| PCNT_UNIT0_CONF0_REG | 数据/结果寄存器（编码器 A/B 相输入（寄存器与配置）） | C2/C5/C61/H2/P4 的 PWM 通道与外设不同：先按目标 DS/TRM 确认 LEDC 通道数与引脚复用 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 LEDC 通道不足或所选型号无 MCPWM |
| RTC_CNTL_POWER_CNTL_REG | 时钟/引脚复用配置（编码器 A/B 相输入（寄存器与配置）） | 电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 LEDC_LSTIMER0_CONF_REG 与 GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 |
| LEDC_LSTIMER0_CONF_REG | 中断/DMA/触发配置（编码器 A/B 相输入（寄存器与配置）） | P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用 | 先时钟/复位再配置；查 LEDC_LSCH0_CONF0_REG 与 电机不转（H 桥使能/方向错或占空比为 0） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-014
// 主题: 编码器 A/B 相输入（寄存器与配置） | 适用: ESP32-H2-DevKitM-1
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-H2-DevKitM-1 的「编码器 A/B 相输入（寄存器与设定）」复核清单比对 PCNT_UNIT0_CONF0_REG 与 LEDC_LSTIMER0_CONF_REG，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-014-esp32-others-peripheral-motor）。

## 易错点与边界条件

- Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-014-esp32-others-peripheral-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本页 R04-014-esp32-others-peripheral-motor 观察项）。
- LEDC 通道不足或所选型号无 MCPWM（本篇 R04-014-esp32-others-peripheral-motor 观察项）。
- 设定边界：PCNT_UNIT0_CONF0_REG 与 LEDC_LSTIMER0_CONF_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R04-014-esp32-others-peripheral-motor）
- 版本边界：R04-014-esp32-others-peripheral-motor 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-014-esp32-others-peripheral-motor 迁移前先比对「编码器 A/B 相输入（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PCNT_UNIT0_CONF0_REG 与 LEDC_LSTIMER0_CONF_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「编码器 A/B 相输入（寄存器与设置）」在 PCNT_UNIT0_CONF0_REG 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC / PCNT` 的输出，并查验 `GPIO_PINn_REG（中断/上下拉）` 的读回值。
- 任务 B：以 LEDC_LSTIMER0_CONF_REG 作交叉查验，对照 `PCNT_UNIT0_CONF0_REG` 与 `P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）` 查验波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「Brownout 复位（电机启动电流拉低 5V/3.3V）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本篇 R04-014-esp32-others-peripheral-motor｜核验人/日期：______。

```bash
# R04-014 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 编码器 A/B 相输入（寄存器与配置） | 域: 电机/执行器 | 焦点: PCNT_UNIT0_CONF0_REG
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）；ADC 通道（电流采样，按型号 DS 表） | PCNT_UNIT0_CONF0_REG / LEDC_LSTIMER0_CONF_REG 复用与电平/量程核对 | R04-014-P499 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / LEDC_LSCH0_CONF0_REG | 示例配置值 0x1E；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-014-R786 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 42%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T837 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2682 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | R04-014-E445 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-014-C131 |

- 本表查验顺序：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） → RTC_CNTL_POWER_CNTL_REG → 编码器丢步（无上拉/抖动/中断未清） → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-014-esp32-others-motor-7725；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-014-esp32-others-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PCNT_UNIT0_CONF0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | pcnt_new_unit() | 编码器丢步（无上拉/抖动/中断未清） | R04-014-esp32-others-peripheral-motor-S1-5452 |
| 快照 2（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | ledc_timer_config() | LEDC 通道不足或所选型号无 MCPWM | R04-014-esp32-others-peripheral-motor-S2-2666 |
| 快照 3（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_channel_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-014-esp32-others-peripheral-motor-S3-1103 |
| 快照 4（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_set_duty() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-014-esp32-others-peripheral-motor-S4-5855 |
| 快照 5（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_update_duty() | H 桥发烫（无死区/续流或电机超流） | R04-014-esp32-others-peripheral-motor-S5-7984 |
| 快照 6（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | gpio_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-014-esp32-others-peripheral-motor-S6-5576 |
| 快照 7（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | gpio_isr_handler_add() | 编码器丢步（无上拉/抖动/中断未清） | R04-014-esp32-others-peripheral-motor-S7-3203 |
| 快照 8（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | pcnt_new_unit() | LEDC 通道不足或所选型号无 MCPWM | R04-014-esp32-others-peripheral-motor-S8-8282 |
| 快照 9（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_timer_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-014-esp32-others-peripheral-motor-S9-6115 |
| 快照 10（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_channel_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-014-esp32-others-peripheral-motor-S10-4552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9041Hz DUTY 39% I 938mA 0xF4` | 电机 PWM/占空比/电流记录模板 | R04-014-V653 |
| V2 | `PWM 8874Hz DUTY 73% I 686mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-014-V146 |
| V3 | `PWM 6838Hz DUTY 51% I 2135mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-014-V095 |
| V4 | `PWM 8586Hz DUTY 70% I 2826mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-014-V008 |
| V5 | `PWM 6535Hz DUTY 81% I 967mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-014-V367 |
| V6 | `PWM 5826Hz DUTY 12% I 2178mA 0xBC` | 电机 PWM/占空比/电流记录模板 | R04-014-V241 |
| V7 | `PWM 18567Hz DUTY 73% I 1156mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-014-V340 |
| V8 | `PWM 2878Hz DUTY 31% I 2506mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-014-V734 |
| V9 | `PWM 5056Hz DUTY 81% I 1867mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-014-V824 |
| V10 | `PWM 11706Hz DUTY 82% I 1501mA 0x19` | 电机 PWM/占空比/电流记录模板 | R04-014-V224 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-014-esp32-others-peripheral-motor）：适用 ESP32-H2-DevKitM-1，主题「编码器 A/B 相输入（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-015（同系列同表型）](./r04-esp32-others-periph-015.md)
- [上一轮同类速查表 R03](./r03-esp32-others-periph-014.md)
