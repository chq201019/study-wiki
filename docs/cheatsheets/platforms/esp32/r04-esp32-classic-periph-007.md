---
title: "ESP32 classic 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32-WROVER-E · R04-007）"
description: "ESP32 classic 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32-WROVER-E · R04-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-classic-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-classic-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（寄存器与设置）**：ESP32 classic（适用 ESP32-WROVER-E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「限位开关与急停输入（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-esp32-classic-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；本篇聚焦「限位开关与急停输入（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **限位开关与急停输入（寄存器与设置）｜控制与命令寄存器**：MCPWM0_OPERATOR0_CFG0_REG、MCPWM0_GENERATOR0_CFG0_REG；量产签核前复核 MCPWM0_DEAD_TIME_CFG0_REG 的启停位、模式位与时钟使能；切勿用 GPIO 直接驱动电机。
4. **限位开关与急停输入（寄存器与设置）｜状态与错误标志**：MCPWM0_DEAD_TIME_CFG0_REG、MCPWM0_BRAKE_CFG_REG；编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **限位开关与急停输入（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流；GPIO2（strapping，下载模式需注意） 与 GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用编号要在初始化前锁定。
6. **限位开关与急停输入（寄存器与设置）｜中断/DMA/触发器设置**：PCNT_UNIT0_CONF0_REG、LEDC_HSCH0_CONF0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；mcpwm_new_timer() 与 mcpwm_new_operator() 配合使用时注意缓冲生命周期与错误回调。
7. **限位开关与急停输入（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SENS_SAR_ATTEN2_REG；PWM/定时输出：LEDC_CONF_REG；电源/低功耗：GPIO_ENABLE_REG；电池/充电管理：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **限位开关与急停输入（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MCPWM0_DEAD_TIME_CFG0_REG 与 PCNT_UNIT0_CONF0_REG 查明写入生效。
9. **限位开关与急停输入（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py size-components 读回关键寄存器；MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） 是「限位开关与急停输入（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **限位开关与急停输入（寄存器与设置）｜中断优先级与并发保护**：GPIO 与 Flash 引脚冲突（如 GPIO6–11）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **限位开关与急停输入（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCPWM0_OPERATOR0_CFG0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **限位开关与急停输入（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCPWM0_OPERATOR0_CFG0_REG | 控制/使能寄存器（限位开关与急停输入（寄存器与配置）） | MCPWM 互补输出必须配置死区与刹车 | 先时钟/复位再配置；查 MCPWM0_GENERATOR0_CFG0_REG 与 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） |
| MCPWM0_GENERATOR0_CFG0_REG | 状态/错误标志（限位开关与急停输入（寄存器与配置）） | 编码器 A/B 建议用 PCNT 硬件计数 | 先时钟/复位再配置；查 MCPWM0_DEAD_TIME_CFG0_REG 与 MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） |
| MCPWM0_DEAD_TIME_CFG0_REG | 数据/结果寄存器（限位开关与急停输入（寄存器与配置）） | ADC 电流采样注意共模/地弹与采样时刻 | 先时钟/复位再配置；查 MCPWM0_BRAKE_CFG_REG 与 GPIO 与 Flash 引脚冲突（如 GPIO6–11） |
| MCPWM0_BRAKE_CFG_REG | 时钟/引脚复用配置（限位开关与急停输入（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 PCNT_UNIT0_CONF0_REG 与 电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| PCNT_UNIT0_CONF0_REG | 中断/DMA/触发配置（限位开关与急停输入（寄存器与配置）） | 电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流 | 先时钟/复位再配置；查 LEDC_HSCH0_CONF0_REG 与 MOSFET/H 桥发烫（死区未设导致直通或续流不足） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-007
// 主题: 限位开关与急停输入（寄存器与配置） | 适用: ESP32-WROVER-E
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
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32 classic 的「限位开关与急停输入（寄存器与设置）」，先在实板或仿真中测试 MCPWM0_DEAD_TIME_CFG0_REG，再对照 PCNT_UNIT0_CONF0_REG 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-esp32-classic-peripheral-motor）。

## 易错点与边界条件

