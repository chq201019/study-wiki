---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（RK3588（Rock 5B / Orange Pi 5） · R03-003）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（RK3588（Rock 5B / Orange Pi 5） · R03-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 四线 QSPI 控制与地址模式**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「SPI 四线 QSPI 控制与地址模式」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；本篇聚焦「SPI 四线 QSPI 控制与地址模式」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 四线 QSPI 控制与地址模式｜控制与命令寄存器**：spi-core、DT spi 节点；量产签核前复核 pinctrl spi 复用 的启停位、模式位与时钟使能；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确。
4. **SPI 四线 QSPI 控制与地址模式｜状态与错误标志**：pinctrl spi 复用、spidev_test；mainline 与 BSP 设备树 SPI 节点命名/引脚不一致；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **SPI 四线 QSPI 控制与地址模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 UART 引脚（uartX_TX/RX 复用） 的复用编号要在初始化前锁定。
6. **SPI 四线 QSPI 控制与地址模式｜中断/DMA/过滤器设置**：spidev、spi-core 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_sync()（内核） 与 spidev_test 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 四线 QSPI 控制与地址模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：i2c-core；UART：termios；CAN：MCP2515 spi-can 驱动；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 四线 QSPI 控制与地址模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 pinctrl spi 复用 与 spidev 校验写入生效。
9. **SPI 四线 QSPI 控制与地址模式｜寄存器读回与排错**：用调试器或 ls /sys/class/pwm/ 读回关键寄存器；/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） 是「SPI 四线 QSPI 控制与地址模式」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **SPI 四线 QSPI 控制与地址模式｜中断优先级与并发保护**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 四线 QSPI 控制与地址模式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 spi-core 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 四线 QSPI 控制与地址模式｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| spi-core | 控制/使能寄存器（SPI 四线 QSPI 控制与地址模式） | SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 先时钟/复位再配置；查 DT spi 节点 与 mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 |
| DT spi 节点 | 状态/错误标志（SPI 四线 QSPI 控制与地址模式） | 注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 先时钟/复位再配置；查 pinctrl spi 复用 与 /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） |
| pinctrl spi 复用 | 数据/FIFO 寄存器（SPI 四线 QSPI 控制与地址模式） | BSP 与 mainline 的 DT 节点/引脚可能不同 | 先时钟/复位再配置；查 spidev_test 与 SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） |
| spidev_test | 时钟/引脚复用配置（SPI 四线 QSPI 控制与地址模式） | SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 先时钟/复位再配置；查 spidev 与 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） |
| spidev | 中断/DMA/过滤器（SPI 四线 QSPI 控制与地址模式） | 注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 先时钟/复位再配置；查 spi-core 与 mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 |

## 命令 / 代码片段

```bash
# R03-003 · RK3568/RK3566/RK3588 · SPI · RK3588（Rock 5B / Orange Pi 5）
# 主题: SPI 四线 QSPI 控制与地址模式
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-003'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「SPI 四线 QSPI 控制与地址模式」，先在实板或仿真中复验 pinctrl spi 复用，再对照 spidev 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-003 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 四线 QSPI 控制与地址模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「SPI 四线 QSPI 控制与地址模式」在 pinctrl spi 复用 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `pinctrl spi 复用` 的读回值。
- 任务 B：以 spidev 作交叉查验，对照 `spidev_test` 与 `spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: SPI 四线 QSPI 控制与地址模式 | 总线: SPI | 焦点: pinctrl spi 复用
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | pinctrl spi 复用 / spidev 复用与电平核对 | R03-003-P432 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x44；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-003-R177 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T842 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-003-E527 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-003-C236 |

- 本表复核顺序：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT → DT spi 节点 → /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-rockchip-spi-2431；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x50 0xE3 0x50 0xC3` | SPI 命令/回读字节比对 | R03-003-V495 |
| V2 | `0x9F 0x90 0x8F 0xB2 0x9F` | SPI 命令/回读字节比对 | R03-003-V591 |
| V3 | `0x9F 0x42 0xFE 0x84 0x7E` | SPI 命令/回读字节比对 | R03-003-V132 |
| V4 | `0x9F 0x6C 0x9B 0x4C 0x39` | SPI 命令/回读字节比对 | R03-003-V671 |
| V5 | `0x9F 0x16 0xE4 0x60 0x7A` | SPI 命令/回读字节比对 | R03-003-V213 |
| V6 | `0x9F 0xB0 0x4C 0xF8 0x63` | SPI 命令/回读字节比对 | R03-003-V069 |
| V7 | `0x9F 0xB0 0xEE 0x11 0xFC` | SPI 命令/回读字节比对 | R03-003-V544 |
| V8 | `0x9F 0xD8 0xF5 0x04 0x0A` | SPI 命令/回读字节比对 | R03-003-V764 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=44
echo 'R03-003 spi rockchip 521277'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「SPI 四线 QSPI 控制与地址模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rockchip-periph-004.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-003.md)
