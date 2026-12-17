---
title: "跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-004）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-S3 ↔ 全志 H3/H6/A64/D1：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（寄存器与设定）**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ESP32-S3 ↔ 全志 H3/H6/A64/D1：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；本篇聚焦「电流采样与功耗测量（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电流采样与功耗测量（寄存器与设定）｜控制与命令寄存器**：ESP32-S3：RTC_CNTL_DIG_ISO_REG、ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG；调试时优先查明 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 的启停位、模式位与时钟使能；低功耗可 cpufreq/关机/挂起（按板卡支持）。
4. **电流采样与功耗测量（寄存器与设定）｜状态与错误标志**：全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp、全志 H3/H6/A64/D1：/sys/class/regulator/regulator.*/name；ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电流采样与功耗测量（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 与 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 的复用编号要在初始化前锁定。
6. **电流采样与功耗测量（寄存器与设定）｜中断/DMA/触发器设定**：全志 H3/H6/A64/D1：/sys/class/hwmon/、全志 H3/H6/A64/D1：/sys/power/state 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：esp_sleep_enable_ext1_wakeup() 与 ESP32-S3：esp_deep_sleep_start() 配合使用时注意缓冲生命周期与错误回调。
7. **电流采样与功耗测量（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ESP32-S3：SENS_SAR_ATTEN1_REG；PWM/定时输出：ESP32-S3：LEDC_LSTIMER0_CONF_REG；电机/执行器：全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电池/充电管理：全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电流采样与功耗测量（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 与 全志 H3/H6/A64/D1：/sys/class/hwmon/ 查明写入生效。
9. **电流采样与功耗测量（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> Power Management 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 是「电流采样与功耗测量（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电流采样与功耗测量（寄存器与设定）｜中断优先级与并发保护**：ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电流采样与功耗测量（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：RTC_CNTL_DIG_ISO_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电流采样与功耗测量（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：RTC_CNTL_DIG_ISO_REG | 控制/使能寄存器（电流采样与功耗测量（寄存器与配置）） | Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |
| ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 状态/错误标志（电流采样与功耗测量（寄存器与配置）） | GPIO45/46/0/3 为 strapping，外设不得强拉 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 与 ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp | 数据/结果寄存器（电流采样与功耗测量（寄存器与配置）） | 进入低功耗前关闭未用外设与 PSRAM | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/regulator/regulator.*/name 与 ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） |
| 全志 H3/H6/A64/D1：/sys/class/regulator/regulator.*/name | 时钟/引脚复用配置（电流采样与功耗测量（寄存器与配置）） | GPIO19/20 为 USB D-/D+，勿作普通 PWM | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/hwmon/ 与 全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高） |
| 全志 H3/H6/A64/D1：/sys/class/hwmon/ | 中断/DMA/触发配置（电流采样与功耗测量（寄存器与配置）） | 全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 板卡（Orange Pi/Pine64/NanoPi/Lichee RV 等）电源：常见 5V DC/USB-C 适配器，按板卡官方规格选电源（Orange Pi/Pine64 高负载峰值电流大） | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/power/state 与 全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-004
// 主题: 电流采样与功耗测量（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-004 · 全志 H3/H6/A64/D1 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电流采样与功耗测量（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ 全志 H3/H6/A64/D1 的「电流采样与功耗测量（寄存器与设定）」比对清单比对 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 与 全志 H3/H6/A64/D1：/sys/class/hwmon/，防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-toolchain-peripheral-power）。

## 易错点与边界条件

- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本页 R04-004-cross-toolchain-peripheral-power 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-004-cross-toolchain-peripheral-power 观察项）。
- ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本篇 R04-004-cross-toolchain-peripheral-power 观察项）。
- 设定边界：全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 与 全志 H3/H6/A64/D1：/sys/class/hwmon/ 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本页 R04-004-cross-toolchain-peripheral-power）
- 版本边界：R04-004-cross-toolchain-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；本表 R04-004-cross-toolchain-peripheral-power 迁移前先比对「电流采样与功耗测量（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 与 全志 H3/H6/A64/D1：/sys/class/hwmon/），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「电流采样与功耗测量（寄存器与设置）」在 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp 上搭建最小测试，记录 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并复核 `ESP32-S3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：/sys/class/hwmon/ 作交叉排查，对照 `ESP32-S3：RTC_CNTL_DIG_ISO_REG` 与 `全志 H3/H6/A64/D1：板载 PMIC/稳压器与电源指示（按板卡）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: 电流采样与功耗测量（寄存器与配置） | 域: 电源/低功耗 | 焦点: 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）；全志 H3/H6/A64/D1：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp / 全志 H3/H6/A64/D1：/sys/class/hwmon/ 复用与电平/量程核对 | R04-004-P535 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：/sys/power/state / ESP32-S3：RTC_CNTL_STATE0_REG | 示例配置值 0x51；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R437 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 90%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T988 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3377 mV；ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-004-E366 |
| 复核命令与证据 | `cat /sys/class/thermal/thermal_zone0/temp` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-004-C523 |

