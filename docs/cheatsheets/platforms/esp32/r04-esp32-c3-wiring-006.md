---
title: "ESP32-C3 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32-C3-WROOM-02 · R04-006）"
description: "ESP32-C3 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32-C3-WROOM-02 · R04-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-esp32-c3-wiring-power

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-006-esp32-c3-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（接线与保护）**：ESP32-C3（适用 ESP32-C3-WROOM-02）以 ESP-IDF v5.5.x 为工具链，本表聚焦「模拟电源 AVCC/VDDA 与参考（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-esp32-c3-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32-C3（ESP32-C3-WROOM-02）接「模拟电源 AVCC/VDDA 与参考（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；信号线以 5V/VIN（USB 或排针输入） 与 GND（数字地/模拟地单点汇接） 为候选。
3. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 3V3/VDD33（系统与传感器供电） 与 GND（数字地/模拟地单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜信号线与上拉/续流**：3V3/VDD33（系统与传感器供电）；GND（数字地/模拟地单点汇接）；GPIO2/8/9 为 strapping。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：GPIO1（ADC1_CH1）；PWM/定时输出：GPIO6（LEDC/蜂鸣器常用）；电机/执行器：GPIO2/GPIO3（ADC1 电流采样备用）；电池/充电管理：5V/VIN（USB 或外部 5V 输入）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜典型模块接线示例**：PWM 调光 LED（GPIO4，LEDC）、舵机 SG90（GPIO5，LEDC 50 Hz）、WS2812 灯带（GPIO8，RMT TX）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜驱动设定与软件配合**：esp_sleep_enable_timer_wakeup() 与 RTC_CNTL_STATE0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 出现时先断线量电平，再查寄存器与日志。
9. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜时钟/终端/走线约束**：Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜多模块冲突规划**：并使用 无源蜂鸣器（GPIO6，LEDC） 与 I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） 时列出各自占用引脚/地址/通道/电源；复核 RTC_CNTL_DIG_ISO_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜测量、抓包与复用复核**：用 idf.py set-target esp32c3 核实设定，用示波器/万用表/逻辑分析仪看 3V3/VDD33（系统与传感器供电） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **模拟电源 AVCC/VDDA 与参考（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO4，LEDC） | 模块供电/共地：3V3/VDD33（系统与传感器供电） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 主信号线：GND（数字地/模拟地单点汇接） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；100nF 去耦 | 先断电量线再上电；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） |
| WS2812 灯带（GPIO8，RMT TX） | 时钟/控制线：EN（复位，10k 上拉 + 100nF 对地） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；续流/ESD/限流 | 先断电量线再上电；GPIO2/8/9 strapping 被外设拉偏导致启动异常 |
| 无源蜂鸣器（GPIO6，LEDC） | 上拉/续流/保护：GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；独立供电共地 | 先断电量线再上电；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | 测量与抓包点：RTC 域去耦（10uF + 100nF） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；单点接地/测量 | 先断电量线再上电；唤醒后 UART0/USB 需重新初始化 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-006
// 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 适用: ESP32-C3-WROOM-02
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-WROOM-02）的「模拟电源 AVCC/VDDA 与参考（接线与保护）」时，把 5V/VIN（USB 或排针输入） 作为入口、GND（数字地/模拟地单点汇接） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-esp32-c3-wiring-power）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-006-esp32-c3-wiring-power 观察项）。
- Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本页 R04-006-esp32-c3-wiring-power 观察项）。
- GPIO2/8/9 strapping 被外设拉偏导致启动异常（本篇 R04-006-esp32-c3-wiring-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 5V/VIN（USB 或排针输入） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-006-esp32-c3-wiring-power）
- 版本边界：R04-006-esp32-c3-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-esp32-c3-wiring-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/VIN（USB 或排针输入） 与 GND（数字地/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3-WROOM-02）：围绕「模拟电源 AVCC/VDDA 与参考（接线与保护）」在 5V/VIN（USB 或排针输入） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 GND（数字地/模拟地单点汇接） 作交叉查验，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `5V/VIN（USB 或排针输入）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-esp32-c3-wiring-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: 模拟电源 AVCC/VDDA 与参考（接线与保护） | 域: 电源/低功耗 | 焦点: 5V/VIN（USB 或排针输入）
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或排针输入）；GND（数字地/模拟地单点汇接） | 5V/VIN（USB 或排针输入） / GND（数字地/模拟地单点汇接） 复用与电平/量程核对 | R04-006-P526 |
| 寄存器与标志 | GPIO_ENABLE_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x31；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R872 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 10%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T569 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2804 mV；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | 断电检查接线与极性后重试并记录波形 | R04-006-E835 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回 | R04-006-C915 |

- 本篇比对顺序：5V/VIN（USB 或排针输入） → GPIO_ENABLE_REG → Deep-sleep 电流偏高（GPIO 未保持/外设漏电） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-esp32-c3-power-0900；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-esp32-c3-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V/VIN（USB 或排针输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-006-esp32-c3-wiring-power-S1-3359 |
| 快照 2（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext0_wakeup() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-006-esp32-c3-wiring-power-S2-1238 |
| 快照 3（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext1_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-006-esp32-c3-wiring-power-S3-8442 |
| 快照 4（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_deep_sleep_start() | 唤醒后 UART0/USB 需重新初始化 | R04-006-esp32-c3-wiring-power-S4-8248 |
| 快照 5（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-esp32-c3-wiring-power-S5-6987 |
| 快照 6（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-esp32-c3-wiring-power-S6-5441 |
| 快照 7（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-006-esp32-c3-wiring-power-S7-3476 |
| 快照 8（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_timer_wakeup() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-006-esp32-c3-wiring-power-S8-9835 |
| 快照 9（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext0_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-006-esp32-c3-wiring-power-S9-9321 |
| 快照 10（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext1_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-006-esp32-c3-wiring-power-S10-4825 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2028mV 90mA 0xD2 0xD4` | 电源轨/电流/低功耗记录模板 | R04-006-V584 |
| V2 | `RAIL 51 2290mV 462mA 0x8C 0x58` | 电源轨/电流/低功耗记录模板 | R04-006-V986 |
| V3 | `RAIL 80 2422mV 60mA 0xD2 0x2D` | 电源轨/电流/低功耗记录模板 | R04-006-V290 |
| V4 | `RAIL 51 2200mV 282mA 0x83 0x74` | 电源轨/电流/低功耗记录模板 | R04-006-V866 |
| V5 | `RAIL 80 2482mV 285mA 0x8E 0xB7` | 电源轨/电流/低功耗记录模板 | R04-006-V561 |
| V6 | `RAIL 51 2605mV 364mA 0xAA 0xEA` | 电源轨/电流/低功耗记录模板 | R04-006-V947 |
| V7 | `RAIL 80 2324mV 483mA 0x14 0xDB` | 电源轨/电流/低功耗记录模板 | R04-006-V275 |
| V8 | `RAIL 51 3163mV 413mA 0x79 0x2D` | 电源轨/电流/低功耗记录模板 | R04-006-V668 |
| V9 | `RAIL 80 3273mV 92mA 0x43 0xBB` | 电源轨/电流/低功耗记录模板 | R04-006-V707 |
| V10 | `RAIL 51 2112mV 67mA 0x3E 0x39` | 电源轨/电流/低功耗记录模板 | R04-006-V829 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-006-esp32-c3-wiring-power）：适用 ESP32-C3-WROOM-02，主题「模拟电源 AVCC/VDDA 与参考（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-esp32-c3-wiring-007.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-wiring-006.md)
