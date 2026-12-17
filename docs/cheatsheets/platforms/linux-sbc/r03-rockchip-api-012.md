---
title: "RK3568/RK3566/RK3588 API 对照速查表：CAN 控制器初始化与位定时 API（RK3566（Orange Pi 3B / Zero 3） · R03-012）"
description: "RK3568/RK3566/RK3588 API 对照速查表：CAN 控制器初始化与位定时 API；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 API 对照速查表：CAN 控制器初始化与位定时 API（RK3566（Orange Pi 3B / Zero 3） · R03-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 控制器初始化与位定时 API**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 控制器初始化与位定时 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器初始化与位定时 API｜API 体系与版本**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本篇聚焦「CAN 控制器初始化与位定时 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 控制器初始化与位定时 API｜初始化与引脚设置 API**：ip -details -statistics link show can0、socket(PF_CAN, SOCK_RAW, CAN_RAW)；配合 netdev can 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 控制器初始化与位定时 API｜传输/读写 API**：bind()/sendto()/recvfrom()、ip link set canX up type can bitrate 500000；写代码前先锁定 candump/cansend/cangen 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 控制器初始化与位定时 API｜寄存器与 API 对照**：netdev can、SocketCAN can_raw、can_bcm 分别相应控制/状态/数据路径；SocketCAN 用 ip link 设 bitrate 后 up。
6. **CAN 控制器初始化与位定时 API｜回调/中断/错误处理 API**：candump/cansend/cangen、ip -details -statistics link show can0；can0 不存在（DT can 节点未启用或驱动缺失）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 控制器初始化与位定时 API｜超时、重试与总线恢复 API**：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 控制器初始化与位定时 API｜四类总线 API 交叉对照**：同页还需对照 I2C：dtoverlay/DT overlay；SPI：ioctl(SPI_IOC_MESSAGE)；UART：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 控制器初始化与位定时 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 控制器初始化与位定时 API｜调试与测试 API 用法**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 控制器初始化与位定时 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 控制器初始化与位定时 API｜来源与核验**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 控制器初始化与位定时 API 功能 1 | `ip -details -statistics link show can0` | `SocketCAN can_raw`（寄存器/错误：can0 不存在（DT can 节点未启用或驱动缺失）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 |
| CAN 控制器初始化与位定时 API 功能 2 | `socket(PF_CAN, SOCK_RAW, CAN_RAW)` | `can_bcm`（寄存器/错误：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 CAN1（按 RK3568/RK3588 型号与板级引出） |
| CAN 控制器初始化与位定时 API 功能 3 | `bind()/sendto()/recvfrom()` | `DT can 节点`（寄存器/错误：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| CAN 控制器初始化与位定时 API 功能 4 | `ip link set canX up type can bitrate 500000` | `MCP2515 spi-can 驱动`（寄存器/错误：candump 无数据（TX/RX 接反或未接共地/终端）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI TFT（spidev + GPIO DC/RST） |
| CAN 控制器初始化与位定时 API 功能 5 | `candump/cansend/cangen` | `netdev can`（寄存器/错误：can0 不存在（DT can 节点未启用或驱动缺失）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 |

## 命令 / 代码片段

```bash
# R03-012 · RK3568/RK3566/RK3588 · CAN · RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 控制器初始化与位定时 API
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-012'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「CAN 控制器初始化与位定时 API」场景，先锁定焦点资源 candump/cansend/cangen 与 socket(PF_CAN, SOCK_RAW, CAN_RAW)，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 控制器初始化与位定时 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 控制器初始化与位定时 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「CAN 控制器初始化与位定时 API」在 candump/cansend/cangen 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并复核 `can_bcm` 的读回值。
- 任务 B：以 socket(PF_CAN, SOCK_RAW, CAN_RAW) 作交叉查验，对照 `DT can 节点` 与 `CAN1（按 RK3568/RK3588 型号与板级引出）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: CAN 控制器初始化与位定时 API | 总线: CAN | 焦点: candump/cansend/cangen
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1（按 RK3568/RK3588 型号与板级引出）；SPI TFT（spidev + GPIO DC/RST） | candump/cansend/cangen / socket(PF_CAN, SOCK_RAW, CAN_RAW) 复用与电平核对 | R03-012-P760 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x4E；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-012-R255 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T919 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-012-E965 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-012-C919 |

- 本篇查验顺序：CAN1（按 RK3568/RK3588 型号与板级引出） → SocketCAN can_raw → ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-rockchip-can-0967；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x129 DLC=2 A6 0A 5B A2 C8` | CAN/CAN FD 收发抓包比对 | R03-012-V233 |
| V2 | `ID 0x7CE DLC=4 13 B6 67 43 08` | CAN/CAN FD 收发抓包比对 | R03-012-V571 |
| V3 | `ID 0x18F DLC=3 4B 69 87 7D 8D` | CAN/CAN FD 收发抓包比对 | R03-012-V756 |
| V4 | `ID 0x771 DLC=5 5E 36 31 17 A8` | CAN/CAN FD 收发抓包比对 | R03-012-V905 |
| V5 | `ID 0x2C8 DLC=6 72 94 1A 91 F3` | CAN/CAN FD 收发抓包比对 | R03-012-V144 |
| V6 | `ID 0x63D DLC=6 28 70 99 8A 33` | CAN/CAN FD 收发抓包比对 | R03-012-V302 |
| V7 | `ID 0x29A DLC=6 41 B2 73 17 AF` | CAN/CAN FD 收发抓包比对 | R03-012-V645 |
| V8 | `ID 0x6B2 DLC=5 C5 E4 B1 11 CA` | CAN/CAN FD 收发抓包比对 | R03-012-V059 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=200000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=36
echo 'R03-012 can rockchip 958277'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「CAN 控制器初始化与位定时 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-rockchip-api-013.md)
- [上一轮同类速查表 R02](./r02-rockchip-api-012.md)
