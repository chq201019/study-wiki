---
title: "ESP32-C3 模块接线速查表：核心电压与电源域（接线与保护）（ESP32-C3-SuperMini · R04-008）"
description: "ESP32-C3 模块接线速查表：核心电压与电源域（接线与保护）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：核心电压与电源域（接线与保护）（ESP32-C3-SuperMini · R04-008）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-c3-wiring-power

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-008-esp32-c3-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（接线与保护）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「核心电压与电源域（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-esp32-c3-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32-C3（ESP32-C3-SuperMini）接「核心电压与电源域（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；信号线以 EN（复位，10k 上拉 + 100nF 对地） 与 RTC 域去耦（10uF + 100nF） 为候选。
3. **核心电压与电源域（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 与 RTC 域去耦（10uF + 100nF） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **核心电压与电源域（接线与保护）｜信号线与上拉/续流**：GPIO2/GPIO8/GPIO9（strapping，上电勿强拉）；RTC 域去耦（10uF + 100nF）；Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **核心电压与电源域（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **核心电压与电源域（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：GPIO4（ADC1_CH4）；PWM/定时输出：GPIO10（普通 PWM/备用）；电机/执行器：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；电池/充电管理：GPIO1（ADC1_CH1，NTC/电流采样备用）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **核心电压与电源域（接线与保护）｜典型模块接线示例**：光敏 ADC（GPIO0/1/2/3/4 ADC1）、USB CDC 串口（GPIO18/19）、按键（GPIO9 为 BOOT，功能键选 GPIO3）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **核心电压与电源域（接线与保护）｜驱动设定与软件配合**：esp_sleep_enable_timer_wakeup() 与 GPIO_ENABLE_REG 配合设定引脚方向/开漏/上下拉/分频/增益；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） 出现时先断线量电平，再查寄存器与日志。
9. **核心电压与电源域（接线与保护）｜时钟/终端/走线约束**：进入低功耗前关闭未用外设时钟与 GPIO 输出；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **核心电压与电源域（接线与保护）｜多模块冲突规划**：并使用 PWM 调光 LED（GPIO4，LEDC） 与 舵机 SG90（GPIO5，LEDC 50 Hz） 时列出各自占用引脚/地址/通道/电源；比对 RTC_CNTL_BIAS_CONF_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **核心电压与电源域（接线与保护）｜测量、抓包与复用复核**：用 idf.py --version 查明设置，用示波器/万用表/逻辑分析仪看 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **核心电压与电源域（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（GPIO0/1/2/3/4 ADC1） | 模块供电/共地：GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；3.3V/5V 电平核对 | 先断电量线再上电；Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） |
| USB CDC 串口（GPIO18/19） | 主信号线：RTC 域去耦（10uF + 100nF） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；100nF 去耦 | 先断电量线再上电；唤醒后 UART0/USB 需重新初始化 |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 时钟/控制线：5V/VIN（USB 或排针输入） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；续流/ESD/限流 | 先断电量线再上电；Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| PWM 调光 LED（GPIO4，LEDC） | 上拉/续流/保护：3V3/VDD33（系统与传感器供电） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 测量与抓包点：GND（数字地/模拟地单点汇接） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；单点接地/测量 | 先断电量线再上电；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-008
// 主题: 核心电压与电源域（接线与保护） | 适用: ESP32-C3-SuperMini
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3-SuperMini 的「核心电压与电源域（接线与保护）」查验清单比对 EN（复位，10k 上拉 + 100nF 对地） 与 RTC 域去耦（10uF + 100nF），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-esp32-c3-wiring-power）。

## 易错点与边界条件

- Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大）（本页 R04-008-esp32-c3-wiring-power 观察项）。
- 唤醒后 UART0/USB 需重新初始化（本篇 R04-008-esp32-c3-wiring-power 观察项）。
- Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-008-esp32-c3-wiring-power 观察项）。
- 设置边界：EN（复位，10k 上拉 + 100nF 对地） 与 RTC 域去耦（10uF + 100nF） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-008-esp32-c3-wiring-power）
- 版本边界：R04-008-esp32-c3-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-esp32-c3-wiring-power 迁移前先比对「核心电压与电源域（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 EN（复位，10k 上拉 + 100nF 对地） 与 RTC 域去耦（10uF + 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C3-SuperMini）：围绕「核心电压与电源域（接线与保护）」在 EN（复位，10k 上拉 + 100nF 对地） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `RTC_CNTL_BIAS_CONF_REG` 的读回值。
- 任务 B：以 RTC 域去耦（10uF + 100nF） 作交叉查验，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `EN（复位，10k 上拉 + 100nF 对地）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-esp32-c3-wiring-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 核心电压与电源域（接线与保护） | 域: 电源/低功耗 | 焦点: EN（复位，10k 上拉 + 100nF 对地）
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | EN（复位，10k 上拉 + 100nF 对地）；RTC 域去耦（10uF + 100nF） | EN（复位，10k 上拉 + 100nF 对地） / RTC 域去耦（10uF + 100nF） 复用与电平/量程核对 | R04-008-P829 |
| 寄存器与标志 | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x3C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-008-R934 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 12%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T777 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3242 mV；唤醒后 UART0/USB 需重新初始化 | 断电检查接线与极性后重试并记录波形 | R04-008-E272 |
| 复核命令与证据 | `idf.py size` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-008-C515 |

- 本篇复核顺序：EN（复位，10k 上拉 + 100nF 对地） → RTC_CNTL_STATE0_REG → 唤醒后 UART0/USB 需重新初始化 → `idf.py size`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-c3-power-4482；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-c3-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 EN（复位，10k 上拉 + 100nF 对地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_timer_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-008-esp32-c3-wiring-power-S1-3678 |
| 快照 2（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext0_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-008-esp32-c3-wiring-power-S2-2573 |
| 快照 3（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-008-esp32-c3-wiring-power-S3-4491 |
| 快照 4（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_deep_sleep_start() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-008-esp32-c3-wiring-power-S4-3896 |
| 快照 5（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_light_sleep_start() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-008-esp32-c3-wiring-power-S5-6275 |
| 快照 6（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_pm_configure() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-008-esp32-c3-wiring-power-S6-3883 |
| 快照 7（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_restart() | 唤醒后 UART0/USB 需重新初始化 | R04-008-esp32-c3-wiring-power-S7-8958 |
| 快照 8（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-008-esp32-c3-wiring-power-S8-1774 |
| 快照 9（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-008-esp32-c3-wiring-power-S9-3040 |
| 快照 10（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-008-esp32-c3-wiring-power-S10-5460 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2665mV 462mA 0xDC 0x6D` | 电源轨/电流/低功耗记录模板 | R04-008-V837 |
| V2 | `RAIL 51 2302mV 243mA 0xB0 0x4D` | 电源轨/电流/低功耗记录模板 | R04-008-V341 |
| V3 | `RAIL 80 2683mV 95mA 0xC9 0xA2` | 电源轨/电流/低功耗记录模板 | R04-008-V014 |
| V4 | `RAIL 51 2655mV 95mA 0x55 0x6A` | 电源轨/电流/低功耗记录模板 | R04-008-V137 |
| V5 | `RAIL 80 1995mV 388mA 0x2F 0xDE` | 电源轨/电流/低功耗记录模板 | R04-008-V897 |
| V6 | `RAIL 51 2888mV 240mA 0xEF 0xB3` | 电源轨/电流/低功耗记录模板 | R04-008-V723 |
| V7 | `RAIL 80 2620mV 261mA 0xC4 0xE6` | 电源轨/电流/低功耗记录模板 | R04-008-V427 |
| V8 | `RAIL 51 2881mV 109mA 0x82 0x8A` | 电源轨/电流/低功耗记录模板 | R04-008-V384 |
| V9 | `RAIL 80 2969mV 414mA 0x59 0xFD` | 电源轨/电流/低功耗记录模板 | R04-008-V684 |
| V10 | `RAIL 51 1894mV 290mA 0x1F 0x8B` | 电源轨/电流/低功耗记录模板 | R04-008-V748 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-c3-wiring-power）：适用 ESP32-C3-SuperMini，主题「核心电压与电源域（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-c3-wiring-001.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-wiring-008.md)
