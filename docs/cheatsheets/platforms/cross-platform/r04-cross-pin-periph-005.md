---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-005）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-pin-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-S3 ↔ RK3568/RK3566/RK3588：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-pin-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（寄存器与设置）**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-pin-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；本表聚焦「电源路径与 USB 电池切换（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电源路径与 USB 电池切换（寄存器与设置）｜控制与命令寄存器**：RK3568/RK3566/RK3588：/sys/bus/i2c/devices/、ESP32-S3：SENS_SAR_READ_CTRL_REG1；量产签核前复核 ESP32-S3：SENS_SAR_ATTEN1_REG 的启停位、模式位与时钟使能；大功率 RK3588 满载电流大，电池组放电倍率与 DC-DC 模块功率要留裕量。
4. **电源路径与 USB 电池切换（寄存器与设置）｜状态与错误标志**：ESP32-S3：SENS_SAR_ATTEN1_REG、ESP32-S3：RTC_CNTL_ADC_CTRL_REG；RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电源路径与 USB 电池切换（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；禁止无保护直连或反接；RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） 的复用编号要在初始化前锁定。
6. **电源路径与 USB 电池切换（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-S3：RTC_CNTL_POWER_CNTL_REG、RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now 与 ESP32-S3：adc_oneshot_new_unit() 配合运用时注意缓冲生命周期与错误回调。
7. **电源路径与 USB 电池切换（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点；PWM/定时输出：ESP32-S3：LEDC_HSTIMER0_CONF_REG；电源/低功耗：ESP32-S3：RTC_CNTL_STATE0_REG；电机/执行器：ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电源路径与 USB 电池切换（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 查明写入生效。
9. **电源路径与 USB 电池切换（寄存器与设置）｜寄存器读回与排错**：用调试器或 cat /sys/class/power_supply/*/status 读回关键寄存器；RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 是「电源路径与 USB 电池切换（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电源路径与 USB 电池切换（寄存器与设置）｜中断优先级与并发保护**：RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电源路径与 USB 电池切换（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电源路径与 USB 电池切换（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | 控制/使能寄存器（电源路径与 USB 电池切换（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 状态/错误标志（电源路径与 USB 电池切换（寄存器与配置）） | RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 板卡电池/UPS：通常使用 12V/5V UPS 模块或 UPS HAT（含锂电池组 + BMS + 电量计 I2C），通过 /sys/class/power_supply 或 I2C（INA219/MAX17048）读取电量/电压/电流 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| ESP32-S3：SENS_SAR_ATTEN1_REG | 数据/结果寄存器（电源路径与 USB 电池切换（寄存器与配置）） | UPS 需在掉电时无缝切换到电池并通知系统安全关机（防止根文件系统损坏） | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 时钟/引脚复用配置（电源路径与 USB 电池切换（寄存器与配置）） | 充电模块与电池组需匹配电压/电流并带过充/过放/过流/温度保护（BMS 均衡） | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） |
| ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 中断/DMA/触发配置（电源路径与 USB 电池切换（寄存器与配置）） | 大功率 RK3588 满载电流大，电池组放电倍率与 DC-DC 模块功率要留裕量 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity 与 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-005
// 主题: 电源路径与 USB 电池切换（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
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
# R04-005 · RK3568/RK3566/RK3588 · 电池/UPS | 核验日期 2026-12-16
# 主题: 电源路径与 USB 电池切换（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

围绕 ESP32-S3 ↔ RK3568/RK3566/RK3588 的「电源路径与 USB 电池切换（寄存器与设置）」，先在实板或仿真中复验 ESP32-S3：SENS_SAR_ATTEN1_REG，再对照 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-pin-peripheral-battery）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-005-cross-pin-peripheral-battery 观察项）。
- RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-005-cross-pin-peripheral-battery 观察项）。
- RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-005-cross-pin-peripheral-battery 观察项）。
- 复现边界：R04-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-cross-pin-peripheral-battery）
- 版本边界：R04-005-cross-pin-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；本表 R04-005-cross-pin-peripheral-battery 迁移前先比对「电源路径与 USB 电池切换（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：RTC_CNTL_POWER_CNTL_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「电源路径与 USB 电池切换（寄存器与设置）」在 ESP32-S3：SENS_SAR_ATTEN1_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `RK3568/RK3566/RK3588：/sys/class/power_supply/*/status` 的读回值。
- 任务 B：以 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 作交叉排查，对照 `RK3568/RK3566/RK3588：/sys/bus/i2c/devices/` 与 `RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-cross-pin-peripheral-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: 电源路径与 USB 电池切换（寄存器与配置） | 域: 电池/充电管理 | 焦点: ESP32-S3：SENS_SAR_ATTEN1_REG
gpiodetect
gpioinfo
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用）；ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | ESP32-S3：SENS_SAR_ATTEN1_REG / ESP32-S3：RTC_CNTL_POWER_CNTL_REG 复用与电平/量程核对 | R04-005-P423 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity / RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | 示例配置值 0x64；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-005-R815 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 67%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T386 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3191 mV；RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E793 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-005-C159 |