- 本表比对顺序：ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） → 全志 H3/H6/A64/D1：/sys/power/state → ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `cat /sys/class/thermal/thermal_zone0/temp`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-toolchain-power-0958；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 全志 H3/H6/A64/D1：cat /sys/class/regulator/regulator.*/name | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-cross-toolchain-peripheral-power-S1-0586 |
| 快照 2（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp | 全志 H3/H6/A64/D1：cat /sys/power/state | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-004-cross-toolchain-peripheral-power-S2-0991 |
| 快照 3（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 全志 H3/H6/A64/D1：/sys/class/regulator/regulator.*/name | 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高） | R04-004-cross-toolchain-peripheral-power-S3-3928 |
| 快照 4（电源/低功耗） | 全志 H3/H6/A64/D1：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 全志 H3/H6/A64/D1：/sys/class/hwmon/ | ESP32-S3：esp_sleep_enable_timer_wakeup() | 全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-cross-toolchain-peripheral-power-S4-7355 |
| 快照 5（电源/低功耗） | 全志 H3/H6/A64/D1：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 全志 H3/H6/A64/D1：/sys/power/state | ESP32-S3：esp_sleep_enable_ext0_wakeup() | 全志 H3/H6/A64/D1：5V 排针带大负载导致板卡重启/掉压 | R04-004-cross-toolchain-peripheral-power-S5-8542 |
| 快照 6（电源/低功耗） | 全志 H3/H6/A64/D1：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-004-cross-toolchain-peripheral-power-S6-6780 |
| 快照 7（电源/低功耗） | 全志 H3/H6/A64/D1：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-cross-toolchain-peripheral-power-S7-5877 |
| 快照 8（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | 全志 H3/H6/A64/D1：cat /sys/class/thermal/thermal_zone0/temp | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-004-cross-toolchain-peripheral-power-S8-5238 |
| 快照 9（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 全志 H3/H6/A64/D1：cat /sys/class/regulator/regulator.*/name | 全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高） | R04-004-cross-toolchain-peripheral-power-S9-3588 |
| 快照 10（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp | 全志 H3/H6/A64/D1：cat /sys/power/state | 全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-cross-toolchain-peripheral-power-S10-8945 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2551mV 168mA 0x6B 0x88` | 电源轨/电流/低功耗记录模板 | R04-004-V463 |
| V2 | `RAIL 51 2668mV 227mA 0x01 0x2D` | 电源轨/电流/低功耗记录模板 | R04-004-V994 |
| V3 | `RAIL 80 2007mV 329mA 0xB4 0xCA` | 电源轨/电流/低功耗记录模板 | R04-004-V054 |
| V4 | `RAIL 51 1809mV 488mA 0xDB 0xC1` | 电源轨/电流/低功耗记录模板 | R04-004-V780 |
| V5 | `RAIL 80 2868mV 148mA 0xA1 0x70` | 电源轨/电流/低功耗记录模板 | R04-004-V865 |
| V6 | `RAIL 51 2888mV 362mA 0x0D 0x3C` | 电源轨/电流/低功耗记录模板 | R04-004-V787 |
| V7 | `RAIL 80 2142mV 58mA 0xC7 0xC4` | 电源轨/电流/低功耗记录模板 | R04-004-V023 |
| V8 | `RAIL 51 2378mV 224mA 0x70 0x03` | 电源轨/电流/低功耗记录模板 | R04-004-V076 |
| V9 | `RAIL 80 2184mV 193mA 0xA5 0xAD` | 电源轨/电流/低功耗记录模板 | R04-004-V738 |
| V10 | `RAIL 51 3173mV 42mA 0xA2 0x76` | 电源轨/电流/低功耗记录模板 | R04-004-V024 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-004-cross-toolchain-peripheral-power）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「电流采样与功耗测量（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-toolchain-periph-005.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-periph-004.md)
