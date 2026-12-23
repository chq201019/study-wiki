---
title: "RK3568/RK3566/RK3588 模块接线速查表：HX711 称重（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 模块接线速查表：HX711 称重；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 硬件设计指南与模块数据手册（2026-12 核验）"
---

# RK3568/RK3566/RK3588 模块接线速查表：HX711 称重（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HX711 称重**：推荐接线 VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：模块逻辑 3.3V；AVDD 噪声敏感；施工提示：Python 库 bit-bang GPIO；去抖/校准；实时性。
2. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；电平/上拉/供电约束：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；注意：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态；上电前用万用表核对 VCC-GND 不短路。
3. **I2S 音频 codec/功放** — VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；边界条件：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；易错点：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MCP2515/2518 CAN HAT**：推荐接线 SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电气要求：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；施工提示：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe。
5. **USB 摄像头/CSI 摄像头** 接线：USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电平/上拉/供电约束：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；注意：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050** — VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；INT→GPIO（可选）；边界条件：3.3V；地址 0x68/0x69；易错点：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod；首次接线先只接电源与地，确认无发热再接入信号线。
7. **microSD/USB 存储**：推荐接线 microSD 卡槽（板载）；USB 存储→USB-A 口；电气要求：SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器；施工提示：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试。
8. **HDMI/DSI 显示屏** 接线：HDMI 线；DSI 排线（断电插拔）；电平/上拉/供电约束：HDMI 5V/热插拔检测；DSI 供电与排线方向；注意：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay；上电前用万用表核对 VCC-GND 不短路。
9. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO1_C3（SPI0_CLK），SDA→GPIO1_C2（SPI0_MOSI），CS→GPIO1_C4（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光电流大；SPI 电平 3.3V；施工提示：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率。
11. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电平/上拉/供电约束：3.3V 上拉；机械抖动 RC/软件消抖；注意：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；边界条件：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；易错点：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑 3.3V；AVDD 噪声敏感 | Python 库 bit-bang GPIO；去抖/校准；实时性 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发） | 继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换 | 绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态 |
| I2S 音频 codec/功放 | VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立 | 3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配 | 启用 I2S overlay（如 'dtoverlay=hifiberry-dac' 或通用 i2s）；ALSA 设备配置；静音/防爆音 |
| MCP2515/2518 CAN HAT | SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线 | SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω | 启用 'dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25'；'ip link set can0 up'；dmesg 查 probe |
| USB 摄像头/CSI 摄像头 | USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔） | CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流 | libcamera/V4L2；'v4l2-ctl --list-devices'；权限 video 组；CSI 排线方向/接触 |
| MPU6050 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；INT→GPIO（可选） | 3.3V；地址 0x68/0x69 | Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：HX711 称重；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 RK3568/RK3566/RK3588 项目评审时，可按「HX711 称重」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Radxa Rock 3A (RK3568) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Python 库 bit-bang GPIO；去抖/校准；实时性。
- 边界条件：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「HX711 称重」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HX711 称重」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-rockchip-wiring-011](./r01-rockchip-wiring-011.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：BeagleBone pinmux（](./r01-rockchip-toolchain-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M（Orange P](./r01-rockchip-wiring-002.md)
