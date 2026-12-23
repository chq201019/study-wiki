---
title: "全志 H3/H6/A64/D1 模块接线速查表：MCP2515/2518 CAN HAT（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 模块接线速查表：MCP2515/2518 CAN HAT；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 模块接线速查表：MCP2515/2518 CAN HAT（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MCP2515/2518 CAN HAT**：推荐接线 SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电气要求：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；施工提示：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe。
2. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电平/上拉/供电约束：3.3V 上拉；机械抖动 RC/软件消抖；注意：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V TTL UART；有源天线供电；易错点：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HDMI/DSI 显示屏**：推荐接线 HDMI 线；DSI 排线（断电插拔）；电气要求：HDMI 5V/热插拔检测；DSI 供电与排线方向；施工提示：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay。
5. **MAX485 RS485** 接线：VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；电平/上拉/供电约束：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；注意：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；上电前用万用表核对 VCC-GND 不短路。
6. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立 5V 供电；3.3V PWM 信号；易错点：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异；首次接线先只接电源与地，确认无发热再接入信号线。
7. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；电气要求：3.3V；地址可配；I2C 上拉；施工提示：smbus2/Adafruit 库；输入量程/共模；采样率配置。
8. **DS18B20 温度** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉 4.7kΩ；注意：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；边界条件：3.3V；地址 0x76/0x77；易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；首次接线先只接电源与地，确认无发热再接入信号线。
10. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；施工提示：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流。
11. **I2S 音频 codec/功放** 接线：VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；电平/上拉/供电约束：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；注意：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MCP2515/2518 CAN HAT | SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线 | SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω | 启用 'dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25'；'ip link set can0 up'；dmesg 查 probe |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND | 3.3V 上拉；机械抖动 RC/软件消抖 | libgpiod edge events；'gpiozero'；注意 Linux 调度延迟用硬件/中断 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| HDMI/DSI 显示屏 | HDMI 线；DSI 排线（断电插拔） | HDMI 5V/热插拔检测；DSI 供电与排线方向 | 'dmesg'/'vcgencmd display_power'（Pi）；分辨率/刷新率配置；DSI overlay |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO | 树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线 | 启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立 5V 供电；3.3V PWM 信号 | 启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：MCP2515/2518 CAN HAT；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查全志 H3/H6/A64/D1 的「MCP2515/2518 CAN HAT」问题时，先对照本表确认 MangoPi MQ-R (D1) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe。
- 边界条件：3.3V 上拉；机械抖动 RC/软件消抖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「MCP2515/2518 CAN HAT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MCP2515/2518 CAN HAT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-allwinner-wiring-008](./r01-allwinner-wiring-008.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：SG90/MG996R 舵机（Pine64 A6](./r01-allwinner-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：HDMI/DSI 显示屏（Allwinner D](./r01-allwinner-wiring-010.md)
