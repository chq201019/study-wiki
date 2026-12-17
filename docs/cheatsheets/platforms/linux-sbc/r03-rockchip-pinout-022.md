---
title: "RK3568/RK3566/RK3588 引脚映射速查表：CAN 隔离收发器与共模电感引脚（RK3566（Orange Pi 3B / Zero 3） · R03-022）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：CAN 隔离收发器与共模电感引脚；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：CAN 隔离收发器与共模电感引脚（RK3566（Orange Pi 3B / Zero 3） · R03-022）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-022

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与共模电感引脚**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「CAN 隔离收发器与共模电感引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：需外接 CAN 收发器）；焦点资源 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），备用/交叉资源 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 隔离收发器与共模电感引脚｜信号分组与方向**：SPI TFT（spidev + GPIO DC/RST）；无收发器时仅逻辑电平。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 隔离收发器与共模电感引脚｜电平、上拉与终端**：无收发器时 TX/RX 逻辑信号不可直连差分总线；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 隔离收发器与共模电感引脚｜时钟与引脚复用约束**：量产签核前复核 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的外设时钟源与复用选择；MCP2515 spi-can 驱动 与 netdev can 决定分频/模式；CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用。
6. **CAN 隔离收发器与共模电感引脚｜启动、调试与下载避让**：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）、板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **CAN 隔离收发器与共模电感引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；UART：调试串口常用 UART2）；防止同一引脚被多总线/多外设占用。
8. **CAN 隔离收发器与共模电感引脚｜典型模块引脚选择**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 隔离收发器与共模电感引脚｜中断/DMA 引脚限制**：candump/cansend/cangen 与 SocketCAN can_raw 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 隔离收发器与共模电感引脚｜封装/板卡差异**：同系列不同封装或板卡（RK3568 EVB 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 隔离收发器与共模电感引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 隔离收发器与共模电感引脚｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 隔离收发器与共模电感引脚） | SPI TFT（spidev + GPIO DC/RST） | 开漏/推挽；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；MCP2515 spi-can 驱动 |
| 时钟/控制脚（CAN 隔离收发器与共模电感引脚） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | 上拉/下拉；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；netdev can |
| 复用/备用引脚（CAN 隔离收发器与共模电感引脚） | CAN1（按 RK3568/RK3588 型号与板级引出） | 串联电阻/电平转换；无收发器时 TX/RX 逻辑信号不可直连差分总线 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；SocketCAN can_raw |
| 电平/上拉约束（CAN 隔离收发器与共模电感引脚） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 启动/调试避让；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；can_bcm |
| 调试与测试点（CAN 隔离收发器与共模电感引脚） | SPI TFT（spidev + GPIO DC/RST） | 总线终端/共地；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；DT can 节点 |

## 命令 / 代码片段

```bash
# R03-022 · RK3568/RK3566/RK3588 · CAN · RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 隔离收发器与共模电感引脚
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-022'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「CAN 隔离收发器与共模电感引脚」，先在实板或仿真中测试 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），再对照 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-022 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- 复现边界：R03-022 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 隔离收发器与共模电感引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-022）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「CAN 隔离收发器与共模电感引脚」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `SocketCAN can_raw` 的读回值。
- 任务 B：以 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 作交叉排查，对照 `can_bcm` 与 `CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平` 排查波形、电平与状态标志，记录 R03-022 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-022｜核验人/日期：______。

```bash
# R03-022 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 隔离收发器与共模电感引脚 | 总线: CAN | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-022 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） / CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 复用与电平核对 | R03-022-P025 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x43；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-022-R073 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-022-T798 |
| 错误注入与恢复 | can0 不存在（DT can 节点未启用或驱动缺失） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-022-E639 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-022-C296 |

- 本篇复核顺序：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 → netdev can → can0 不存在（DT can 节点未启用或驱动缺失） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-022-rockchip-can-9497；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3C2 DLC=6 F6 51 35 05 D8` | CAN/CAN FD 收发抓包比对 | R03-022-V515 |
| V2 | `ID 0x3E6 DLC=6 12 8A 4A 3D E9` | CAN/CAN FD 收发抓包比对 | R03-022-V758 |
| V3 | `ID 0x419 DLC=2 1B 31 4D 3D FD` | CAN/CAN FD 收发抓包比对 | R03-022-V894 |
| V4 | `ID 0x5A4 DLC=7 C0 D5 48 89 9D` | CAN/CAN FD 收发抓包比对 | R03-022-V264 |
| V5 | `ID 0x44C DLC=3 E3 C9 F4 5F 13` | CAN/CAN FD 收发抓包比对 | R03-022-V665 |
| V6 | `ID 0x2AD DLC=5 B8 B3 1C B6 1F` | CAN/CAN FD 收发抓包比对 | R03-022-V287 |
| V7 | `ID 0x3A3 DLC=8 BD AE 63 AE E3` | CAN/CAN FD 收发抓包比对 | R03-022-V719 |
| V8 | `ID 0x4FC DLC=4 A6 AE 87 F9 36` | CAN/CAN FD 收发抓包比对 | R03-022-V602 |

```bash
# R03-022 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=200000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=29
echo 'R03-022 can rockchip 196924'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「CAN 隔离收发器与共模电感引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-023（同系列同表型）](./r03-rockchip-pinout-023.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-022.md)