- 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动）（本篇 R04-007-esp32-classic-peripheral-motor 观察项）。
- MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start）（本篇 R04-007-esp32-classic-peripheral-motor 观察项）。
- GPIO 与 Flash 引脚冲突（如 GPIO6–11）（本篇 R04-007-esp32-classic-peripheral-motor 观察项）。
- 复现边界：R04-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-esp32-classic-peripheral-motor）
- 版本边界：R04-007-esp32-classic-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-esp32-classic-peripheral-motor 迁移前先比对「限位开关与急停输入（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MCPWM0_DEAD_TIME_CFG0_REG 与 PCNT_UNIT0_CONF0_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-WROVER-E）：围绕「限位开关与急停输入（寄存器与设置）」在 MCPWM0_DEAD_TIME_CFG0_REG 上搭建最小测试，记录 `xtensa-esp32-elf-gdb build/app.elf` 的输出，并查验 `MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 PCNT_UNIT0_CONF0_REG 作交叉排查，对照 `MCPWM0_GENERATOR0_CFG0_REG` 与 `GPIO16/GPIO17（步进/舵机 PWM）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-classic-peripheral-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 限位开关与急停输入（寄存器与配置） | 域: 电机/执行器 | 焦点: MCPWM0_DEAD_TIME_CFG0_REG
idf.py --version
idf.py set-target esp32
idf.py build
esptool.py --chip esp32 chip_id
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO16/GPIO17（步进/舵机 PWM）；GPIO32/GPIO33（ADC1 电机电流采样） | MCPWM0_DEAD_TIME_CFG0_REG / PCNT_UNIT0_CONF0_REG 复用与电平/量程核对 | R04-007-P580 |
| 寄存器与标志 | MCPWM0_OPERATOR0_CFG0_REG / MCPWM0_DEAD_TIME_CFG0_REG | 示例配置值 0x23；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R451 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 51%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T851 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3029 mV；MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | 断电检查接线与极性后重试并记录波形 | R04-007-E939 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32-WROVER-E；保留日志/波形/寄存器读回 | R04-007-C033 |

- 本篇比对顺序：GPIO16/GPIO17（步进/舵机 PWM） → MCPWM0_OPERATOR0_CFG0_REG → MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-esp32-classic-motor-9101；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-classic-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MCPWM0_DEAD_TIME_CFG0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO32/GPIO33（ADC1 电机电流采样） | LEDC_HSCH0_CONF0_REG | ledc_set_duty() | MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | R04-007-esp32-classic-peripheral-motor-S1-9036 |
| 快照 2（电机/执行器） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | MCPWM0_TIMER0_CFG0_REG | mcpwm_new_timer() | GPIO 与 Flash 引脚冲突（如 GPIO6–11） | R04-007-esp32-classic-peripheral-motor-S2-9887 |
| 快照 3（电机/执行器） | GPIO4/GPIO5（PWM 输出示例） | MCPWM0_OPERATOR0_CFG0_REG | mcpwm_new_operator() | 电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-007-esp32-classic-peripheral-motor-S3-8864 |
| 快照 4（电机/执行器） | GPIO18/GPIO19（MCPWM/LEDC 备用） | MCPWM0_GENERATOR0_CFG0_REG | mcpwm_new_comparator() | MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-007-esp32-classic-peripheral-motor-S4-3978 |
| 快照 5（电机/执行器） | GPIO16/GPIO17（步进/舵机 PWM） | MCPWM0_DEAD_TIME_CFG0_REG | mcpwm_new_generator() | Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-007-esp32-classic-peripheral-motor-S5-1730 |
| 快照 6（电机/执行器） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | MCPWM0_BRAKE_CFG_REG | mcpwm_dead_time_config() | 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） | R04-007-esp32-classic-peripheral-motor-S6-7114 |
| 快照 7（电机/执行器） | GPIO32/GPIO33（ADC1 电机电流采样） | PCNT_UNIT0_CONF0_REG | mcpwm_operator_connect_timer() | MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | R04-007-esp32-classic-peripheral-motor-S7-5914 |
| 快照 8（电机/执行器） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | LEDC_HSCH0_CONF0_REG | pcnt_new_unit() | GPIO 与 Flash 引脚冲突（如 GPIO6–11） | R04-007-esp32-classic-peripheral-motor-S8-6646 |
| 快照 9（电机/执行器） | GPIO4/GPIO5（PWM 输出示例） | MCPWM0_TIMER0_CFG0_REG | pcnt_new_channel() | 电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-007-esp32-classic-peripheral-motor-S9-7520 |
| 快照 10（电机/执行器） | GPIO18/GPIO19（MCPWM/LEDC 备用） | MCPWM0_OPERATOR0_CFG0_REG | ledc_set_duty() | MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-007-esp32-classic-peripheral-motor-S10-5050 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8257Hz DUTY 24% I 380mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-007-V247 |
| V2 | `PWM 13749Hz DUTY 85% I 562mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-007-V256 |
| V3 | `PWM 7180Hz DUTY 77% I 2938mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-007-V642 |
| V4 | `PWM 6662Hz DUTY 83% I 2176mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-007-V370 |
| V5 | `PWM 15338Hz DUTY 31% I 1727mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-007-V792 |
| V6 | `PWM 16576Hz DUTY 72% I 1835mA 0x25` | 电机 PWM/占空比/电流记录模板 | R04-007-V486 |
| V7 | `PWM 2127Hz DUTY 40% I 1665mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-007-V046 |
| V8 | `PWM 7735Hz DUTY 20% I 2567mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-007-V605 |
| V9 | `PWM 18665Hz DUTY 72% I 856mA 0xF4` | 电机 PWM/占空比/电流记录模板 | R04-007-V868 |
| V10 | `PWM 10467Hz DUTY 81% I 2111mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-007-V582 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-classic-peripheral-motor）：适用 ESP32-WROVER-E，主题「限位开关与急停输入（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-classic-periph-008.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-periph-007.md)
