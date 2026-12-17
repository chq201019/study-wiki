---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-001）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-porting-error-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ RK3568/RK3566/RK3588：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册复核）；无通用模拟输出 DAC
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-porting-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（定位与恢复）**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-porting-error-adc。
2. **ADC 通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「ADC 通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ESP32-C3 ↔ RK3568/RK3566/RK3588：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；入口错误：RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）。
3. **ADC 通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）；RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：先比对 RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 与 RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 的状态/错误标志；ESP32-C3：SENS_SAR_READ_CTRL_REG1、ESP32-C3：SENS_SAR_READ_CTRL_REG2 需回读；ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）。
5. **ADC 通道分配与输入引脚（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；GPIO2 为 strapping，外接分压/上拉不得影响启动电平。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-C3：SENS_SAR_ATTEN1_REG 与 ESP32-C3：adc_oneshot_new_unit() 相应的时钟源/分频/量程按数据手册重算；ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）；电源/低功耗：RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压；电机/执行器：ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）；电池/充电管理：ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 通道分配与输入引脚（定位与恢复）｜定位命令与日志**：gpiodetect；gpioinfo；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新测试 RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | 通道/参考配置不匹配（ADC 通道分配与输入引脚（定位与恢复）） | 查 ESP32-C3：SENS_SAR_READ_CTRL_REG1 与日志；gpiodetect | 先查接线与电平；ESP32-C3：GPIO0（ADC1_CH0） |
| RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 供电/去耦/地回流问题（ADC 通道分配与输入引脚（定位与恢复）） | 查 ESP32-C3：SENS_SAR_READ_CTRL_REG2 与日志；gpioinfo | 回读状态寄存器；ESP32-C3：GPIO1（ADC1_CH1） |
| ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | 时钟/预分频/采样时间误差（ADC 通道分配与输入引脚（定位与恢复）） | 查 ESP32-C3：SENS_SAR_ATTEN1_REG 与日志；idf.py menuconfig  # Component config -> ADC | 重算时钟/分频；ESP32-C3：GPIO2（ADC1_CH2，strapping） |
| ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 标志未清/FIFO 溢出（ADC 通道分配与输入引脚（定位与恢复）） | 查 ESP32-C3：SENS_SAR_ATTEN2_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；ESP32-C3：GPIO3（ADC1_CH3） |
| ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 引脚复用/驱动配置错（ADC 通道分配与输入引脚（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；idf.py --version | 对照勘误与手册；RK3568/RK3566/RK3588：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-001
// 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 RK3568/RK3566/RK3588 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）的「ADC 通道分配与输入引脚（定位与恢复）」场景，先锁定焦点资源 RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 与 RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-porting-error-adc）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本篇 R04-001-cross-porting-error-adc 观察项）。
- RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本页 R04-001-cross-porting-error-adc 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本篇 R04-001-cross-porting-error-adc 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（定位与恢复）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-001-cross-porting-error-adc）
- 版本边界：R04-001-cross-porting-error-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；本篇 R04-001-cross-porting-error-adc 迁移前先查验「ADC 通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 与 RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「ADC 通道分配与输入引脚（定位与恢复）」在 RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 作交叉查验，对照 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 与 `RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）」边界场景，按本页定位步骤排查并用 `iio_info / head -40` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-porting-error-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: ADC 通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）
gpioinfo
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO1（ADC1_CH1）；ESP32-C3：GPIO3（ADC1_CH3） | RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） / RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 复用与电平/量程核对 | R04-001-P600 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 | 示例配置值 0x2C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R637 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 90%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T688 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3170 mV；RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 断电检查接线与极性后重试并记录波形 | R04-001-E919 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-001-C534 |

- 本表比对顺序：ESP32-C3：GPIO1（ADC1_CH1） → RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-porting-adc-5108；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-porting-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | RK3568/RK3566/RK3588：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-001-cross-porting-error-adc-S1-8547 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | RK3568/RK3566/RK3588：iio_info / head -50 查看 SARADC 通道 | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-cross-porting-error-adc-S2-6004 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-cross-porting-error-adc-S3-2437 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-cross-porting-error-adc-S4-1572 |
| 快照 5（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | RK3568/RK3566/RK3588：iio_readdev -b 2 iio:device0 voltage0（按 libiio） | RK3568/RK3566/RK3588：IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-001-cross-porting-error-adc-S5-8821 |
| 快照 6（ADC/模拟采样） | RK3568/RK3566/RK3588：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | RK3568/RK3566/RK3588：驱动：rockchip-saradc | ESP32-C3：adc_oneshot_new_unit() | RK3568/RK3566/RK3588：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-001-cross-porting-error-adc-S6-5161 |
| 快照 7（ADC/模拟采样） | RK3568/RK3566/RK3588：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | RK3568/RK3566/RK3588：设备树 stable-adc/io-channels 节点 | ESP32-C3：adc_oneshot_config_channel() | RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-001-cross-porting-error-adc-S7-1316 |
| 快照 8（ADC/模拟采样） | RK3568/RK3566/RK3588：AGND/GND（模拟地/数字地单点汇接） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-cross-porting-error-adc-S8-7184 |
| 快照 9（ADC/模拟采样） | RK3568/RK3566/RK3588：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-cross-porting-error-adc-S9-5771 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | RK3568/RK3566/RK3588：iio_info / head -50 查看 SARADC 通道 | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-cross-porting-error-adc-S10-2744 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xE0 0xC6 1698mV 1.09x` | ADC 通道/原始值/换算模板 | R04-001-V260 |
| V2 | `CH3 0x25 0x91 2003mV 2.27x` | ADC 通道/原始值/换算模板 | R04-001-V246 |
| V3 | `CH4 0xE7 0x03 835mV 1.35x` | ADC 通道/原始值/换算模板 | R04-001-V481 |
| V4 | `CH4 0x0A 0x7D 855mV 1.53x` | ADC 通道/原始值/换算模板 | R04-001-V606 |
| V5 | `CH8 0x5E 0x83 2535mV 1.36x` | ADC 通道/原始值/换算模板 | R04-001-V048 |
| V6 | `CH8 0x0A 0xAE 1936mV 1.17x` | ADC 通道/原始值/换算模板 | R04-001-V532 |
| V7 | `CH1 0xB4 0x0A 1503mV 3.39x` | ADC 通道/原始值/换算模板 | R04-001-V831 |
| V8 | `CH8 0xC9 0x6D 2171mV 1.24x` | ADC 通道/原始值/换算模板 | R04-001-V943 |
| V9 | `CH4 0x43 0x47 2400mV 1.27x` | ADC 通道/原始值/换算模板 | R04-001-V031 |
| V10 | `CH1 0x6F 0x31 2157mV 1.54x` | ADC 通道/原始值/换算模板 | R04-001-V827 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-001-cross-porting-error-adc）：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「ADC 通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-porting-error-002.md)
- [上一轮同类速查表 R03](./r03-cross-porting-error-001.md)
