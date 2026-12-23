---
title: "全志 H3/H6/A64/D1 模块接线速查表：MPU6050（Allwinner D1）"
description: "全志 H3/H6/A64/D1 模块接线速查表：MPU6050；适用 Allwinner D1 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1 / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 模块接线速查表：MPU6050（Allwinner D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Allwinner D1）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；INT→GPIO（可选）；电气要求：3.3V；地址 0x68/0x69；施工提示：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
2. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；边界条件：3.3V；地址 0x76/0x77；易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；电气要求：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；施工提示：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态。
5. **USB 摄像头/CSI 摄像头** 接线：USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电平/上拉/供电约束：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；注意：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；边界条件：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；易错点：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MCP2515/2518 CAN HAT**：推荐接线 SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电气要求：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；施工提示：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe。
8. **HDMI/DSI 显示屏** 接线：HDMI 线；DSI 排线（断电插拔）；电平/上拉/供电约束：HDMI 5V/热插拔检测；DSI 供电与排线方向；注意：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay；上电前用万用表核对 VCC-GND 不短路。
9. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→PC2（SPI0_CLK），SDA→PC0（SPI0_MOSI），CS→PC3（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
10. **I2S 音频 codec/功放**：推荐接线 VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；电气要求：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；施工提示：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音。
11. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；电平/上拉/供电约束：堵转电流大独立 5V 供电；3.3V PWM 信号；注意：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MPU6050 | VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；INT→GPIO（可选） | 3.3V；地址 0x68/0x69 | Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612 | 软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发） | 继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换 | 绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态 |
| USB 摄像头/CSI 摄像头 | USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔） | CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流 | libcamera/V4L2；'v4l2-ctl --list-devices'；权限 video 组；CSI 排线方向/接触 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO | 树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线 | 启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：MPU6050；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作全志 H3/H6/A64/D1 的「MPU6050」检查单：硬件上先查 Allwinner D1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
- 边界条件：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「MPU6050」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MPU6050」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-allwinner-wiring-010](./r01-allwinner-wiring-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：BME280/BMP280（MangoPi MQ](./r01-allwinner-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：HC-SR04（Orange Pi PC (H3](./r01-allwinner-wiring-006.md)
