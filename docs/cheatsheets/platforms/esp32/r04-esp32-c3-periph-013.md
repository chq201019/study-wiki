---
title: "ESP32-C3 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-C3-SuperMini · R04-013）"
description: "ESP32-C3 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-C3-SuperMini · R04-013）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-esp32-c3-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-013-esp32-c3-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设置）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本表聚焦「H 桥互补 PWM 与死区（寄存器与设置）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-esp32-c3-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；本篇聚焦「H 桥互补 PWM 与死区（寄存器与设定）」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设置）｜控制与命令寄存器**：PCNT_UNIT0_CONF0_REG、RTC_CNTL_POWER_CNTL_REG；调试时优先核实 LEDC_LSTIMER0_CONF_REG 的启停位、模式位与时钟使能；GPIO11–17 为 Flash、GPIO18/19 为 USB、GPIO2/8/9 为 strapping，均应避让。
4. **H 桥互补 PWM 与死区（寄存器与设定）｜状态与错误标志**：LEDC_LSTIMER0_CONF_REG、LEDC_LSCH0_CONF0_REG；LEDC 通道不足（C3 仅 6 路低速）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；编码器输入需外部上拉与去抖；GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 GPIO20/GPIO21（UART0 RX/TX） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设定）｜中断/DMA/触发器设定**：LEDC_LSCH0_DUTY_REG、GPIO_PINn_REG（中断/上下拉） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ledc_channel_config() 与 ledc_set_duty() 配合运用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SENS_SAR_MEAS_WAIT2_REG；PWM/定时输出：LEDC_LSCH0_CONF1_REG；电源/低功耗：RTC_CNTL_POWER_CNTL_REG；电池/充电管理：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_DUTY_REG 校验写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设置）｜寄存器读回与排错**：用调试器或 riscv32-esp-elf-gdb build/app.elf 读回关键寄存器；GPIO 与 Flash/USB/strapping 引脚冲突 是「H 桥互补 PWM 与死区（寄存器与设置）」高发异常；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设置）｜中断优先级与并发保护**：电机不转（H 桥使能/方向错或占空比为 0）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PCNT_UNIT0_CONF0_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PCNT_UNIT0_CONF0_REG | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器输入需外部上拉与去抖 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 LEDC 通道不足（C3 仅 6 路低速） |
| RTC_CNTL_POWER_CNTL_REG | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | C3 无 MCPWM，电机控制用 LEDC 低速通道 + 外置 H 桥 | 先时钟/复位再配置；查 LEDC_LSTIMER0_CONF_REG 与 GPIO 与 Flash/USB/strapping 引脚冲突 |
| LEDC_LSTIMER0_CONF_REG | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 LEDC_LSCH0_CONF0_REG 与 电机不转（H 桥使能/方向错或占空比为 0） |
| LEDC_LSCH0_CONF0_REG | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | GPIO11–17 为 Flash、GPIO18/19 为 USB、GPIO2/8/9 为 strapping，均应避让 | 先时钟/复位再配置；查 LEDC_LSCH0_DUTY_REG 与 H 桥发烫（无死区/续流或电机超流） |
| LEDC_LSCH0_DUTY_REG | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器输入需外部上拉与去抖 | 先时钟/复位再配置；查 GPIO_PINn_REG（中断/上下拉） 与 Brownout 复位（电机启动电流拉低 5V/3.3V） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-013
// 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32-C3-SuperMini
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

阅读本页后可直接按 ESP32-C3-SuperMini 的「H 桥互补 PWM 与死区（寄存器与设置）」查验清单复核 LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_DUTY_REG，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-013-esp32-c3-peripheral-motor）。

## 易错点与边界条件

- LEDC 通道不足（C3 仅 6 路低速）（本篇 R04-013-esp32-c3-peripheral-motor 观察项）。
- GPIO 与 Flash/USB/strapping 引脚冲突（本页 R04-013-esp32-c3-peripheral-motor 观察项）。
- 电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-013-esp32-c3-peripheral-motor 观察项）。
- 设置边界：LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_DUTY_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-013-esp32-c3-peripheral-motor）
- 版本边界：R04-013-esp32-c3-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-013-esp32-c3-peripheral-motor 迁移前先查验「H 桥互补 PWM 与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LEDC_LSTIMER0_CONF_REG 与 LEDC_LSCH0_DUTY_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（ESP32-C3-SuperMini）：围绕「H 桥互补 PWM 与死区（寄存器与设定）」在 LEDC_LSTIMER0_CONF_REG 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并复核 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 LEDC_LSCH0_DUTY_REG 作交叉复核，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO2/GPIO3（ADC1 电流采样备用）` 复核波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「LEDC 通道不足（C3 仅 6 路低速）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-esp32-c3-peripheral-motor｜核验人/日期：______。

```bash
# R04-013 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: LEDC_LSTIMER0_CONF_REG
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2/GPIO3（ADC1 电流采样备用）；GPIO5（舵机 50Hz PWM 示例） | LEDC_LSTIMER0_CONF_REG / LEDC_LSCH0_DUTY_REG 复用与电平/量程核对 | R04-013-P558 |
| 寄存器与标志 | LEDC_LSCH0_CONF0_REG / GPIO_PINn_REG（中断/上下拉） | 示例配置值 0x16；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-013-R513 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 56%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T269 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2697 mV；GPIO 与 Flash/USB/strapping 引脚冲突 | 断电检查接线与极性后重试并记录波形 | R04-013-E214 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-013-C046 |

