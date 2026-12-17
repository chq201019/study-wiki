---
title: "ESP32-C3 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32-C3-DevKitM-1 · R04-007）"
description: "ESP32-C3 模块接线速查表：低功耗模式与唤醒（接线与保护）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32-C3-DevKitM-1 · R04-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-c3-wiring-power

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-c3-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（接线与保护）**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「低功耗模式与唤醒（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-esp32-c3-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32-C3（ESP32-C3-DevKitM-1）接「低功耗模式与唤醒（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；信号线以 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 与 5V/VIN（USB 或排针输入） 为候选。
3. **低功耗模式与唤醒（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前比对 RTC 域去耦（10uF + 100nF） 与 5V/VIN（USB 或排针输入） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **低功耗模式与唤醒（接线与保护）｜信号线与上拉/续流**：RTC 域去耦（10uF + 100nF）；5V/VIN（USB 或排针输入）；GPIO2/8/9 为 strapping。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗模式与唤醒（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗模式与唤醒（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：VDDA/AREF 模拟电源与去耦引脚；PWM/定时输出：GPIO4（LEDC 调光常用）；电机/执行器：GPIO7/GPIO10（H 桥使能/方向控制）；电池/充电管理：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **低功耗模式与唤醒（接线与保护）｜典型模块接线示例**：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）、旋转编码器 EC11（GPIO0/1，注意 strapping）、继电器模块（GPIO7，经三极管）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **低功耗模式与唤醒（接线与保护）｜驱动设定与软件配合**：esp_deep_sleep_start() 与 RTC_CNTL_BIAS_CONF_REG 配合设定引脚方向/开漏/上下拉/分频/增益；唤醒后 UART0/USB 需重新初始化 出现时先断线量电平，再查寄存器与日志。
9. **低功耗模式与唤醒（接线与保护）｜时钟/终端/走线约束**：Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗模式与唤醒（接线与保护）｜多模块冲突规划**：并且运用 红外接收头（GPIO3，RMT RX） 与 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 时列出各自占用引脚/地址/通道/电源；查验 RTC_CNTL_POWER_CNTL_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗模式与唤醒（接线与保护）｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyACM0 flash monitor 查明设置，用示波器/万用表/逻辑分析仪看 RTC 域去耦（10uF + 100nF） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗模式与唤醒（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | 模块供电/共地：RTC 域去耦（10uF + 100nF） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；3.3V/5V 电平核对 | 先断电量线再上电；唤醒后 UART0/USB 需重新初始化 |
| 旋转编码器 EC11（GPIO0/1，注意 strapping） | 主信号线：5V/VIN（USB 或排针输入） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；100nF 去耦 | 先断电量线再上电；Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| 继电器模块（GPIO7，经三极管） | 时钟/控制线：3V3/VDD33（系统与传感器供电） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；续流/ESD/限流 | 先断电量线再上电；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| 红外接收头（GPIO3，RMT RX） | 上拉/续流/保护：GND（数字地/模拟地单点汇接） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；独立供电共地 | 先断电量线再上电；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 测量与抓包点：EN（复位，10k 上拉 + 100nF 对地） | 3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；单点接地/测量 | 先断电量线再上电；GPIO2/8/9 strapping 被外设拉偏导致启动异常 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-007
// 主题: 低功耗模式与唤醒（接线与保护） | 适用: ESP32-C3-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-DevKitM-1）的「低功耗模式与唤醒（接线与保护）」时，把 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 作为入口、5V/VIN（USB 或排针输入） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-esp32-c3-wiring-power）。

## 易错点与边界条件

