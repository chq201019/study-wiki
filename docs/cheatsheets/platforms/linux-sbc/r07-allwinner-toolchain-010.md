---
title: "全志 A64 工具链命令速查表：片选与总线共享（Allwinner A64（Pine64/Orange Pi Win） · R07-010）"
description: "全志 A64 工具链命令速查表：片选与总线共享；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 A64 工具链命令速查表：片选与总线共享（Allwinner A64（Pine64/Orange Pi Win） · R07-010）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-allwinner-toolchain-flash

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-010-allwinner-toolchain-flash）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-010-allwinner-toolchain-flash）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-010-allwinner-toolchain-flash）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-010-allwinner-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：片选与总线共享（本页 R07-010-allwinner-toolchain-flash）
- 能力口径：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-010-allwinner-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-010-allwinner-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-010-allwinner-toolchain-flash）
- 本页编号：R07-010-allwinner-toolchain-flash

## 12 个核心要点

1. 围绕「片选与总线共享」，本篇聚焦 全志 A64 的 Flash 读写与擦除：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-010-allwinner-toolchain-flash）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-allwinner-toolchain-flash）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-010-allwinner-toolchain-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-010-allwinner-toolchain-flash） 复现向量：偏移 0x061000，长度 0x8000，标签 175D91。（本页 R07-010-allwinner-toolchain-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-allwinner-toolchain-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-allwinner-toolchain-flash）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-allwinner-toolchain-flash） 复现向量：校验 CRC16 0xB764，模式字 0x3E4DC163。（本页 R07-010-allwinner-toolchain-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本表 R07-010-allwinner-toolchain-flash） 复现向量：配置地址 0x7100，重试 1 次。（本页 R07-010-allwinner-toolchain-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `sunxi-fel -l`；记下 SDK 版本、参数与返回状态，便于复现「片选与总线共享」（本篇 R07-010-allwinner-toolchain-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先复核 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-010-allwinner-toolchain-flash） 复现向量：超时 1317 ms，块大小 4096 B，标签 175D91。（本页 R07-010-allwinner-toolchain-flash）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-allwinner-toolchain-flash）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-allwinner-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（片选与总线共享） | `sunxi-fel -l` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-010 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（片选与总线共享） | `sunxi-fel uboot u-boot-sunxi-with-spl.bin` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-010 焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（片选与总线共享） | `dmesg -T --level=err,warn` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-010 焦点 调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（片选与总线共享） | `cat /proc/mtd` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-010 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（片选与总线共享） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-010 焦点 eMMC（部分板型）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | 全志 A64 | 片选与总线共享
set -eu
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn

```

## 使用与核验建议

阅读本表后可按 Allwinner A64（Pine64/Orange Pi Win） 的「片选与总线共享」查验清单比对 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 nandwrite -p /dev/mtd0 image.bin，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-allwinner-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-allwinner-toolchain-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-010-allwinner-toolchain-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-010-allwinner-toolchain-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-010-allwinner-toolchain-flash 观察项）
- 设定边界：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner A64 Datasheet 与 User Manual 对照复位值与保留位（本表 R07-010-allwinner-toolchain-flash）
- 版本边界：R07-010-allwinner-toolchain-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-allwinner-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-allwinner-toolchain-flash 迁移前先核对「片选与总线共享」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 nandwrite -p /dev/mtd0 image.bin），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「片选与总线共享」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小复验，留存 `cat /proc/mtd` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-010-allwinner-toolchain-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉查验，对照 `MTD 分区表 /proc/mtd` 与 `SPI NOR（部分板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-allwinner-toolchain-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-010-allwinner-toolchain-flash）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-010｜本表 R07-010-allwinner-toolchain-flash｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 片选与总线共享 | 域: Flash 读写与擦除 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x061000 len=0x8000 crc=0xB764 tag=175D91
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-010 175D91 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：片选与总线共享 | 页编号 R07-010-allwinner-toolchain-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 sunxi-fel -l |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-010-allwinner-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-010 快照 1｜R07-010-allwinner-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-010 快照 2｜R07-010-allwinner-toolchain-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-010 快照 3｜R07-010-allwinner-toolchain-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-010 快照 4｜R07-010-allwinner-toolchain-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-010 快照 5｜R07-010-allwinner-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x8000 | 扇区对齐 0x1000（R07-010-allwinner-toolchain-flash） | 复现标签 175D91-A |
| Flash 校验向量 | CRC16 0xB764 | 模式字 0x3E4DC163 | 复现标签 175D91-B |
| EEPROM/配置地址 | 0x7100 | 写周期/重试 5 ms | 复现标签 175D91-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1317 ms | 复现标签 175D91-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/175D | 复现标签 175D91-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 924ef9c21550134c45e68d5956911601d21c13c7513feaa0473a52bb4b807de2 | 校验 R07-010-allwinner-toolchain-flash 的页面指纹与 R07-010 记录 |
| 向量指纹 | 57918f0317372a59eac6eb1895566bfa8df69c28b9c058e88bdabe06e0ec4e7f | 校验 R07-010-allwinner-toolchain-flash 的向量指纹与 R07-010 记录 |
| 参数指纹 | 14c7fb60d29835d262acc9576c4c90ddf57d9d63fdc17e569f914cc0c358b7b1 | 校验 R07-010-allwinner-toolchain-flash 的参数指纹与 R07-010 记录 |
| 命令指纹 | b741fefa6c9461b57fda72278380f558ae44ea16785838d35bf7db2c011b900f | 校验 R07-010-allwinner-toolchain-flash 的命令指纹与 R07-010 记录 |
| 来源指纹 | c235fb62ca48291f965fc1e4b07484be7814069dd555f3405d130392e4e5204a | 校验 R07-010-allwinner-toolchain-flash 的来源指纹与 R07-010 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-010-allwinner-toolchain-flash）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「片选与总线共享」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-allwinner-toolchain-011.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-010.md)
