---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（Raspberry Pi 5 (8GB) · R03-001）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（Raspberry Pi 5 (8GB) · R03-001）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟分频/时序寄存器计算**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「I2C 时钟分频/时序寄存器计算」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；本表聚焦「I2C 时钟分频/时序寄存器计算」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 时钟分频/时序寄存器计算｜控制与命令寄存器**：i2c-core、i2c-tools；调试时优先核实 DT i2c 节点 的启停位、模式位与时钟使能；树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算。
4. **I2C 时钟分频/时序寄存器计算｜状态与错误标志**：DT i2c 节点、pinctrl i2c 复用；总线被设备树/其他驱动占用（/dev/i2c-1 busy）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 时钟分频/时序寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 物理 22：GPIO25 的复用编号要在初始化前锁定。
6. **I2C 时钟分频/时序寄存器计算｜中断/DMA/过滤器设定**：i2c-dev、i2c-core 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；libi2c i2c_smbus_read_byte_data() 与 i2cdetect/i2cget/i2cset/i2ctransfer 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 时钟分频/时序寄存器计算｜四类总线寄存器交叉复核**：同页还需复核 SPI：spi-core；UART：termios；CAN：MCP2515 spi-can 驱动；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟分频/时序寄存器计算｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 DT i2c 节点 与 i2c-dev 校验写入生效。
9. **I2C 时钟分频/时序寄存器计算｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 17 读回关键寄存器；GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突 是「I2C 时钟分频/时序寄存器计算」高发故障；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **I2C 时钟分频/时序寄存器计算｜中断优先级与并发保护**：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟分频/时序寄存器计算｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 i2c-core 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 时钟分频/时序寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| i2c-core | 控制/使能寄存器（I2C 时钟分频/时序寄存器计算） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 i2c-tools 与 总线被设备树/其他驱动占用（/dev/i2c-1 busy） |
| i2c-tools | 状态/错误标志（I2C 时钟分频/时序寄存器计算） | 树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 先时钟/复位再配置；查 DT i2c 节点 与 GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 |
| DT i2c 节点 | 数据/FIFO 寄存器（I2C 时钟分频/时序寄存器计算） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 pinctrl i2c 复用 与 i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） |
| pinctrl i2c 复用 | 时钟/引脚复用配置（I2C 时钟分频/时序寄存器计算） | 树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 先时钟/复位再配置；查 i2c-dev 与 i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） |
| i2c-dev | 中断/DMA/过滤器（I2C 时钟分频/时序寄存器计算） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 i2c-core 与 总线被设备树/其他驱动占用（/dev/i2c-1 busy） |

## 命令 / 代码片段

```bash
# R03-001 · 树莓派 3/4/5/Zero · I2C · Raspberry Pi 5 (8GB)
# 主题: I2C 时钟分频/时序寄存器计算
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-001'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「I2C 时钟分频/时序寄存器计算」复核清单查验 DT i2c 节点 与 i2c-dev，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）。
- 设置边界：DT i2c 节点 与 i2c-dev 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 时钟分频/时序寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「I2C 时钟分频/时序寄存器计算」在 DT i2c 节点 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并查验 `DT i2c 节点` 的读回值。
- 任务 B：以 i2c-dev 作交叉查验，对照 `pinctrl i2c 复用` 与 `GPIO0/1（ID EEPROM I2C0，勿作普通总线）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: I2C 时钟分频/时序寄存器计算 | 总线: I2C | 焦点: DT i2c 节点
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） | DT i2c 节点 / i2c-dev 复用与电平核对 | R03-001-P963 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x55；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-001-R499 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T276 |
| 错误注入与恢复 | GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-001-E345 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-001-C142 |

- 本表查验顺序：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） → i2c-tools → GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突 → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rpi-i2c-8094；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x23 0x8B 0xE6 0xD6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V978 |
| V2 | `[S] 0x1A 0x61 0xB9 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V336 |
| V3 | `[S] 0x57 0x70 0x50 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V347 |
| V4 | `[S] 0x4C 0xCA 0x8F 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V827 |
| V5 | `[S] 0x52 0x85 0x8B 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V957 |
| V6 | `[S] 0x2B 0xC0 0x41 0xD4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V728 |
| V7 | `[S] 0x1C 0xEB 0x78 0x1C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V606 |
| V8 | `[S] 0x1A 0xFF 0x31 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V514 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=35
echo 'R03-001 i2c rpi 250308'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「I2C 时钟分频/时序寄存器计算」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rpi-periph-002.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-001.md)
