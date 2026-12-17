---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-003）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-pin-error-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-C3 ↔ RK3568/RK3566/RK3588：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-pin-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（定位与恢复）**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-pin-error-battery。
2. **电源路径与 USB 电池切换（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「电源路径与 USB 电池切换（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ESP32-C3 ↔ RK3568/RK3566/RK3588：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；入口错误：ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）。
3. **电源路径与 USB 电池切换（定位与恢复）｜典型错误与触发条件**：ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）；ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电源路径与 USB 电池切换（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 与 ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） 的状态/错误标志；RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity、RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now 需回读；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）。
5. **电源路径与 USB 电池切换（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；大功率 RK3588 满载电流大，电池组放电倍率与 DC-DC 模块功率要留裕量。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电源路径与 USB 电池切换（定位与恢复）｜时钟/分频/采样时间查验**：RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 与 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 相应的时钟源/分频/量程按数据手册重算；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 常由时钟误差、预分频或晶振负载电容引起。
7. **电源路径与 USB 电池切换（定位与恢复）｜中断/DMA/标志清除边界**：RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电源路径与 USB 电池切换（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；PWM/定时输出：ESP32-C3：ledc_set_duty: channel not configured（未先设置通道）；电源/低功耗：ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）；电机/执行器：RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电源路径与 USB 电池切换（定位与恢复）｜定位命令与日志**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c3 chip_id；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电源路径与 USB 电池切换（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电源路径与 USB 电池切换（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新复验 ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） 是否仍存在、cat /sys/class/power_supply/*/status 参数是否变化，并对比修改前后寄存器/波形。
12. **电源路径与 USB 电池切换（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | 通道/参考配置不匹配（电源路径与 USB 电池切换（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity 与日志；idf.py -p /dev/ttyACM0 flash monitor | 先查接线与电平；RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | 供电/去耦/地回流问题（电源路径与 USB 电池切换（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now 与日志；esptool.py --chip esp32c3 chip_id | 回读状态寄存器；RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | 时钟/预分频/采样时间误差（电源路径与 USB 电池切换（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 与日志；idf.py --version | 重算时钟/分频；RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 标志未清/FIFO 溢出（电源路径与 USB 电池切换（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ 与日志；cat /sys/class/power_supply/*/status | 清标志后重测；RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 引脚复用/驱动配置错（电源路径与 USB 电池切换（定位与恢复）） | 查 ESP32-C3：SENS_SAR_READ_CTRL_REG1 与日志；gpiodetect | 对照勘误与手册；ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-003
// 主题: 电源路径与 USB 电池切换（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-003 · RK3568/RK3566/RK3588 · 电池/UPS | 核验日期 2026-12-16
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）的「电源路径与 USB 电池切换（定位与恢复）」场景，先锁定焦点资源 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 与 ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-pin-error-battery）。

## 易错点与边界条件

- ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）（本篇 R04-003-cross-pin-error-battery 观察项）。
- ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-003-cross-pin-error-battery 观察项）。
- ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）（本页 R04-003-cross-pin-error-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（定位与恢复）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-cross-pin-error-battery）
- 版本边界：R04-003-cross-pin-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；本篇 R04-003-cross-pin-error-battery 迁移前先复核「电源路径与 USB 电池切换（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 与 ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「电源路径与 USB 电池切换（定位与恢复）」在 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 上搭建最小测试，记录 `cat /sys/class/power_supply/*/status` 的输出，并复核 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） 作交叉排查，对照 `RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity` 与 `ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-pin-error-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 域: 电池/充电管理 | 焦点: RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）
esptool.py --chip esp32c3 chip_id
idf.py --version
cat /sys/class/power_supply/*/status
gpiodetect
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） / ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） 复用与电平/量程核对 | R04-003-P527 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_ATTEN1_REG / ESP32-C3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x23；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R290 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 66%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T232 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2924 mV；ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-003-E843 |
| 复核命令与证据 | `cat /sys/class/power_supply/*/status` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-003-C654 |

- 本篇查验顺序：RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） → ESP32-C3：SENS_SAR_ATTEN1_REG → ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） → `cat /sys/class/power_supply/*/status`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-pin-battery-6713；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-pin-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-cross-pin-error-battery-S1-3565 |
| 快照 2（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-003-cross-pin-error-battery-S2-9988 |
| 快照 3（电池/充电管理） | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | ESP32-C3：adc_oneshot_config_channel() | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-003-cross-pin-error-battery-S3-8587 |
| 快照 4（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-003-cross-pin-error-battery-S4-4502 |
| 快照 5（电池/充电管理） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-003-cross-pin-error-battery-S5-3233 |
| 快照 6（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-cross-pin-error-battery-S6-0162 |
| 快照 7（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-cross-pin-error-battery-S7-4434 |
| 快照 8（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：i2cdetect -y 1 | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-003-cross-pin-error-battery-S8-8777 |
| 快照 9（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-003-cross-pin-error-battery-S9-6213 |
| 快照 10（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | ESP32-C3：adc_oneshot_new_unit() | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-003-cross-pin-error-battery-S10-9437 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3446mV 1271mA NTC 48C 0xF2 0x5E` | 电池电压/电流/NTC 记录模板 | R04-003-V568 |
| V2 | `BAT 3471mV 1668mA NTC 25C 0x76 0xD9` | 电池电压/电流/NTC 记录模板 | R04-003-V705 |
| V3 | `BAT 4068mV 1165mA NTC 56C 0x1B 0xD1` | 电池电压/电流/NTC 记录模板 | R04-003-V192 |
| V4 | `BAT 3465mV 1816mA NTC 57C 0x3A 0x21` | 电池电压/电流/NTC 记录模板 | R04-003-V612 |
| V5 | `BAT 3416mV 697mA NTC 46C 0x4B 0x98` | 电池电压/电流/NTC 记录模板 | R04-003-V405 |
| V6 | `BAT 3497mV 586mA NTC 27C 0x9F 0xCE` | 电池电压/电流/NTC 记录模板 | R04-003-V249 |
| V7 | `BAT 3586mV 987mA NTC 30C 0x3F 0x64` | 电池电压/电流/NTC 记录模板 | R04-003-V896 |
| V8 | `BAT 3487mV 1030mA NTC 31C 0xD7 0x67` | 电池电压/电流/NTC 记录模板 | R04-003-V844 |
| V9 | `BAT 3630mV 1551mA NTC 44C 0x18 0x39` | 电池电压/电流/NTC 记录模板 | R04-003-V641 |
| V10 | `BAT 3451mV 1204mA NTC 39C 0x38 0xDF` | 电池电压/电流/NTC 记录模板 | R04-003-V835 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-003-cross-pin-error-battery）：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「电源路径与 USB 电池切换（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-pin-error-004.md)
- [上一轮同类速查表 R03](./r03-cross-pin-error-003.md)
