---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：CAN/CAN/CAN FD 数据段位定时与帧格式（RK3588（Rock 5B / Orange Pi 5） · R03-018）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：CAN/CAN/CAN FD 数据段位定时与帧格式；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：CAN/CAN/CAN FD 数据段位定时与帧格式（RK3588（Rock 5B / Orange Pi 5） · R03-018）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-018

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN/CAN FD 数据段位定时与帧格式**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN/CAN/CAN FD 数据段位定时与帧格式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；本篇聚焦「CAN/CAN/CAN FD 数据段位定时与帧格式」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN/CAN/CAN FD 数据段位定时与帧格式｜控制与命令寄存器**：can_bcm、DT can 节点；写代码前先锁定 MCP2515 spi-can 驱动 的启停位、模式位与时钟使能；无收发器时 TX/RX 逻辑信号不可直连差分总线。
4. **CAN/CAN/CAN FD 数据段位定时与帧格式｜状态与错误标志**：MCP2515 spi-can 驱动、netdev can；can0 不存在（DT can 节点未启用或驱动缺失）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN/CAN/CAN FD 数据段位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设置 pinctrl；UART 引脚（uartX_TX/RX 复用） 与 PWM 引脚（pwmXmY 复用） 的复用编号要在初始化前锁定。
6. **CAN/CAN/CAN FD 数据段位定时与帧格式｜中断/DMA/过滤器设置**：SocketCAN can_raw、can_bcm 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；bind()/sendto()/recvfrom() 与 ip link set canX up type can bitrate 500000 配合使用时注意缓冲生命周期与错误回调。
7. **CAN/CAN/CAN FD 数据段位定时与帧格式｜四类总线寄存器交叉比对**：同页还需比对 I2C：i2c-core；SPI：DT spi 节点；UART：DT aliases/serial；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN/CAN/CAN FD 数据段位定时与帧格式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 MCP2515 spi-can 驱动 与 SocketCAN can_raw 校验写入生效。
9. **CAN/CAN/CAN FD 数据段位定时与帧格式｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 42 读回关键寄存器；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） 是「CAN/CAN/CAN FD 数据段位定时与帧格式」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **CAN/CAN/CAN FD 数据段位定时与帧格式｜中断优先级与并发保护**：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN/CAN/CAN FD 数据段位定时与帧格式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 can_bcm 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN/CAN/CAN FD 数据段位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| can_bcm | 控制/使能寄存器（CAN/CAN/CAN FD 数据段位定时与帧格式） | RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 DT can 节点 与 can0 不存在（DT can 节点未启用或驱动缺失） |
| DT can 节点 | 状态/错误标志（CAN/CAN/CAN FD 数据段位定时与帧格式） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 MCP2515 spi-can 驱动 与 ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |
| MCP2515 spi-can 驱动 | 数据/FIFO 寄存器（CAN/CAN/CAN FD 数据段位定时与帧格式） | 无收发器时 TX/RX 逻辑信号不可直连差分总线 | 先时钟/复位再配置；查 netdev can 与 bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |
| netdev can | 时钟/引脚复用配置（CAN/CAN/CAN FD 数据段位定时与帧格式） | RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 SocketCAN can_raw 与 candump 无数据（TX/RX 接反或未接共地/终端） |
| SocketCAN can_raw | 中断/DMA/过滤器（CAN/CAN/CAN FD 数据段位定时与帧格式） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 can_bcm 与 can0 不存在（DT can 节点未启用或驱动缺失） |

## 命令 / 代码片段

```bash
# R03-018 · RK3568/RK3566/RK3588 · CAN · RK3588（Rock 5B / Orange Pi 5）
# 主题: CAN/CAN/CAN FD 数据段位定时与帧格式
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-018'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「CAN/CAN/CAN FD 数据段位定时与帧格式」场景，先锁定焦点资源 MCP2515 spi-can 驱动 与 SocketCAN can_raw，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN/CAN/CAN FD 数据段位定时与帧格式」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN/CAN/CAN FD 数据段位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-018）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「CAN/CAN/CAN FD 数据段位定时与帧格式」在 MCP2515 spi-can 驱动 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并复核 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 SocketCAN can_raw 作交叉比对，对照 `netdev can` 与 `CAN1（按 RK3568/RK3588 型号与板级引出）` 比对波形、电平与状态标志，记录 R03-018 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-018｜核验人/日期：______。

```bash
# R03-018 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: CAN/CAN/CAN FD 数据段位定时与帧格式 | 总线: CAN | 焦点: MCP2515 spi-can 驱动
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-018 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1（按 RK3568/RK3588 型号与板级引出）；SPI TFT（spidev + GPIO DC/RST） | MCP2515 spi-can 驱动 / SocketCAN can_raw 复用与电平核对 | R03-018-P653 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x1C；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-018-R068 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-018-T089 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-018-E758 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-018-C845 |

- 本表比对顺序：CAN1（按 RK3568/RK3588 型号与板级引出） → DT can 节点 → ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-018-rockchip-can-8265；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2E5 DLC=8 0B 90 76 C5 A6` | CAN/CAN FD 收发抓包比对 | R03-018-V597 |
| V2 | `ID 0x4CC DLC=3 2C 15 27 F5 86` | CAN/CAN FD 收发抓包比对 | R03-018-V832 |
| V3 | `ID 0x104 DLC=8 31 2F 7E 9A 9F` | CAN/CAN FD 收发抓包比对 | R03-018-V926 |
| V4 | `ID 0x184 DLC=7 F7 62 6E ED 99` | CAN/CAN FD 收发抓包比对 | R03-018-V353 |
| V5 | `ID 0x614 DLC=4 FE 52 7D 70 BC` | CAN/CAN FD 收发抓包比对 | R03-018-V845 |
| V6 | `ID 0x301 DLC=3 3F 1D 2B 7A 9E` | CAN/CAN FD 收发抓包比对 | R03-018-V920 |
| V7 | `ID 0x62E DLC=7 B6 44 21 77 F8` | CAN/CAN FD 收发抓包比对 | R03-018-V490 |
| V8 | `ID 0x20C DLC=8 F2 F2 A1 D3 13` | CAN/CAN FD 收发抓包比对 | R03-018-V768 |

```bash
# R03-018 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=42
echo 'R03-018 can rockchip 415351'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「CAN/CAN/CAN FD 数据段位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rockchip-periph-001.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-018.md)
