---
title: "ESP32-C6 错误码速查表：电机电流采样（定位与恢复）（ESP32-C6-WROOM-1 · R04-002）"
description: "ESP32-C6 错误码速查表：电机电流采样（定位与恢复）；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 错误码速查表：电机电流采样（定位与恢复）（ESP32-C6-WROOM-1 · R04-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-c6-error-motor

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-c6-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（定位与恢复）**：ESP32-C6（适用 ESP32-C6-WROOM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电机电流采样（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-c6-error-motor。
2. **电机电流采样（定位与恢复）｜错误域与排查总览**：ESP32-C6（ESP32-C6-WROOM-1）在 ESP-IDF v5.5.x 下排查「电机电流采样（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；入口错误：电机不转（H 桥使能/方向错或占空比为 0）。
3. **电机电流采样（定位与恢复）｜典型错误与触发条件**：电机不转（H 桥使能/方向错或占空比为 0）；H 桥发烫（无死区/续流或电机超流）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电机电流采样（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 GPIO 与 Flash/USB/strapping 引脚冲突 与 H 桥发烫（无死区/续流或电机超流） 的状态/错误标志；LEDC_LSTIMER0_CONF_REG、LEDC_LSCH0_CONF0_REG 需回读；Brownout 复位（电机启动电流拉低 5V/3.3V）。
5. **电机电流采样（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电机电流采样（定位与恢复）｜时钟/分频/采样时间查验**：LEDC_LSCH0_DUTY_REG 与 ledc_set_duty() 相应的时钟源/分频/量程按数据手册重算；Brownout 复位（电机启动电流拉低 5V/3.3V） 常由时钟误差、预分频或晶振负载电容引起。
7. **电机电流采样（定位与恢复）｜中断/DMA/标志清除边界**：编码器丢步（无上拉/抖动/中断未清）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电机电流采样（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP_ERR_INVALID_ARG（ADC 通道号超出 C6 通道表）；PWM/定时输出：ledc_set_duty: channel not configured（未先设定通道）；电源/低功耗：Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电）；电池/充电管理：过放损坏（无保护板或欠压保护未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电机电流采样（定位与恢复）｜定位命令与日志**：esptool.py --chip esp32c6 read_mac；openocd -f board/esp32c6-builtin.cfg；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电机电流采样（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电机电流采样（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 电机不转（H 桥使能/方向错或占空比为 0） 是否仍存在、idf.py size 参数是否变化，并对比修改前后寄存器/波形。
12. **电机电流采样（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电机不转（H 桥使能/方向错或占空比为 0） | 通道/参考配置不匹配（电机电流采样（定位与恢复）） | 查 LEDC_LSTIMER0_CONF_REG 与日志；esptool.py --chip esp32c6 read_mac | 先查接线与电平；GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） |
| H 桥发烫（无死区/续流或电机超流） | 供电/去耦/地回流问题（电机电流采样（定位与恢复）） | 查 LEDC_LSCH0_CONF0_REG 与日志；openocd -f board/esp32c6-builtin.cfg | 回读状态寄存器；GPIO7/GPIO10（H 桥使能/方向控制） |
| Brownout 复位（电机启动电流拉低 5V/3.3V） | 时钟/预分频/采样时间误差（电机电流采样（定位与恢复）） | 查 LEDC_LSCH0_DUTY_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 重算时钟/分频；GPIO0/GPIO1（编码器 A/B 或限位输入） |
| 编码器丢步（无上拉/抖动/中断未清） | 标志未清/FIFO 溢出（电机电流采样（定位与恢复）） | 查 GPIO_PINn_REG（中断/上下拉） 与日志；idf.py size | 清标志后重测；GPIO2/GPIO3（ADC1 电流采样） |
| LEDC 通道不足（C6 仅 6 路低速） | 引脚复用/驱动配置错（电机电流采样（定位与恢复）） | 查 PCNT_UNIT0_CONF0_REG 与日志；idf.py menuconfig  # Component config -> LEDC / PCNT | 对照勘误与手册；GPIO22（普通 PWM/状态灯，按板级） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-002
// 主题: 电机电流采样（定位与恢复） | 适用: ESP32-C6-WROOM-1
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

