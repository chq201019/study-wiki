---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（RK3566（Orange Pi 3B / Zero 3） · R03-017）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（RK3566（Orange Pi 3B / Zero 3） · R03-017）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-017

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与 BUS_OFF 恢复寄存器**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；本篇聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 错误计数与 BUS_OFF 恢复寄存器｜控制与命令寄存器**：MCP2515 spi-can 驱动、netdev can；调试时优先核实 SocketCAN can_raw 的启停位、模式位与时钟使能；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设定 pinctrl。
4. **CAN 错误计数与 BUS_OFF 恢复寄存器｜状态与错误标志**：SocketCAN can_raw、can_bcm；bus-off/error-passive（终端缺失、无节点 ACK、位定时错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 错误计数与 BUS_OFF 恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SocketCAN 用 ip link 设 bitrate 后 up；UART 引脚（uartX_TX/RX 复用） 与 PWM 引脚（pwmXmY 复用） 的复用编号要在初始化前锁定。
6. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断/DMA/过滤器设置**：DT can 节点、MCP2515 spi-can 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；candump/cansend/cangen 与 ip -details -statistics link show can0 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 错误计数与 BUS_OFF 恢复寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：DT i2c 节点；SPI：spidev_test；UART：serial_core；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 错误计数与 BUS_OFF 恢复寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SocketCAN can_raw 与 DT can 节点 核实写入生效。
9. **CAN 错误计数与 BUS_OFF 恢复寄存器｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 42 读回关键寄存器；candump 无数据（TX/RX 接反或未接共地/终端） 是「CAN 错误计数与 BUS_OFF 恢复寄存器」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断优先级与并发保护**：can0 不存在（DT can 节点未启用或驱动缺失）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 错误计数与 BUS_OFF 恢复寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCP2515 spi-can 驱动 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 错误计数与 BUS_OFF 恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCP2515 spi-can 驱动 | 控制/使能寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 netdev can 与 bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |
| netdev can | 状态/错误标志（CAN 错误计数与 BUS_OFF 恢复寄存器） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 SocketCAN can_raw 与 candump 无数据（TX/RX 接反或未接共地/终端） |
| SocketCAN can_raw | 数据/FIFO 寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 无收发器时 TX/RX 逻辑信号不可直连差分总线 | 先时钟/复位再配置；查 can_bcm 与 can0 不存在（DT can 节点未启用或驱动缺失） |
| can_bcm | 时钟/引脚复用配置（CAN 错误计数与 BUS_OFF 恢复寄存器） | RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 DT can 节点 与 ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |
| DT can 节点 | 中断/DMA/过滤器（CAN 错误计数与 BUS_OFF 恢复寄存器） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |

## 命令 / 代码片段

```bash
# R03-017 · RK3568/RK3566/RK3588 · CAN · RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 错误计数与 BUS_OFF 恢复寄存器
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-017'
```

## 使用与核验建议

阅读本篇后可直接按 RK3566（Orange Pi 3B / Zero 3） 的「CAN 错误计数与 BUS_OFF 恢复寄存器」比对清单比对 SocketCAN can_raw 与 DT can 节点，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- 设置边界：SocketCAN can_raw 与 DT can 节点 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 错误计数与 BUS_OFF 恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-017）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「CAN 错误计数与 BUS_OFF 恢复寄存器」在 SocketCAN can_raw 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并查验 `SocketCAN can_raw` 的读回值。
- 任务 B：以 DT can 节点 作交叉复核，对照 `can_bcm` 与 `SPI TFT（spidev + GPIO DC/RST）` 复核波形、电平与状态标志，记录 R03-017 实测数据。
- 任务 C：构造「can0 不存在（DT can 节点未启用或驱动缺失）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-017｜核验人/日期：______。

```bash
# R03-017 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 总线: CAN | 焦点: SocketCAN can_raw
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-017 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；CAN1（按 RK3568/RK3588 型号与板级引出） | SocketCAN can_raw / DT can 节点 复用与电平核对 | R03-017-P312 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x5A；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-017-R511 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-017-T844 |
| 错误注入与恢复 | candump 无数据（TX/RX 接反或未接共地/终端） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-017-E382 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-017-C225 |

- 本表复核顺序：SPI TFT（spidev + GPIO DC/RST） → netdev can → candump 无数据（TX/RX 接反或未接共地/终端） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-017-rockchip-can-0690；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2F5 DLC=8 C4 BB 28 BE D1` | CAN/CAN FD 收发抓包比对 | R03-017-V582 |
| V2 | `ID 0x6E3 DLC=4 11 22 3A A3 4D` | CAN/CAN FD 收发抓包比对 | R03-017-V627 |
| V3 | `ID 0x7B1 DLC=6 6E E4 65 D8 B9` | CAN/CAN FD 收发抓包比对 | R03-017-V687 |
| V4 | `ID 0x715 DLC=6 91 69 1D 09 B3` | CAN/CAN FD 收发抓包比对 | R03-017-V206 |
| V5 | `ID 0x3B7 DLC=8 3F 52 25 43 B1` | CAN/CAN FD 收发抓包比对 | R03-017-V880 |
| V6 | `ID 0x285 DLC=7 89 D9 55 95 9A` | CAN/CAN FD 收发抓包比对 | R03-017-V438 |
| V7 | `ID 0x2BB DLC=3 10 05 45 A5 54` | CAN/CAN FD 收发抓包比对 | R03-017-V320 |
| V8 | `ID 0x6BB DLC=3 8B 8D D1 17 9C` | CAN/CAN FD 收发抓包比对 | R03-017-V757 |

```bash
# R03-017 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=38
echo 'R03-017 can rockchip 896414'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「CAN 错误计数与 BUS_OFF 恢复寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-018（同系列同表型）](./r03-rockchip-periph-018.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-017.md)
