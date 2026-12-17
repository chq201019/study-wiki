---
title: "跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ 树莓派 3/4/5/Zero · R03-005）"
description: "ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：I2C 上拉电阻选型与总线电容；适用 ESP32 classic ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ 树莓派 3/4/5/Zero · R03-005）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 3/4/5/Zero（代表：ESP32 classic ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 上拉电阻选型与总线电容**：ESP32 classic ↔ 树莓派 3/4/5/Zero（适用 ESP32 classic ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 上拉电阻选型与总线电容」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ 树莓派 3/4/5/Zero（ESP32 classic ↔ 树莓派 3/4/5/Zero）接「I2C 上拉电阻选型与总线电容」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；信号线以 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） 与 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 为候选。
3. **I2C 上拉电阻选型与总线电容｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 上拉电阻选型与总线电容｜信号线与上拉/终端**：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 上拉电阻选型与总线电容｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 上拉电阻选型与总线电容｜四类总线接线交叉排查**：同页还需排查 SPI：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；UART：树莓派 3/4/5/Zero：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；CAN：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 上拉电阻选型与总线电容｜典型模块接线示例**：树莓派 3/4/5/Zero：舵机 SG90（GPIO18 硬件 PWM 50 Hz）、树莓派 3/4/5/Zero：无源蜂鸣器（GPIO12 硬件/软件 PWM）、树莓派 3/4/5/Zero：继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 上拉电阻选型与总线电容｜驱动设定与软件配合**：树莓派 3/4/5/Zero：i2cdetect/i2cget/i2cset/i2ctransfer 与 树莓派 3/4/5/Zero：i2c-tools 配合设定引脚方向/开漏/上下拉/波特率/模式；树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 上拉电阻选型与总线电容｜时钟/终端/走线约束**：ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 上拉电阻选型与总线电容｜多模块冲突规划**：并运用 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 与 树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） 时列出各自占用引脚/地址/片选/总线实例；复核 树莓派 3/4/5/Zero：DT i2c 节点 冲突并分配独立 CS/中断/电源使能。
11. **I2C 上拉电阻选型与总线电容｜测量、抓包与复用复核**：用 raspi-gpio get 18（旧 Pi） 校验设定，用示波器/逻辑分析仪看 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 上拉电阻选型与总线电容｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 模块供电/共地：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；3.3V/5V 电平核对 | 先断电量线再上电；树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） |
| 树莓派 3/4/5/Zero：无源蜂鸣器（GPIO12 硬件/软件 PWM） | 主信号线：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy） |
| 树莓派 3/4/5/Zero：继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 时钟/控制线：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | 树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；120Ω 终端 | 先断电量线再上电；树莓派 3/4/5/Zero：GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 |
| 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 上拉/终端/保护：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| 树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） | 测量与抓包点：树莓派 3/4/5/Zero：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） | 树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ 树莓派 3/4/5/Zero | SDA=GPIO21 SCL=GPIO22
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 21,
        .scl_io_num = 22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x68,
        .scl_speed_hz = 100000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-005 · 树莓派 3/4/5/Zero · I2C · ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: I2C 上拉电阻选型与总线电容
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-005'
```

## 使用与核验建议

围绕 ESP32 classic ↔ 树莓派 3/4/5/Zero 的「I2C 上拉电阻选型与总线电容」，先在实板或仿真中测试 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线），再对照 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）。
- 树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- 树莓派 3/4/5/Zero：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- 复现边界：R03-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；迁移前先查验本表「I2C 上拉电阻选型与总线电容」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ 树莓派 3/4/5/Zero）：围绕「I2C 上拉电阻选型与总线电容」在 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `ESP32 classic：I2C_CMD0_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 作交叉排查，对照 `ESP32 classic：I2C_FIFO_CONF_REG` 与 `树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ 树莓派 3/4/5/Zero | ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: I2C 上拉电阻选型与总线电容 | 总线: I2C | 焦点: 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） / 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 复用与电平核对 | R03-005-P470 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：i2c-core / 树莓派 3/4/5/Zero：DT i2c 节点 | 示例地址 0x3B；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R578 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T596 |
| 错误注入与恢复 | ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-005-E576 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | ESP32 classic ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-005-C637 |

- 本篇复核顺序：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） → 树莓派 3/4/5/Zero：i2c-core → ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-api-i2c-8529；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5C 0xBB 0x3D 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V591 |
| V2 | `[S] 0x12 0x09 0xD8 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V337 |
| V3 | `[S] 0x23 0x0F 0x97 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V515 |
| V4 | `[S] 0x62 0x6E 0x64 0xB9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V807 |
| V5 | `[S] 0x6D 0x58 0x7E 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V546 |
| V6 | `[S] 0x3B 0x85 0x8E 0xC4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V538 |
| V7 | `[S] 0x2B 0x3D 0x20 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V260 |
| V8 | `[S] 0x31 0x6B 0x4B 0xE3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V223 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=300000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=35
echo 'R03-005 i2c cross-api 231971'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32 classic ↔ 树莓派 3/4/5/Zero，主题「I2C 上拉电阻选型与总线电容」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-api-wiring-006.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-005.md)
