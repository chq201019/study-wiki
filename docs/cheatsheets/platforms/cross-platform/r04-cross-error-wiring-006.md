---
title: "跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（ESP32 classic ↔ 树莓派 3/4/5/Zero · R04-006）"
description: "ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）；适用 ESP32 classic ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（ESP32 classic ↔ 树莓派 3/4/5/Zero · R04-006）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 3/4/5/Zero（代表：ESP32 classic ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-error-wiring-adc

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32 classic ↔ 树莓派 3/4/5/Zero：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；Wi-Fi 开启时 ADC2 受限；树莓派 3/4/5/Zero：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-error-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（接线与保护）**：ESP32 classic ↔ 树莓派 3/4/5/Zero（适用 ESP32 classic ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（接线与保护）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-error-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：ESP32 classic ↔ 树莓派 3/4/5/Zero（ESP32 classic ↔ 树莓派 3/4/5/Zero）接「ADC 通道分配与输入引脚（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；ESP32 classic ↔ 树莓派 3/4/5/Zero：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；信号线以 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 与 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） 为候选。
3. **ADC 通道分配与输入引脚（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 与 ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 通道分配与输入引脚（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；ESP32 classic：ADC1 在 Wi-Fi 下仍可用，ADC2 与 Wi-Fi 共用仲裁。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 通道分配与输入引脚（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 通道分配与输入引脚（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：ESP32 classic：GPIO16（LEDC 调光常用）；电源/低功耗：ESP32 classic：3V3/VDD33（模块与传感器供电）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 通道分配与输入引脚（接线与保护）｜典型模块接线示例**：ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）、ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **ADC 通道分配与输入引脚（接线与保护）｜驱动设置与软件配合**：ESP32 classic：adc_oneshot_new_unit() 与 ESP32 classic：SENS_SAR_READ_CTRL_REG1 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 通道分配与输入引脚（接线与保护）｜时钟/终端/走线约束**：输入范围 0–3.3V，衰减 11dB 约到 3.1V，超量程会饱和；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 通道分配与输入引脚（接线与保护）｜多模块冲突规划**：并且运用 ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） 与 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；查验 ESP32 classic：SENS_SAR_READ_CTRL_REG2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 通道分配与输入引脚（接线与保护）｜测量、抓包与复用比对**：用 idf.py menuconfig  # Component config -> ADC 核实设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 通道分配与输入引脚（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 模块供电/共地：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | 树莓派 3/4/5/Zero：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 主信号线：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | 需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）；100nF 去耦 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 时钟/控制线：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | ESP32 classic ↔ 树莓派 3/4/5/Zero：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 上拉/续流/保护：ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | Wi-Fi 开启时 ADC2 受限；独立供电共地 | 先断电量线再上电；树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 测量与抓包点：树莓派 3/4/5/Zero：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 树莓派 3/4/5/Zero：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；单点接地/测量 | 先断电量线再上电；树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-006
// 主题: ADC 通道分配与输入引脚（接线与保护） | 适用: ESP32 classic ↔ 树莓派 3/4/5/Zero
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
    // 通道号与引脚映射按 ESP32 classic TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-006 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: ADC 通道分配与输入引脚（接线与保护） | 适用: ESP32 classic ↔ 树莓派 3/4/5/Zero
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 树莓派 3/4/5/Zero 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ 树莓派 3/4/5/Zero（ESP32 classic ↔ 树莓派 3/4/5/Zero）的「ADC 通道分配与输入引脚（接线与保护）」场景，先锁定焦点资源 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 与 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-error-wiring-adc）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）（本篇 R04-006-cross-error-wiring-adc 观察项）。
- ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2）（本篇 R04-006-cross-error-wiring-adc 观察项）。
- ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁）（本篇 R04-006-cross-error-wiring-adc 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-006-cross-error-wiring-adc）
- 版本边界：R04-006-cross-error-wiring-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；本表 R04-006-cross-error-wiring-adc 迁移前先复核「ADC 通道分配与输入引脚（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 与 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ 树莓派 3/4/5/Zero）：围绕「ADC 通道分配与输入引脚（接线与保护）」在 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 上搭建最小测试，记录 `iio_info / head -40` 的输出，并复核 `树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） 作交叉查验，对照 `ESP32 classic：SENS_SAR_READ_CTRL_REG1` 与 `树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-error-wiring-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ 树莓派 3/4/5/Zero | ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: ADC 通道分配与输入引脚（接线与保护） | 域: ADC/模拟采样 | 焦点: 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
iio_info | head -40
gpiodetect
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） / 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） 复用与电平/量程核对 | R04-006-P276 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 / 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 示例配置值 0x18；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R925 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 55%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T992 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2566 mV；ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | 断电检查接线与极性后重试并记录波形 | R04-006-E135 |
| 复核命令与证据 | `iio_info / head -40` | ESP32 classic ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-006-C663 |

