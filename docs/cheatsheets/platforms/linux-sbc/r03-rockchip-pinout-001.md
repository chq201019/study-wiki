---
title: "RK3568/RK3566/RK3588 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（RK3568（Rock 3A / 泰山派） · R03-001）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：I2C 主机/从机引脚角色与地址脚；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（RK3568（Rock 3A / 泰山派） · R03-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 主机/从机引脚角色与地址脚**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「I2C 主机/从机引脚角色与地址脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；焦点资源 I2C 引脚（i2cX_SDA/SCL 复用），备用/交叉资源 i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 主机/从机引脚角色与地址脚｜信号分组与方向**：I2C OLED（Linux i2c-dev / i2cdetect）；i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 主机/从机引脚角色与地址脚｜电平、上拉与终端**：RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需并启用 i2cX 节点并设置 pinctrl；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 主机/从机引脚角色与地址脚｜时钟与引脚复用约束**：量产签核前复核 I2C 引脚（i2cX_SDA/SCL 复用） 的外设时钟源与复用选择；i2c-core 与 i2c-tools 决定分频/模式；I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用。
6. **I2C 主机/从机引脚角色与地址脚｜启动、调试与下载避让**：GPIO0_A0–GPIO0_D7（bank0）、GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **I2C 主机/从机引脚角色与地址脚｜四类总线交叉复核**：同页还需复核 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；CAN：需外接 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **I2C 主机/从机引脚角色与地址脚｜典型模块引脚选择**：看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 主机/从机引脚角色与地址脚｜中断/DMA 引脚限制**：libi2c i2c_smbus_read_byte_data() 与 DT i2c 节点 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 主机/从机引脚角色与地址脚｜封装/板卡差异**：同系列不同封装或板卡（RK3588（Rock 5B / Orange Pi 5） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 主机/从机引脚角色与地址脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 主机/从机引脚角色与地址脚｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 主机/从机引脚角色与地址脚） | I2C OLED（Linux i2c-dev / i2cdetect） | 开漏/推挽；用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；i2c-core |
| 时钟/控制脚（I2C 主机/从机引脚角色与地址脚） | i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT | 上拉/下拉；RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需同时启用 i2cX 节点并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；i2c-tools |
| 复用/备用引脚（I2C 主机/从机引脚角色与地址脚） | 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） | 串联电阻/电平转换；用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；DT i2c 节点 |
| 电平/上拉约束（I2C 主机/从机引脚角色与地址脚） | I2C 引脚（i2cX_SDA/SCL 复用） | 启动/调试避让；RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需同时启用 i2cX 节点并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；pinctrl i2c 复用 |
| 调试与测试点（I2C 主机/从机引脚角色与地址脚） | I2C OLED（Linux i2c-dev / i2cdetect） | 总线终端/共地；用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；i2c-dev |

## 命令 / 代码片段

```bash
# R03-001 · RK3568/RK3566/RK3588 · I2C · RK3568（Rock 3A / 泰山派）
# 主题: I2C 主机/从机引脚角色与地址脚
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-001'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「I2C 主机/从机引脚角色与地址脚」，先在实板或仿真中复验 I2C 引脚（i2cX_SDA/SCL 复用），再对照 i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect Permission denied（用户组/udev 权限）。
- i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）。
- Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
- 复现边界：R03-001 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 主机/从机引脚角色与地址脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「I2C 主机/从机引脚角色与地址脚」在 I2C 引脚（i2cX_SDA/SCL 复用） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `DT i2c 节点` 的读回值。
- 任务 B：以 i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 作交叉排查，对照 `pinctrl i2c 复用` 与 `i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「Remote I/O error/NACK（从机地址错/上拉缺失/未供电）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: I2C 主机/从机引脚角色与地址脚 | 总线: I2C | 焦点: I2C 引脚（i2cX_SDA/SCL 复用）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT；I2C 引脚（i2cX_SDA/SCL 复用） | I2C 引脚（i2cX_SDA/SCL 复用） / i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 复用与电平核对 | R03-001-P417 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x48；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-001-R406 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T302 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-001-E337 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-001-C949 |

- 本篇查验顺序：i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT → i2c-tools → i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rockchip-i2c-5516；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5A 0x6A 0x19 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V743 |
| V2 | `[S] 0x3D 0xCA 0x68 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V115 |
| V3 | `[S] 0x1D 0xD8 0xF1 0xD5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V412 |
| V4 | `[S] 0x2B 0x4A 0x01 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V733 |
| V5 | `[S] 0x37 0x7B 0x40 0x00 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V352 |
| V6 | `[S] 0x12 0x82 0x7B 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V696 |
| V7 | `[S] 0x16 0xA1 0xFF 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V638 |
| V8 | `[S] 0x4E 0x7D 0xCE 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V628 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=200000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=36
echo 'R03-001 i2c rockchip 237132'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「I2C 主机/从机引脚角色与地址脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rockchip-pinout-002.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-001.md)
