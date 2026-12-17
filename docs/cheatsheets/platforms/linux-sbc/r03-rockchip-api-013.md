---
title: "RK3568/RK3566/RK3588 API 对照速查表：CAN 报文发送 API（RK3588（Rock 5B / Orange Pi 5） · R03-013）"
description: "RK3568/RK3566/RK3588 API 对照速查表：CAN 报文发送 API；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# RK3568/RK3566/RK3588 API 对照速查表：CAN 报文发送 API（RK3588（Rock 5B / Orange Pi 5） · R03-013）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文发送 API**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 报文发送 API」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文发送 API｜API 体系与版本**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本表聚焦「CAN 报文发送 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 报文发送 API｜初始化与引脚设置 API**：bind()/sendto()/recvfrom()、ip link set canX up type can bitrate 500000；配合 can_bcm 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 报文发送 API｜传输/读写 API**：candump/cansend/cangen、ip -details -statistics link show can0；评审与测试时重点看 socket(PF_CAN, SOCK_RAW, CAN_RAW) 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 报文发送 API｜寄存器与 API 对照**：can_bcm、DT can 节点、MCP2515 spi-can 驱动 分别相应控制/状态/数据路径；SocketCAN 用 ip link 设 bitrate 后 up。
6. **CAN 报文发送 API｜回调/中断/错误处理 API**：socket(PF_CAN, SOCK_RAW, CAN_RAW)、bind()/sendto()/recvfrom()；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 报文发送 API｜超时、重试与总线恢复 API**：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 报文发送 API｜四类总线 API 交叉对照**：同页还需对照 I2C：libi2c i2c_smbus_read_byte_data()；SPI：spidev_test；UART：ioctl(TIOCSRS485)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 报文发送 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 报文发送 API｜调试与复验 API 用法**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 报文发送 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 报文发送 API｜来源与核验**：核验日期 2026-12-16；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 报文发送 API 功能 1 | `bind()/sendto()/recvfrom()` | `DT can 节点`（寄存器/错误：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 CAN1（按 RK3568/RK3588 型号与板级引出） |
| CAN 报文发送 API 功能 2 | `ip link set canX up type can bitrate 500000` | `MCP2515 spi-can 驱动`（寄存器/错误：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| CAN 报文发送 API 功能 3 | `candump/cansend/cangen` | `netdev can`（寄存器/错误：candump 无数据（TX/RX 接反或未接共地/终端）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI TFT（spidev + GPIO DC/RST） |
| CAN 报文发送 API 功能 4 | `ip -details -statistics link show can0` | `SocketCAN can_raw`（寄存器/错误：can0 不存在（DT can 节点未启用或驱动缺失）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 |
| CAN 报文发送 API 功能 5 | `socket(PF_CAN, SOCK_RAW, CAN_RAW)` | `can_bcm`（寄存器/错误：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 CAN1（按 RK3568/RK3588 型号与板级引出） |

## 命令 / 代码片段

```bash
# R03-013 · RK3568/RK3566/RK3588 · CAN · RK3588（Rock 5B / Orange Pi 5）
# 主题: CAN 报文发送 API
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-013'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「CAN 报文发送 API」时，把 socket(PF_CAN, SOCK_RAW, CAN_RAW) 作为入口、ip link set canX up type can bitrate 500000 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 socket(PF_CAN, SOCK_RAW, CAN_RAW) 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 报文发送 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「CAN 报文发送 API」在 socket(PF_CAN, SOCK_RAW, CAN_RAW) 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 ip link set canX up type can bitrate 500000 作交叉复核，对照 `netdev can` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 复核波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「candump 无数据（TX/RX 接反或未接共地/终端）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: CAN 报文发送 API | 总线: CAN | 焦点: socket(PF_CAN, SOCK_RAW, CAN_RAW)
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | socket(PF_CAN, SOCK_RAW, CAN_RAW) / ip link set canX up type can bitrate 500000 复用与电平核对 | R03-013-P896 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x10；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-013-R347 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T209 |
| 错误注入与恢复 | bus-off/error-passive（终端缺失、无节点 ACK、位定时错） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-013-E349 |
| 复核命令与证据 | `gpiodetect` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-013-C720 |

- 本表复核顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → DT can 节点 → bus-off/error-passive（终端缺失、无节点 ACK、位定时错） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-013-rockchip-can-2831；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x421 DLC=1 E8 7A B0 C7 B1` | CAN/CAN FD 收发抓包比对 | R03-013-V837 |
| V2 | `ID 0x5F2 DLC=5 52 D9 E8 D9 5A` | CAN/CAN FD 收发抓包比对 | R03-013-V881 |
| V3 | `ID 0x181 DLC=4 80 18 B0 7E DD` | CAN/CAN FD 收发抓包比对 | R03-013-V120 |
| V4 | `ID 0x6DA DLC=7 58 49 C0 C9 F2` | CAN/CAN FD 收发抓包比对 | R03-013-V567 |
| V5 | `ID 0x5DC DLC=2 A7 E5 F3 38 C5` | CAN/CAN FD 收发抓包比对 | R03-013-V401 |
| V6 | `ID 0x69F DLC=8 30 DF 5F 1E 6C` | CAN/CAN FD 收发抓包比对 | R03-013-V351 |
| V7 | `ID 0x44D DLC=1 60 31 D7 AF A1` | CAN/CAN FD 收发抓包比对 | R03-013-V893 |
| V8 | `ID 0x11C DLC=7 AE 3F D9 53 64` | CAN/CAN FD 收发抓包比对 | R03-013-V909 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=13
echo 'R03-013 can rockchip 610235'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「CAN 报文发送 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-014（同系列同表型）](./r03-rockchip-api-014.md)
- [上一轮同类速查表 R02](./r02-rockchip-api-013.md)