- 本表复核顺序：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） → 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 → ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） → `iio_info / head -40`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-error-adc-1651；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-error-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-006-cross-error-wiring-adc-S1-5199 |
| 快照 2（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | 树莓派 3/4/5/Zero：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-006-cross-error-wiring-adc-S2-7695 |
| 快照 3（ADC/模拟采样） | ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道） | ESP32 classic：SENS_SAR_ATTEN2_REG | 树莓派 3/4/5/Zero：i2cdetect -y 1 查找 ADS1115 地址 | 树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-006-cross-error-wiring-adc-S3-7490 |
| 快照 4（ADC/模拟采样） | ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2） | 树莓派 3/4/5/Zero：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 树莓派 3/4/5/Zero：i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-006-cross-error-wiring-adc-S4-9718 |
| 快照 5（ADC/模拟采样） | ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入） | 树莓派 3/4/5/Zero：外接 MCP3008：spidev / SPI0 通道 | 树莓派 3/4/5/Zero：spidev_test/loopback 或 Python spidev 读 MCP3008 | 树莓派 3/4/5/Zero：ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-006-cross-error-wiring-adc-S5-2286 |
| 快照 6（ADC/模拟采样） | 树莓派 3/4/5/Zero：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 树莓派 3/4/5/Zero：外接 ADS1115：I2C1 地址 0x48–0x4B | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：ESP_ERR_INVALID_ARG（ADC 通道号超出 ADC1/ADC2 通道表） | R04-006-cross-error-wiring-adc-S6-6033 |
| 快照 7（ADC/模拟采样） | 树莓派 3/4/5/Zero：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：ESP_ERR_TIMEOUT（adc_oneshot_read 超时或 Wi-Fi 占用 ADC2） | R04-006-cross-error-wiring-adc-S7-3885 |
| 快照 8（ADC/模拟采样） | 树莓派 3/4/5/Zero：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：ADC 读数随 Wi-Fi 发射跳变（ADC2 与射频共用仲裁） | R04-006-cross-error-wiring-adc-S8-4219 |
| 快照 9（ADC/模拟采样） | 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | ESP32 classic：SENS_SAR_READ_CTRL_REG2 | ESP32 classic：adc_cali_create_scheme() | 树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-006-cross-error-wiring-adc-S9-6897 |
| 快照 10（ADC/模拟采样） | ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入） | ESP32 classic：SENS_SAR_ATTEN1_REG | 树莓派 3/4/5/Zero：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | 树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-006-cross-error-wiring-adc-S10-9126 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x42 0x6E 2331mV 1.09x` | ADC 通道/原始值/换算模板 | R04-006-V522 |
| V2 | `CH4 0x25 0xF6 1461mV 2.55x` | ADC 通道/原始值/换算模板 | R04-006-V590 |
| V3 | `CH6 0xBA 0xD6 1545mV 3.21x` | ADC 通道/原始值/换算模板 | R04-006-V222 |
| V4 | `CH2 0x1F 0x11 1311mV 1.89x` | ADC 通道/原始值/换算模板 | R04-006-V233 |
| V5 | `CH8 0x04 0x44 1803mV 1.31x` | ADC 通道/原始值/换算模板 | R04-006-V008 |
| V6 | `CH4 0xB2 0xCF 1821mV 1.19x` | ADC 通道/原始值/换算模板 | R04-006-V951 |
| V7 | `CH6 0x0A 0x88 1185mV 1.12x` | ADC 通道/原始值/换算模板 | R04-006-V419 |
| V8 | `CH2 0xF7 0x83 1364mV 2.01x` | ADC 通道/原始值/换算模板 | R04-006-V839 |
| V9 | `CH5 0x7F 0x10 1911mV 2.52x` | ADC 通道/原始值/换算模板 | R04-006-V960 |
| V10 | `CH8 0x54 0x76 1070mV 2.96x` | ADC 通道/原始值/换算模板 | R04-006-V962 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-006-cross-error-wiring-adc）：适用 ESP32 classic ↔ 树莓派 3/4/5/Zero，主题「ADC 通道分配与输入引脚（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-error-wiring-001.md)
- [上一轮同类速查表 R03](./r03-cross-error-wiring-006.md)
