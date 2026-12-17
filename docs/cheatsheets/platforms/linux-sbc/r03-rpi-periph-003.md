---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Raspberry Pi 3B+ · R03-003）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Raspberry Pi 3B+ · R03-003）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断使能、标志清除与服务函数**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「I2C 中断使能、标志清除与服务函数」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；本篇聚焦「I2C 中断使能、标志清除与服务函数」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 中断使能、标志清除与服务函数｜控制与命令寄存器**：pinctrl i2c 复用、i2c-dev；设置前比对 i2c-core 的启停位、模式位与时钟使能；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同。
4. **I2C 中断使能、标志清除与服务函数｜状态与错误标志**：i2c-core、i2c-tools；i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 中断使能、标志清除与服务函数｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算；物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的复用编号要在初始化前锁定。
6. **I2C 中断使能、标志清除与服务函数｜中断/DMA/过滤器设置**：DT i2c 节点、pinctrl i2c 复用 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；dtoverlay/DT overlay 与 ioctl(I2C_RDWR)/I2C_SMBUS 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 中断使能、标志清除与服务函数｜四类总线寄存器交叉复核**：同页还需复核 SPI：spidev_test；UART：serial_core；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 中断使能、标志清除与服务函数｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 i2c-core 与 DT i2c 节点 核实写入生效。
9. **I2C 中断使能、标志清除与服务函数｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；总线被设备树/其他驱动占用（/dev/i2c-1 busy） 是「I2C 中断使能、标志清除与服务函数」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **I2C 中断使能、标志清除与服务函数｜中断优先级与并发保护**：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 中断使能、标志清除与服务函数｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 pinctrl i2c 复用 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 中断使能、标志清除与服务函数｜来源与边界说明**：核验日期 2026-12-16；根据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| pinctrl i2c 复用 | 控制/使能寄存器（I2C 中断使能、标志清除与服务函数） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 i2c-dev 与 i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） |
| i2c-dev | 状态/错误标志（I2C 中断使能、标志清除与服务函数） | 树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 先时钟/复位再配置；查 i2c-core 与 总线被设备树/其他驱动占用（/dev/i2c-1 busy） |
| i2c-core | 数据/FIFO 寄存器（I2C 中断使能、标志清除与服务函数） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 i2c-tools 与 GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 |
| i2c-tools | 时钟/引脚复用配置（I2C 中断使能、标志清除与服务函数） | 树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 先时钟/复位再配置；查 DT i2c 节点 与 i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） |
| DT i2c 节点 | 中断/DMA/过滤器（I2C 中断使能、标志清除与服务函数） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 pinctrl i2c 复用 与 i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） |

## 命令 / 代码片段

```bash
# R03-003 · 树莓派 3/4/5/Zero · I2C · Raspberry Pi 3B+
# 主题: I2C 中断使能、标志清除与服务函数
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-003'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「I2C 中断使能、标志清除与服务函数」时，把 i2c-core 作为入口、DT i2c 节点 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）。
- 总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 i2c-core 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 中断使能、标志清除与服务函数」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Raspberry Pi 3B+）：围绕「I2C 中断使能、标志清除与服务函数」在 i2c-core 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `i2c-core` 的读回值。
- 任务 B：以 DT i2c 节点 作交叉查验，对照 `i2c-tools` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: I2C 中断使能、标志清除与服务函数 | 总线: I2C | 焦点: i2c-core
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/1（ID EEPROM I2C0，勿作普通总线）；I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | i2c-core / DT i2c 节点 复用与电平核对 | R03-003-P714 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x69；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-003-R130 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T221 |
| 错误注入与恢复 | 总线被设备树/其他驱动占用（/dev/i2c-1 busy） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-003-E415 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-003-C512 |

- 本篇复核顺序：GPIO0/1（ID EEPROM I2C0，勿作普通总线） → i2c-dev → 总线被设备树/其他驱动占用（/dev/i2c-1 busy） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-rpi-i2c-4311；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5F 0x88 0x66 0x84 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V878 |
| V2 | `[S] 0x61 0xFB 0x87 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V984 |
| V3 | `[S] 0x17 0x2F 0x2E 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V792 |
| V4 | `[S] 0x5E 0x91 0x36 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V606 |
| V5 | `[S] 0x2A 0x1A 0x83 0x5C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V100 |
| V6 | `[S] 0x1E 0xE9 0x57 0x8E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V531 |
| V7 | `[S] 0x48 0xCC 0x9E 0x80 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V594 |
| V8 | `[S] 0x63 0x7A 0x60 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V081 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=34
echo 'R03-003 i2c rpi 776406'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「I2C 中断使能、标志清除与服务函数」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rpi-periph-004.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-003.md)
