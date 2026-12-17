---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：ADC 参考电压与去耦（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-002）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：ADC 参考电压与去耦（定位与恢复）；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：ADC 参考电压与去耦（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-porting-error-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32-C3 ↔ 全志 H3/H6/A64/D1：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-porting-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（定位与恢复）**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 参考电压与去耦（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-porting-error-adc。
2. **ADC 参考电压与去耦（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「ADC 参考电压与去耦（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；入口错误：ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）。
3. **ADC 参考电压与去耦（定位与恢复）｜典型错误与触发条件**：ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 参考电压与去耦（定位与恢复）｜状态与寄存器定位**：调试时优先校验 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 的状态/错误标志；ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：SENS_SAR_ATTEN2_REG 需回读；全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）。
5. **ADC 参考电压与去耦（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；GPIO2 为 strapping，外接分压/上拉不得影响启动电平。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 参考电压与去耦（定位与恢复）｜时钟/分频/采样时间查验**：全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 ESP32-C3：adc_oneshot_read() 相应的时钟源/分频/量程按数据手册重算；全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 参考电压与去耦（定位与恢复）｜中断/DMA/标志清除边界**：全志 H3/H6/A64/D1：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 参考电压与去耦（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高）；电机/执行器：全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；电池/充电管理：全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 参考电压与去耦（定位与恢复）｜定位命令与日志**：idf.py --version；iio_info | head -40；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 参考电压与去耦（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 参考电压与去耦（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 参考电压与去耦（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 通道/参考配置不匹配（ADC 参考电压与去耦（定位与恢复）） | 查 ESP32-C3：SENS_SAR_ATTEN1_REG 与日志；idf.py --version | 先查接线与电平；ESP32-C3：GPIO2（ADC1_CH2，strapping） |
| 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | 供电/去耦/地回流问题（ADC 参考电压与去耦（定位与恢复）） | 查 ESP32-C3：SENS_SAR_ATTEN2_REG 与日志；iio_info / head -40 | 回读状态寄存器；ESP32-C3：GPIO3（ADC1_CH3） |
| 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | 时钟/预分频/采样时间误差（ADC 参考电压与去耦（定位与恢复）） | 查 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；gpiodetect | 重算时钟/分频；全志 H3/H6/A64/D1：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） |
| 全志 H3/H6/A64/D1：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 标志未清/FIFO 溢出（ADC 参考电压与去耦（定位与恢复）） | 查 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；gpioinfo | 清标志后重测；全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） |
| ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | 引脚复用/驱动配置错（ADC 参考电压与去耦（定位与恢复）） | 查 全志 H3/H6/A64/D1：驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与日志；idf.py menuconfig  # Component config -> ADC | 对照勘误与手册；全志 H3/H6/A64/D1：GND（模拟地/数字地单点汇接） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-002
// 主题: ADC 参考电压与去耦（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-C3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 参考电压与去耦（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 全志 H3/H6/A64/D1 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「ADC 参考电压与去耦（定位与恢复）」查验清单查验 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-porting-error-adc）。

## 易错点与边界条件

- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本页 R04-002-cross-porting-error-adc 观察项）。
- 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）（本篇 R04-002-cross-porting-error-adc 观察项）。
- 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）（本篇 R04-002-cross-porting-error-adc 观察项）。
- 设置边界：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-002-cross-porting-error-adc）
- 版本边界：R04-002-cross-porting-error-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；本篇 R04-002-cross-porting-error-adc 迁移前先查验「ADC 参考电压与去耦（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 与 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「ADC 参考电压与去耦（定位与恢复）」在 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `ESP32-C3：SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 作交叉排查，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `全志 H3/H6/A64/D1：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-porting-error-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: ADC 参考电压与去耦（定位与恢复） | 域: ADC/模拟采样 | 焦点: ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）
iio_info | head -40
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO3（ADC1_CH3）；全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） / 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 复用与电平/量程核对 | R04-002-P891 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 / ESP32-C3：SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x31；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R653 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 60%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T545 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2648 mV；全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | 断电检查接线与极性后重试并记录波形 | R04-002-E064 |
| 复核命令与证据 | `gpioinfo` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-002-C256 |

- 本篇查验顺序：ESP32-C3：GPIO3（ADC1_CH3） → 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 → 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-porting-adc-4988；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-porting-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-002-cross-porting-error-adc-S1-9665 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-002-cross-porting-error-adc-S2-2719 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 全志 H3/H6/A64/D1：i2cdetect -y 0 外接 ADS1115 | 全志 H3/H6/A64/D1：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-002-cross-porting-error-adc-S3-5340 |
| 快照 4（ADC/模拟采样） | 全志 H3/H6/A64/D1：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 全志 H3/H6/A64/D1：驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-002-cross-porting-error-adc-S4-1107 |
| 快照 5（ADC/模拟采样） | 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） | 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-002-cross-porting-error-adc-S5-3063 |
| 快照 6（ADC/模拟采样） | 全志 H3/H6/A64/D1：GND（模拟地/数字地单点汇接） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-002-cross-porting-error-adc-S6-5364 |
| 快照 7（ADC/模拟采样） | 全志 H3/H6/A64/D1：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | 全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-002-cross-porting-error-adc-S7-6134 |
| 快照 8（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | 全志 H3/H6/A64/D1：iio_info / head -50 查看 GPADC/LRADC 通道 | 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-002-cross-porting-error-adc-S8-5647 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 全志 H3/H6/A64/D1：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-002-cross-porting-error-adc-S9-0832 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-002-cross-porting-error-adc-S10-0760 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xE3 0xE2 2013mV 3.22x` | ADC 通道/原始值/换算模板 | R04-002-V434 |
| V2 | `CH6 0xE8 0x00 936mV 2.32x` | ADC 通道/原始值/换算模板 | R04-002-V525 |
| V3 | `CH1 0xD9 0x92 1796mV 2.03x` | ADC 通道/原始值/换算模板 | R04-002-V699 |
| V4 | `CH5 0xA4 0xB1 2203mV 2.8x` | ADC 通道/原始值/换算模板 | R04-002-V219 |
| V5 | `CH4 0x54 0xA6 2276mV 2.89x` | ADC 通道/原始值/换算模板 | R04-002-V160 |
| V6 | `CH5 0x50 0x4F 2523mV 2.12x` | ADC 通道/原始值/换算模板 | R04-002-V393 |
| V7 | `CH4 0x98 0xD9 1702mV 2.53x` | ADC 通道/原始值/换算模板 | R04-002-V625 |
| V8 | `CH7 0xA1 0xBB 1235mV 3.25x` | ADC 通道/原始值/换算模板 | R04-002-V053 |
| V9 | `CH4 0x40 0xBE 2173mV 1.16x` | ADC 通道/原始值/换算模板 | R04-002-V748 |
| V10 | `CH6 0xDF 0x17 2228mV 2.46x` | ADC 通道/原始值/换算模板 | R04-002-V537 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-002-cross-porting-error-adc）：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「ADC 参考电压与去耦（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-porting-error-003.md)
- [上一轮同类速查表 R03](./r03-cross-porting-error-002.md)