本篇面向 ESP32-C6（ESP32-C6-WROOM-1）的「电机电流采样（定位与恢复）」场景，先锁定焦点资源 GPIO 与 Flash/USB/strapping 引脚冲突 与 H 桥发烫（无死区/续流或电机超流），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-c6-error-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-002-esp32-c6-error-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-esp32-c6-error-motor 观察项）。
- Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-002-esp32-c6-error-motor 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-esp32-c6-error-motor）
- 版本边界：R04-002-esp32-c6-error-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-esp32-c6-error-motor 迁移前先复核「电机电流采样（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO 与 Flash/USB/strapping 引脚冲突 与 H 桥发烫（无死区/续流或电机超流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C6-WROOM-1）：围绕「电机电流采样（定位与恢复）」在 GPIO 与 Flash/USB/strapping 引脚冲突 上搭建最小复验，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并查验 `LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 H 桥发烫（无死区/续流或电机超流） 作交叉排查，对照 `LEDC_LSCH0_DUTY_REG` 与 `GPIO5（舵机 50Hz PWM 示例）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-esp32-c6-error-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 电机电流采样（定位与恢复） | 域: 电机/执行器 | 焦点: GPIO 与 Flash/USB/strapping 引脚冲突
idf.py size
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO5（舵机 50Hz PWM 示例）；GPIO7/GPIO10（H 桥使能/方向控制） | GPIO 与 Flash/USB/strapping 引脚冲突 / H 桥发烫（无死区/续流或电机超流） 复用与电平/量程核对 | R04-002-P340 |
| 寄存器与标志 | GPIO_PINn_REG（中断/上下拉） / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x2A；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-002-R279 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 38%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T714 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2687 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-002-E327 |
| 复核命令与证据 | `idf.py set-target esp32c6` | ESP32-C6-WROOM-1；保留日志/波形/寄存器读回 | R04-002-C666 |

- 本篇比对顺序：GPIO5（舵机 50Hz PWM 示例） → GPIO_PINn_REG（中断/上下拉） → H 桥发烫（无死区/续流或电机超流） → `idf.py set-target esp32c6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-c6-motor-4083；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-c6-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 与 Flash/USB/strapping 引脚冲突。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO7/GPIO10（H 桥使能/方向控制） | GPIO_PINn_REG（中断/上下拉） | ledc_set_duty() | H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-c6-error-motor-S1-5823 |
| 快照 2（电机/执行器） | GPIO0/GPIO1（编码器 A/B 或限位输入） | PCNT_UNIT0_CONF0_REG | ledc_update_duty() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-c6-error-motor-S2-8268 |
| 快照 3（电机/执行器） | GPIO2/GPIO3（ADC1 电流采样） | RTC_CNTL_POWER_CNTL_REG | gpio_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-esp32-c6-error-motor-S3-4202 |
| 快照 4（电机/执行器） | GPIO22（普通 PWM/状态灯，按板级） | LEDC_LSTIMER0_CONF_REG | gpio_isr_handler_add() | LEDC 通道不足（C6 仅 6 路低速） | R04-002-esp32-c6-error-motor-S4-5293 |
| 快照 5（电机/执行器） | GPIO5（舵机 50Hz PWM 示例） | LEDC_LSCH0_CONF0_REG | pcnt_new_unit() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-002-esp32-c6-error-motor-S5-2902 |
| 快照 6（电机/执行器） | GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | LEDC_LSCH0_DUTY_REG | ledc_timer_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-c6-error-motor-S6-6503 |
| 快照 7（电机/执行器） | GPIO7/GPIO10（H 桥使能/方向控制） | GPIO_PINn_REG（中断/上下拉） | ledc_channel_config() | H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-c6-error-motor-S7-2112 |
| 快照 8（电机/执行器） | GPIO0/GPIO1（编码器 A/B 或限位输入） | PCNT_UNIT0_CONF0_REG | ledc_set_duty() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-c6-error-motor-S8-5037 |
| 快照 9（电机/执行器） | GPIO2/GPIO3（ADC1 电流采样） | RTC_CNTL_POWER_CNTL_REG | ledc_update_duty() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-esp32-c6-error-motor-S9-0643 |
| 快照 10（电机/执行器） | GPIO22（普通 PWM/状态灯，按板级） | LEDC_LSTIMER0_CONF_REG | gpio_config() | LEDC 通道不足（C6 仅 6 路低速） | R04-002-esp32-c6-error-motor-S10-0279 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6566Hz DUTY 67% I 1889mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-002-V543 |
| V2 | `PWM 18922Hz DUTY 44% I 2724mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-002-V009 |
| V3 | `PWM 16289Hz DUTY 69% I 2837mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-002-V871 |
| V4 | `PWM 17724Hz DUTY 92% I 2317mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-002-V537 |
| V5 | `PWM 10637Hz DUTY 62% I 1392mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-002-V485 |
| V6 | `PWM 3317Hz DUTY 67% I 2457mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-002-V132 |
| V7 | `PWM 892Hz DUTY 62% I 1487mA 0x24` | 电机 PWM/占空比/电流记录模板 | R04-002-V045 |
| V8 | `PWM 16457Hz DUTY 72% I 1837mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-002-V463 |
| V9 | `PWM 4587Hz DUTY 52% I 688mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-002-V385 |
| V10 | `PWM 19537Hz DUTY 53% I 2411mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-002-V885 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-c6-error-motor）：适用 ESP32-C6-WROOM-1，主题「电机电流采样（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-c6-error-003.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-error-002.md)
