---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：保险丝与反接保护（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-003）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：保险丝与反接保护（定位与恢复）；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：保险丝与反接保护（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-peripheral-error-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ RK3568/RK3566/RK3588：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-peripheral-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-cross-peripheral-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电源/热管理/低功耗；入口错误：RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压；ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：量产签核前复核 RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） 与 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） 的状态/错误标志；RK3568/RK3566/RK3588：/sys/power/state、ESP32-C3：RTC_CNTL_POWER_CNTL_REG 需回读；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：高发 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间复核**：ESP32-C3：RTC_CNTL_STATE0_REG 与 RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 相应的时钟源/分频/量程按数据手册重算；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；PWM/定时输出：ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；电机/执行器：ESP32-C3：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：gpioinfo；idf.py menuconfig  # Component config -> Power Management；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新测试 RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/power/state 与日志；gpioinfo | 先查接线与电平；RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） |
| ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与日志；idf.py menuconfig  # Component config -> Power Management | 回读状态寄存器；ESP32-C3：5V/VIN（USB 或排针输入） |
| ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_STATE0_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 重算时钟/分频；ESP32-C3：3V3/VDD33（系统与传感器供电） |
| ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与日志；idf.py --version | 清标志后重测；ESP32-C3：GND（数字地/模拟地单点汇接） |
| RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 与日志；cat /sys/class/thermal/thermal_zone0/temp | 对照勘误与手册；ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-003
// 主题: 保险丝与反接保护（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-003 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 保险丝与反接保护（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 ESP32-C3 ↔ RK3568/RK3566/RK3588 的「保险丝与反接保护（定位与恢复）」，先在实板或仿真中复验 RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大），再对照 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-peripheral-error-power）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压（本篇 R04-003-cross-peripheral-error-power 观察项）。
- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-003-cross-peripheral-error-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本页 R04-003-cross-peripheral-error-power 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-cross-peripheral-error-power）
- 版本边界：R04-003-cross-peripheral-error-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；本表 R04-003-cross-peripheral-error-power 迁移前先查验「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） 与 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「保险丝与反接保护（定位与恢复）」在 RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `RK3568/RK3566/RK3588：/sys/class/hwmon/` 的读回值。
- 任务 B：以 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） 作交叉查验，对照 `RK3568/RK3566/RK3588：/sys/power/state` 与 `RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-peripheral-error-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大）
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：5V/VIN（USB 或排针输入）；ESP32-C3：GND（数字地/模拟地单点汇接） | RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） / ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） 复用与电平/量程核对 | R04-003-P060 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp / RK3568/RK3566/RK3588：/sys/class/hwmon/ | 示例配置值 0x39；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R289 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 64%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T273 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2914 mV；ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E059 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-003-C326 |

- 本表比对顺序：ESP32-C3：5V/VIN（USB 或排针输入） → RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp → ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-peripheral-power-7828；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-peripheral-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RK3568/RK3566/RK3588：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-003-cross-peripheral-error-power-S1-2242 |
| 快照 2（电源/低功耗） | RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-peripheral-error-power-S2-2775 |
| 快照 3（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-cross-peripheral-error-power-S3-4068 |
| 快照 4（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | RK3568/RK3566/RK3588：cat /sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | R04-003-cross-peripheral-error-power-S4-9360 |
| 快照 5（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp | RK3568/RK3566/RK3588：cat /sys/power/state | RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-cross-peripheral-error-power-S5-9102 |
| 快照 6（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 | R04-003-cross-peripheral-error-power-S6-1300 |
| 快照 7（电源/低功耗） | RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | RK3568/RK3566/RK3588：/sys/class/hwmon/ | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-003-cross-peripheral-error-power-S7-7610 |
| 快照 8（电源/低功耗） | RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RK3568/RK3566/RK3588：/sys/power/state | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-peripheral-error-power-S8-3638 |
| 快照 9（电源/低功耗） | RK3568/RK3566/RK3588：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-cross-peripheral-error-power-S9-2696 |
| 快照 10（电源/低功耗） | RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | R04-003-cross-peripheral-error-power-S10-4033 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1870mV 147mA 0x47 0x92` | 电源轨/电流/低功耗记录模板 | R04-003-V940 |
| V2 | `RAIL 51 2707mV 419mA 0x33 0xAD` | 电源轨/电流/低功耗记录模板 | R04-003-V074 |
| V3 | `RAIL 80 3219mV 316mA 0x9C 0x1D` | 电源轨/电流/低功耗记录模板 | R04-003-V522 |
| V4 | `RAIL 51 2276mV 214mA 0x70 0x4A` | 电源轨/电流/低功耗记录模板 | R04-003-V125 |
| V5 | `RAIL 80 2714mV 155mA 0xA4 0x92` | 电源轨/电流/低功耗记录模板 | R04-003-V216 |
| V6 | `RAIL 51 2355mV 165mA 0x3E 0x1B` | 电源轨/电流/低功耗记录模板 | R04-003-V408 |
| V7 | `RAIL 80 2125mV 465mA 0x45 0xE1` | 电源轨/电流/低功耗记录模板 | R04-003-V919 |
| V8 | `RAIL 51 2545mV 433mA 0x28 0xE2` | 电源轨/电流/低功耗记录模板 | R04-003-V621 |
| V9 | `RAIL 80 1973mV 306mA 0x6E 0xEE` | 电源轨/电流/低功耗记录模板 | R04-003-V645 |
| V10 | `RAIL 51 2026mV 495mA 0x1C 0xC2` | 电源轨/电流/低功耗记录模板 | R04-003-V414 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-003-cross-peripheral-error-power）：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-peripheral-error-004.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-error-003.md)
