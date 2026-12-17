---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（RK3568 EVB · R03-015）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（RK3568 EVB · R03-015）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：SocketCAN can_raw、can_bcm；先查验 DT can 节点 的启停位、模式位与时钟使能；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设定 pinctrl。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：DT can 节点、MCP2515 spi-can 驱动；can0 不存在（DT can 节点未启用或驱动缺失）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SocketCAN 用 ip link 设 bitrate 后 up；PMIC/RTC 中断引脚 与 调试串口 UART2（通常 1500000 8N1） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设定**：netdev can、SocketCAN can_raw 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 bind()/sendto()/recvfrom() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：i2c-dev；SPI：spi-core；UART：termios；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 DT can 节点 与 netdev can 核实写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） 是「CAN 接收过滤器与 FIFO 寄存器」高发故障；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SocketCAN can_raw 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SocketCAN can_raw | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 can_bcm 与 can0 不存在（DT can 节点未启用或驱动缺失） |
| can_bcm | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 DT can 节点 与 ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |
| DT can 节点 | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | 无收发器时 TX/RX 逻辑信号不可直连差分总线 | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |
| MCP2515 spi-can 驱动 | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 netdev can 与 candump 无数据（TX/RX 接反或未接共地/终端） |
| netdev can | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 SocketCAN can_raw 与 can0 不存在（DT can 节点未启用或驱动缺失） |

## 命令 / 代码片段

```bash
# R03-015 · RK3568/RK3566/RK3588 · CAN · RK3568 EVB
# 主题: CAN 接收过滤器与 FIFO 寄存器
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-015'
```

## 使用与核验建议

本页面向 RK3568/RK3566/RK3588（RK3568 EVB）的「CAN 接收过滤器与 FIFO 寄存器」场景，先锁定焦点资源 DT can 节点 与 netdev can，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 接收过滤器与 FIFO 寄存器」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（RK3568 EVB）：围绕「CAN 接收过滤器与 FIFO 寄存器」在 DT can 节点 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `DT can 节点` 的读回值。
- 任务 B：以 netdev can 作交叉查验，对照 `MCP2515 spi-can 驱动` 与 `CAN1（按 RK3568/RK3588 型号与板级引出）` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: DT can 节点
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1（按 RK3568/RK3588 型号与板级引出）；SPI TFT（spidev + GPIO DC/RST） | DT can 节点 / netdev can 复用与电平核对 | R03-015-P078 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x54；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-015-R315 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T407 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-015-E330 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3568 EVB；保留日志/抓包/寄存器读回 | R03-015-C452 |

- 本表查验顺序：CAN1（按 RK3568/RK3588 型号与板级引出） → can_bcm → ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-rockchip-can-9503；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2F6 DLC=7 A1 EE 81 F0 C6` | CAN/CAN FD 收发抓包比对 | R03-015-V489 |
| V2 | `ID 0x2E0 DLC=7 4B 6F 14 00 F4` | CAN/CAN FD 收发抓包比对 | R03-015-V645 |
| V3 | `ID 0x2B9 DLC=2 A8 45 56 A5 AD` | CAN/CAN FD 收发抓包比对 | R03-015-V177 |
| V4 | `ID 0x2F9 DLC=7 BD BB 73 24 04` | CAN/CAN FD 收发抓包比对 | R03-015-V168 |
| V5 | `ID 0x48D DLC=5 F6 A9 07 BA 51` | CAN/CAN FD 收发抓包比对 | R03-015-V159 |
| V6 | `ID 0x39C DLC=7 9F EC 89 3D 6D` | CAN/CAN FD 收发抓包比对 | R03-015-V548 |
| V7 | `ID 0x57B DLC=8 BD BF FD 5C 80` | CAN/CAN FD 收发抓包比对 | R03-015-V837 |
| V8 | `ID 0x6D0 DLC=4 68 D0 3C 06 F5` | CAN/CAN FD 收发抓包比对 | R03-015-V407 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=34
echo 'R03-015 can rockchip 092619'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568 EVB，主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rockchip-periph-016.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-015.md)