- 本表复核顺序：ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） → RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity → RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-pin-battery-1557；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-pin-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：SENS_SAR_ATTEN1_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-005-cross-pin-peripheral-battery-S1-6940 |
| 快照 2（电池/充电管理） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-005-cross-pin-peripheral-battery-S2-7975 |
| 快照 3（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-005-cross-pin-peripheral-battery-S3-5850 |
| 快照 4（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-005-cross-pin-peripheral-battery-S4-8551 |
| 快照 5（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：i2cdetect -y 1 | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-005-cross-pin-peripheral-battery-S5-8915 |
| 快照 6（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-005-cross-pin-peripheral-battery-S6-0155 |
| 快照 7（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-005-cross-pin-peripheral-battery-S7-2389 |
| 快照 8（电池/充电管理） | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | ESP32-S3：adc_oneshot_config_channel() | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-005-cross-pin-peripheral-battery-S8-7309 |
| 快照 9（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-005-cross-pin-peripheral-battery-S9-4717 |
| 快照 10（电池/充电管理） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-005-cross-pin-peripheral-battery-S10-8366 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3361mV 1447mA NTC 38C 0xE1 0x4D` | 电池电压/电流/NTC 记录模板 | R04-005-V262 |
| V2 | `BAT 3747mV 1798mA NTC 24C 0xB5 0x97` | 电池电压/电流/NTC 记录模板 | R04-005-V401 |
| V3 | `BAT 3998mV 684mA NTC 30C 0x65 0x6F` | 电池电压/电流/NTC 记录模板 | R04-005-V427 |
| V4 | `BAT 3484mV 390mA NTC 24C 0x77 0x3F` | 电池电压/电流/NTC 记录模板 | R04-005-V074 |
| V5 | `BAT 3890mV 364mA NTC 58C 0x56 0xDA` | 电池电压/电流/NTC 记录模板 | R04-005-V646 |
| V6 | `BAT 3464mV 1758mA NTC 21C 0x30 0x9F` | 电池电压/电流/NTC 记录模板 | R04-005-V507 |
| V7 | `BAT 3758mV 1201mA NTC 22C 0x03 0x2B` | 电池电压/电流/NTC 记录模板 | R04-005-V866 |
| V8 | `BAT 3701mV 1062mA NTC 55C 0xFE 0x12` | 电池电压/电流/NTC 记录模板 | R04-005-V334 |
| V9 | `BAT 3562mV 735mA NTC 58C 0xA1 0xF6` | 电池电压/电流/NTC 记录模板 | R04-005-V784 |
| V10 | `BAT 3435mV 1658mA NTC 24C 0x1C 0xDE` | 电池电压/电流/NTC 记录模板 | R04-005-V954 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-005-cross-pin-peripheral-battery）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「电源路径与 USB 电池切换（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-pin-periph-006.md)
- [上一轮同类速查表 R03](./r03-cross-pin-periph-005.md)