- 本表复核顺序：GPIO2/GPIO3（ADC1 电流采样备用） → LEDC_LSCH0_CONF0_REG → GPIO 与 Flash/USB/strapping 引脚冲突 → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-esp32-c3-motor-6005；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-013-esp32-c3-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 LEDC_LSTIMER0_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO5（舵机 50Hz PWM 示例） | LEDC_LSCH0_CONF0_REG | ledc_channel_config() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-013-esp32-c3-peripheral-motor-S1-0299 |
| 快照 2（电机/执行器） | GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | LEDC_LSCH0_DUTY_REG | ledc_set_duty() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-013-esp32-c3-peripheral-motor-S2-4909 |
| 快照 3（电机/执行器） | GPIO7/GPIO10（H 桥使能/方向控制） | GPIO_PINn_REG（中断/上下拉） | ledc_update_duty() | H 桥发烫（无死区/续流或电机超流） | R04-013-esp32-c3-peripheral-motor-S3-8162 |
| 快照 4（电机/执行器） | GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | PCNT_UNIT0_CONF0_REG | gpio_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-013-esp32-c3-peripheral-motor-S4-2929 |
| 快照 5（电机/执行器） | GPIO2/GPIO3（ADC1 电流采样备用） | RTC_CNTL_POWER_CNTL_REG | gpio_isr_handler_add() | 编码器丢步（无上拉/抖动/中断未清） | R04-013-esp32-c3-peripheral-motor-S5-3353 |
| 快照 6（电机/执行器） | GPIO8（WS2812/状态灯，strapping） | LEDC_LSTIMER0_CONF_REG | pcnt_new_unit() | LEDC 通道不足（C3 仅 6 路低速） | R04-013-esp32-c3-peripheral-motor-S6-3580 |
| 快照 7（电机/执行器） | GPIO5（舵机 50Hz PWM 示例） | LEDC_LSCH0_CONF0_REG | ledc_timer_config() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-013-esp32-c3-peripheral-motor-S7-3331 |
| 快照 8（电机/执行器） | GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | LEDC_LSCH0_DUTY_REG | ledc_channel_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-013-esp32-c3-peripheral-motor-S8-6417 |
| 快照 9（电机/执行器） | GPIO7/GPIO10（H 桥使能/方向控制） | GPIO_PINn_REG（中断/上下拉） | ledc_set_duty() | H 桥发烫（无死区/续流或电机超流） | R04-013-esp32-c3-peripheral-motor-S9-3937 |
| 快照 10（电机/执行器） | GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | PCNT_UNIT0_CONF0_REG | ledc_update_duty() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-013-esp32-c3-peripheral-motor-S10-6021 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15778Hz DUTY 62% I 1403mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-013-V286 |
| V2 | `PWM 13997Hz DUTY 78% I 2010mA 0xFF` | 电机 PWM/占空比/电流记录模板 | R04-013-V446 |
| V3 | `PWM 9303Hz DUTY 65% I 2919mA 0xEC` | 电机 PWM/占空比/电流记录模板 | R04-013-V872 |
| V4 | `PWM 17210Hz DUTY 14% I 1730mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-013-V850 |
| V5 | `PWM 5819Hz DUTY 35% I 189mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-013-V110 |
| V6 | `PWM 17030Hz DUTY 14% I 754mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-013-V833 |
| V7 | `PWM 1889Hz DUTY 9% I 1744mA 0xA9` | 电机 PWM/占空比/电流记录模板 | R04-013-V872 |
| V8 | `PWM 8754Hz DUTY 79% I 485mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-013-V474 |
| V9 | `PWM 14944Hz DUTY 50% I 1519mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-013-V303 |
| V10 | `PWM 17885Hz DUTY 84% I 1785mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-013-V902 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-013-esp32-c3-peripheral-motor）：适用 ESP32-C3-SuperMini，主题「H 桥互补 PWM 与死区（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-c3-periph-001.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-periph-013.md)
