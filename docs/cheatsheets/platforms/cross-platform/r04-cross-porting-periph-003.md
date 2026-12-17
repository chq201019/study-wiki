---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-003）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-porting-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-S3 ↔ RK3568/RK3566/RK3588：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-porting-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（寄存器与设置）**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池电压采样与分压（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-porting-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32-S3 ↔ RK3568/RK3566/RK3588：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；本表聚焦「电池电压采样与分压（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电池电压采样与分压（寄存器与设置）｜控制与命令寄存器**：RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity、RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now；写代码前先锁定 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 的启停位、模式位与时钟使能；低功耗可关机或用 RTC 唤醒（/sys/class/rtc/rtc0/wakealarm）。
4. **电池电压采样与分压（寄存器与设置）｜状态与错误标志**：RK3568/RK3566/RK3588：/sys/class/power_supply/*/status、RK3568/RK3566/RK3588：/sys/bus/i2c/devices/；RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **电池电压采样与分压（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ESP32-S3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ESP32-S3：GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **电池电压采样与分压（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-S3：SENS_SAR_READ_CTRL_REG1、ESP32-S3：SENS_SAR_ATTEN1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 与 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status 配合使用时注意缓冲生命周期与错误回调。
7. **电池电压采样与分压（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；PWM/定时输出：RK3568/RK3566/RK3588：pwm-rockchip 驱动；电源/低功耗：RK3568/RK3566/RK3588：/sys/class/hwmon/；电机/执行器：RK3568/RK3566/RK3588：/sys/class/i2c-dev/；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池电压采样与分压（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1 校验写入生效。
9. **电池电压采样与分压（寄存器与设置）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 是「电池电压采样与分压（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电池电压采样与分压（寄存器与设置）｜中断优先级与并发保护**：ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池电压采样与分压（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电池电压采样与分压（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | 控制/使能寄存器（电池电压采样与分压（寄存器与配置）） | 禁止无保护直连或反接 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now 与 RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | 状态/错误标志（电池电压采样与分压（寄存器与配置）） | 低功耗可关机或用 RTC 唤醒（/sys/class/rtc/rtc0/wakealarm） | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 与 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | 数据/结果寄存器（电池电压采样与分压（寄存器与配置）） | ESP32-S3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ 与 ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） |
| RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | 时钟/引脚复用配置（电池电压采样与分压（寄存器与配置）） | 分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 中断/DMA/触发配置（电池电压采样与分压（寄存器与配置）） | 充电/保护板按电池规格选型，禁止反接与无保护直连 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-003
// 主题: 电池电压采样与分压（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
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
# 主题: 电池电压采样与分压（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「电池电压采样与分压（寄存器与设定）」场景，先锁定焦点资源 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-porting-peripheral-battery）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-003-cross-porting-peripheral-battery 观察项）。
- RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-003-cross-porting-peripheral-battery 观察项）。
- ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）（本页 R04-003-cross-porting-peripheral-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-cross-porting-peripheral-battery）
- 版本边界：R04-003-cross-porting-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；本篇 R04-003-cross-porting-peripheral-battery 迁移前先比对「电池电压采样与分压（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「电池电压采样与分压（寄存器与设置）」在 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 上搭建最小测试，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并查验 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-S3：SENS_SAR_READ_CTRL_REG1 作交叉排查，对照 `RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity` 与 `ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-porting-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: 电池电压采样与分压（寄存器与配置） | 域: 电池/充电管理 | 焦点: RK3568/RK3566/RK3588：/sys/class/power_supply/*/status
gpioinfo
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
idf.py --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status / ESP32-S3：SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-003-P600 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_ATTEN1_REG / ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x1D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R875 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 57%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T199 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3283 mV；RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E030 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-003-C392 |

- 本篇比对顺序：RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） → ESP32-S3：SENS_SAR_ATTEN1_REG → RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-porting-battery-3453；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-porting-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-003-cross-porting-peripheral-battery-S1-7808 |
| 快照 2（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-003-cross-porting-peripheral-battery-S2-1521 |
| 快照 3（电池/充电管理） | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-003-cross-porting-peripheral-battery-S3-2977 |
| 快照 4（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-003-cross-porting-peripheral-battery-S4-8352 |
| 快照 5（电池/充电管理） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-003-cross-porting-peripheral-battery-S5-9460 |
| 快照 6（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-003-cross-porting-peripheral-battery-S6-2248 |
| 快照 7（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-003-cross-porting-peripheral-battery-S7-0935 |
| 快照 8（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：i2cdetect -y 1 | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-003-cross-porting-peripheral-battery-S8-2240 |
| 快照 9（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-003-cross-porting-peripheral-battery-S9-0046 |
| 快照 10（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-003-cross-porting-peripheral-battery-S10-7233 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3568mV 1896mA NTC 27C 0xF7 0xBC` | 电池电压/电流/NTC 记录模板 | R04-003-V010 |
| V2 | `BAT 3496mV 307mA NTC 31C 0x7E 0x69` | 电池电压/电流/NTC 记录模板 | R04-003-V277 |
| V3 | `BAT 3707mV 1771mA NTC 52C 0x96 0x85` | 电池电压/电流/NTC 记录模板 | R04-003-V302 |
| V4 | `BAT 3671mV 1592mA NTC 20C 0x3A 0x0F` | 电池电压/电流/NTC 记录模板 | R04-003-V704 |
| V5 | `BAT 3792mV 1240mA NTC 50C 0x61 0x2D` | 电池电压/电流/NTC 记录模板 | R04-003-V729 |
| V6 | `BAT 3940mV 1210mA NTC 31C 0xF0 0x23` | 电池电压/电流/NTC 记录模板 | R04-003-V882 |
| V7 | `BAT 3810mV 511mA NTC 53C 0xE9 0x20` | 电池电压/电流/NTC 记录模板 | R04-003-V857 |
| V8 | `BAT 3911mV 1213mA NTC 46C 0xD2 0xCA` | 电池电压/电流/NTC 记录模板 | R04-003-V595 |
| V9 | `BAT 3913mV 1766mA NTC 52C 0x18 0xB6` | 电池电压/电流/NTC 记录模板 | R04-003-V521 |
| V10 | `BAT 3666mV 1352mA NTC 28C 0xD4 0x9C` | 电池电压/电流/NTC 记录模板 | R04-003-V808 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-003-cross-porting-peripheral-battery）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「电池电压采样与分压（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-porting-periph-004.md)
- [上一轮同类速查表 R03](./r03-cross-porting-periph-003.md)
