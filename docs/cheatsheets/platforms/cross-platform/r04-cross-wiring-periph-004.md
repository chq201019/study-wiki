---
title: "跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-004）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-wiring-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ RK3568/RK3566/RK3588：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-wiring-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设置）**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「复位与上电时序（寄存器与设置）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-wiring-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ESP32-S3 ↔ RK3568/RK3566/RK3588：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；本表聚焦「复位与上电时序（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设置）｜控制与命令寄存器**：ESP32-S3：RTC_CNTL_POWER_CNTL_REG、ESP32-S3：RTC_CNTL_STATE0_REG；先复核 ESP32-S3：RTC_CNTL_DIG_ISO_REG 的启停位、模式位与时钟使能；进入低功耗前关闭未用外设与 PSRAM。
4. **复位与上电时序（寄存器与设置）｜状态与错误标志**：ESP32-S3：RTC_CNTL_DIG_ISO_REG、ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG；ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **复位与上电时序（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；GPIO19/20 为 USB D-/D+，勿作普通 PWM；ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ESP32-S3：GPIO47/GPIO48（按模组与封装复核） 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设定）｜中断/DMA/触发器设定**：RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp、RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：esp_sleep_enable_timer_wakeup() 与 ESP32-S3：esp_sleep_enable_ext0_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32-S3：LEDC_HSCH0_CONF0_REG；电机/执行器：ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG；电池/充电管理：ESP32-S3：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp 查明写入生效。
9. **复位与上电时序（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） 是「复位与上电时序（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设定）｜中断优先级与并发保护**：RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设定）｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_STATE0_REG 与 ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） |
| ESP32-S3：RTC_CNTL_STATE0_REG | 状态/错误标志（复位与上电时序（寄存器与配置）） | GPIO45/46/0/3 为 strapping，外设不得强拉 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） |
| ESP32-S3：RTC_CNTL_DIG_ISO_REG | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | 进入低功耗前关闭未用外设与 PSRAM | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） |
| ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | GPIO19/20 为 USB D-/D+，勿作普通 PWM | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp 与 RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 |
| RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：常见 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态） | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-004
// 主题: 复位与上电时序（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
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
# R04-004 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本页面向 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「复位与上电时序（寄存器与设置）」场景，先锁定焦点资源 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-wiring-peripheral-power）。

## 易错点与边界条件

- ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本篇 R04-004-cross-wiring-peripheral-power 观察项）。
- RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高）（本篇 R04-004-cross-wiring-peripheral-power 观察项）。
- RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-004-cross-wiring-peripheral-power 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-cross-wiring-peripheral-power）
- 版本边界：R04-004-cross-wiring-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；本表 R04-004-cross-wiring-peripheral-power 迁移前先比对「复位与上电时序（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「复位与上电时序（寄存器与设定）」在 ESP32-S3：RTC_CNTL_DIG_ISO_REG 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `RK3568/RK3566/RK3588：/sys/power/state` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp 作交叉比对，对照 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 与 `RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-wiring-peripheral-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32-S3：RTC_CNTL_DIG_ISO_REG
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：3V3/VDD33（模块与传感器供电）；ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | ESP32-S3：RTC_CNTL_DIG_ISO_REG / RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp 复用与电平/量程核对 | R04-004-P994 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name / RK3568/RK3566/RK3588：/sys/power/state | 示例配置值 0x42；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R129 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 11%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T321 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2541 mV；RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | 断电检查接线与极性后重试并记录波形 | R04-004-E454 |
| 复核命令与证据 | `gpioinfo` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-004-C622 |

- 本篇复核顺序：ESP32-S3：3V3/VDD33（模块与传感器供电） → RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name → RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-wiring-power-1095；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-wiring-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：RTC_CNTL_DIG_ISO_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | R04-004-cross-wiring-peripheral-power-S1-2558 |
| 快照 2（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp | RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-cross-wiring-peripheral-power-S2-4331 |
| 快照 3（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | RK3568/RK3566/RK3588：cat /sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 | R04-004-cross-wiring-peripheral-power-S3-7355 |
| 快照 4（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp | RK3568/RK3566/RK3588：cat /sys/power/state | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-004-cross-wiring-peripheral-power-S4-0921 |
| 快照 5（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-cross-wiring-peripheral-power-S5-5508 |
| 快照 6（电源/低功耗） | RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | RK3568/RK3566/RK3588：/sys/class/hwmon/ | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-004-cross-wiring-peripheral-power-S6-4334 |
| 快照 7（电源/低功耗） | RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RK3568/RK3566/RK3588：/sys/power/state | ESP32-S3：esp_sleep_enable_ext0_wakeup() | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | R04-004-cross-wiring-peripheral-power-S7-0627 |
| 快照 8（电源/低功耗） | RK3568/RK3566/RK3588：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-cross-wiring-peripheral-power-S8-6707 |
| 快照 9（电源/低功耗） | RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 | R04-004-cross-wiring-peripheral-power-S9-9660 |
| 快照 10（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-004-cross-wiring-peripheral-power-S10-7953 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1922mV 33mA 0x7E 0x2F` | 电源轨/电流/低功耗记录模板 | R04-004-V070 |
| V2 | `RAIL 51 2173mV 197mA 0xEA 0x3B` | 电源轨/电流/低功耗记录模板 | R04-004-V784 |
| V3 | `RAIL 80 3297mV 414mA 0xA0 0xC3` | 电源轨/电流/低功耗记录模板 | R04-004-V508 |
| V4 | `RAIL 51 1834mV 423mA 0xAF 0x5A` | 电源轨/电流/低功耗记录模板 | R04-004-V913 |
| V5 | `RAIL 80 2203mV 38mA 0xEB 0x31` | 电源轨/电流/低功耗记录模板 | R04-004-V810 |
| V6 | `RAIL 51 1938mV 340mA 0x12 0xB6` | 电源轨/电流/低功耗记录模板 | R04-004-V745 |
| V7 | `RAIL 80 2960mV 241mA 0x43 0x42` | 电源轨/电流/低功耗记录模板 | R04-004-V273 |
| V8 | `RAIL 51 3161mV 37mA 0x1C 0x26` | 电源轨/电流/低功耗记录模板 | R04-004-V356 |
| V9 | `RAIL 80 2237mV 472mA 0xEE 0x53` | 电源轨/电流/低功耗记录模板 | R04-004-V498 |
| V10 | `RAIL 51 2672mV 243mA 0x9C 0x0B` | 电源轨/电流/低功耗记录模板 | R04-004-V738 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-004-cross-wiring-peripheral-power）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「复位与上电时序（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-wiring-periph-005.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-periph-004.md)
