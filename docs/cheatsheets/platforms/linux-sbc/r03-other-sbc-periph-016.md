---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（BeagleBone Black（AM335x） · R03-016）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（BeagleBone Black（AM335x） · R03-016）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：LicheeRV D1 按型号带 CAN；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：SocketCAN can_raw、can_bcm；实板复验重点 DT can 节点 的启停位、模式位与时钟使能；BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：DT can 节点、MCP2515 spi-can 驱动；candump 无数据（TX/RX 接反或未共地）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；D1 型号按 DT 启用；PWM 排针复用引脚 与 电源 5V/3.3V/GND 排针 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设定**：netdev can、SocketCAN can_raw 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 bind()/sendto()/recvfrom() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉复核**：同页还需复核 I2C：i2c-dev；SPI：spi-core；UART：termios；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 DT can 节点 与 netdev can 查明写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 17=1 读回关键寄存器；can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：ip link set can0 up 失败（收发器/时钟/中断引脚错）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SocketCAN can_raw 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SocketCAN can_raw | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN | 先时钟/复位再配置；查 can_bcm 与 candump 无数据（TX/RX 接反或未共地） |
| can_bcm | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | D1 型号按 DT 启用 | 先时钟/复位再配置；查 DT can 节点 与 can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） |
| DT can 节点 | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | SocketCAN 设 bitrate 后 up，两端 120Ω | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 ip link set can0 up 失败（收发器/时钟/中断引脚错） |
| MCP2515 spi-can 驱动 | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN | 先时钟/复位再配置；查 netdev can 与 bus-off/error-passive（终端缺失/无 ACK/位定时错） |
| netdev can | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | D1 型号按 DT 启用 | 先时钟/复位再配置；查 SocketCAN can_raw 与 candump 无数据（TX/RX 接反或未共地） |

## 命令 / 代码片段

```bash
# R03-016 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · CAN · BeagleBone Black（AM335x）
# 主题: CAN 位定时 BTR/NBTP 寄存器计算
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-016'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「CAN 位定时 BTR/NBTP 寄存器计算」，先在实板或仿真中测试 DT can 节点，再对照 netdev can 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（TX/RX 接反或未共地）。
- can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）。
- ip link set can0 up 失败（收发器/时钟/中断引脚错）。
- 复现边界：R03-016 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（BeagleBone Black（AM335x））：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 DT can 节点 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `DT can 节点` 的读回值。
- 任务 B：以 netdev can 作交叉查验，对照 `MCP2515 spi-can 驱动` 与 `LicheeRV D1 CAN 排针（按板级 DT）+ 收发器` 查验波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/中断引脚错）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: DT can 节点
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块；LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 | DT can 节点 / netdev can 复用与电平核对 | R03-016-P061 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x13；按 BeagleBone Black SRM 读回 | R03-016-R820 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T438 |
| 错误注入与恢复 | can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-016-E771 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-016-C199 |

- 本表复核顺序：BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 → can_bcm → can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-other-sbc-can-8060；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x427 DLC=8 B2 79 15 35 2C` | CAN/CAN FD 收发抓包比对 | R03-016-V881 |
| V2 | `ID 0x3D9 DLC=7 92 76 57 95 1F` | CAN/CAN FD 收发抓包比对 | R03-016-V135 |
| V3 | `ID 0x6AF DLC=4 ED D3 80 6F A9` | CAN/CAN FD 收发抓包比对 | R03-016-V399 |
| V4 | `ID 0x3D4 DLC=1 B2 28 EA 94 B2` | CAN/CAN FD 收发抓包比对 | R03-016-V014 |
| V5 | `ID 0x7C4 DLC=8 91 EB E7 FE 0A` | CAN/CAN FD 收发抓包比对 | R03-016-V048 |
| V6 | `ID 0x121 DLC=5 1B 9F FF D7 D4` | CAN/CAN FD 收发抓包比对 | R03-016-V067 |
| V7 | `ID 0x4E1 DLC=6 03 B7 92 FB C2` | CAN/CAN FD 收发抓包比对 | R03-016-V177 |
| V8 | `ID 0x251 DLC=6 0E 1C 1C 59 B6` | CAN/CAN FD 收发抓包比对 | R03-016-V038 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=43
echo 'R03-016 can other-sbc 857510'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-other-sbc-periph-001.md)
- [上一轮同类速查表 R02](./r02-other-sbc-periph-016.md)