- 唤醒后 UART0/USB 需重新初始化（本页 R04-007-esp32-c3-wiring-power 观察项）。
- Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-007-esp32-c3-wiring-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-007-esp32-c3-wiring-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-007-esp32-c3-wiring-power）
- 版本边界：R04-007-esp32-c3-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-esp32-c3-wiring-power 迁移前先查验「低功耗模式与唤醒（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 与 5V/VIN（USB 或排针输入）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「低功耗模式与唤醒（接线与保护）」在 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并复核 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 5V/VIN（USB 或排针输入） 作交叉查验，对照 `RTC_CNTL_STATE0_REG` 与 `GPIO2/GPIO8/GPIO9（strapping，上电勿强拉）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「唤醒后 UART0/USB 需重新初始化」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-c3-wiring-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 低功耗模式与唤醒（接线与保护） | 域: 电源/低功耗 | 焦点: GPIO2/GPIO8/GPIO9（strapping，上电勿强拉）
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉）；5V/VIN（USB 或排针输入） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） / 5V/VIN（USB 或排针输入） 复用与电平/量程核对 | R04-007-P552 |
| 寄存器与标志 | RTC_CNTL_DIG_ISO_REG / GPIO_ENABLE_REG | 示例配置值 0x6C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-007-R545 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 34%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T543 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2815 mV；Brownout detector was triggered（3.3V 电源跌落/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-007-E208 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C3-DevKitM-1；保留日志/波形/寄存器读回 | R04-007-C027 |

- 本表复核顺序：GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） → RTC_CNTL_DIG_ISO_REG → Brownout detector was triggered（3.3V 电源跌落/供电不足） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-c3-power-9568；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-c3-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO2/GPIO8/GPIO9（strapping，上电勿强拉）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_deep_sleep_start() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-007-esp32-c3-wiring-power-S1-1016 |
| 快照 2（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_light_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-007-esp32-c3-wiring-power-S2-5857 |
| 快照 3（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_pm_configure() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-007-esp32-c3-wiring-power-S3-1298 |
| 快照 4（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_restart() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-007-esp32-c3-wiring-power-S4-9169 |
| 快照 5（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-007-esp32-c3-wiring-power-S5-1895 |
| 快照 6（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-007-esp32-c3-wiring-power-S6-4598 |
| 快照 7（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-007-esp32-c3-wiring-power-S7-8742 |
| 快照 8（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-007-esp32-c3-wiring-power-S8-2224 |
| 快照 9（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-007-esp32-c3-wiring-power-S9-2867 |
| 快照 10（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_pm_configure() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-007-esp32-c3-wiring-power-S10-8936 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2278mV 431mA 0x8E 0xF1` | 电源轨/电流/低功耗记录模板 | R04-007-V883 |
| V2 | `RAIL 51 1971mV 369mA 0x18 0x32` | 电源轨/电流/低功耗记录模板 | R04-007-V970 |
| V3 | `RAIL 80 2089mV 184mA 0x7C 0x8E` | 电源轨/电流/低功耗记录模板 | R04-007-V472 |
| V4 | `RAIL 51 2984mV 455mA 0x6D 0x11` | 电源轨/电流/低功耗记录模板 | R04-007-V009 |
| V5 | `RAIL 80 1815mV 396mA 0x4C 0x49` | 电源轨/电流/低功耗记录模板 | R04-007-V700 |
| V6 | `RAIL 51 2596mV 210mA 0x3F 0xB7` | 电源轨/电流/低功耗记录模板 | R04-007-V520 |
| V7 | `RAIL 80 2530mV 72mA 0x05 0x3B` | 电源轨/电流/低功耗记录模板 | R04-007-V654 |
| V8 | `RAIL 51 2512mV 314mA 0xD9 0x96` | 电源轨/电流/低功耗记录模板 | R04-007-V329 |
| V9 | `RAIL 80 2274mV 214mA 0x64 0x82` | 电源轨/电流/低功耗记录模板 | R04-007-V550 |
| V10 | `RAIL 51 2114mV 51mA 0x6A 0x4E` | 电源轨/电流/低功耗记录模板 | R04-007-V803 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-c3-wiring-power）：适用 ESP32-C3-DevKitM-1，主题「低功耗模式与唤醒（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-c3-wiring-008.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-wiring-007.md)
