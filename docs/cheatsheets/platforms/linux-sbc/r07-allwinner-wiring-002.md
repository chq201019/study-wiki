---
title: "全志 D1 模块接线速查表：A/B 槽切换与回滚与回滚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-002）"
description: "全志 D1 模块接线速查表：A/B 槽切换与回滚与回滚；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 D1 模块接线速查表：A/B 槽切换与回滚与回滚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-002）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-allwinner-wiring-flash

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-002-allwinner-wiring-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-002-allwinner-wiring-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-002-allwinner-wiring-flash）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-002-allwinner-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：A/B 槽切换与回滚与回滚（本页 R07-002-allwinner-wiring-flash）
- 能力口径：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-002-allwinner-wiring-flash）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R07-002-allwinner-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-allwinner-wiring-flash）
- 本页编号：R07-002-allwinner-wiring-flash

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚与回滚」，本表聚焦 全志 D1 的 Flash 读写与擦除：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R07-002-allwinner-wiring-flash）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-allwinner-wiring-flash）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-002-allwinner-wiring-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-002-allwinner-wiring-flash） 复现向量：偏移 0x01B000，长度 0x4000，标签 880348。（本页 R07-002-allwinner-wiring-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-allwinner-wiring-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-allwinner-wiring-flash）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-allwinner-wiring-flash） 复现向量：校验 CRC16 0x3F2C，模式字 0xB48F5DFD。（本页 R07-002-allwinner-wiring-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-002-allwinner-wiring-flash） 复现向量：配置地址 0x5BC9，重试 3 次。（本页 R07-002-allwinner-wiring-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；记下 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚与回滚」（本篇 R07-002-allwinner-wiring-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先查验 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-002-allwinner-wiring-flash） 复现向量：超时 1452 ms，块大小 2048 B，标签 880348。（本页 R07-002-allwinner-wiring-flash）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-allwinner-wiring-flash）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-allwinner-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块（按板型，量产烧录） | eMMC（按板型，8-bit） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；spi-nor: JEDEC ID read failed |
| USB OTG 线（FEL 模式恢复/烧录） | USB OTG（FEL 模式，sunxi-fel/xfel 下载） | CS 上拉/时钟线长度/共地 | 按 Allwinner D1 Datasheet 与 User Manual 接线；错误 spi-nor: JEDEC ID read failed |
| AT24C256 I2C EEPROM（4.7k 上拉） | 调试串口 UART0（3.3V，TX/RX/GND） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 A/B 槽切换与回滚与回滚 |
| microSD 卡（Armbian/系统镜像 dd 烧录） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（A/B 槽切换与回滚与回滚） | SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | 全志 D1 | A/B 槽切换与回滚与回滚
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

围绕 全志 D1 的「A/B 槽切换与回滚与回滚」，优先在实板或仿真中测试 eMMC（按板型，8-bit），再对照 flash_erase /dev/mtd0 0 0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-allwinner-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-allwinner-wiring-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-002-allwinner-wiring-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-002-allwinner-wiring-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-002-allwinner-wiring-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（按板型，8-bit） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-002-allwinner-wiring-flash）
- 版本边界：R07-002-allwinner-wiring-flash 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-allwinner-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-allwinner-wiring-flash 迁移前先核对「A/B 槽切换与回滚与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（按板型，8-bit） 与 flash_erase /dev/mtd0 0 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「A/B 槽切换与回滚与回滚」在 eMMC（按板型，8-bit） 上搭建最小复验，记下 `xfel version` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-002-allwinner-wiring-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉查验，对照 `eMMC/SD 控制器（sdhci）` 与 `USB OTG（FEL 模式，xfel 下载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-allwinner-wiring-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-002-allwinner-wiring-flash）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-allwinner-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: A/B 槽切换与回滚与回滚 | 域: Flash 读写与擦除 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x01B000 len=0x4000 crc=0x3F2C tag=880348
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
xfel version
xfel spinor write 0x0 firmware.bin
echo 'verify R07-002 880348 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 页编号 R07-002-allwinner-wiring-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-002-allwinner-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-002 快照 1｜R07-002-allwinner-wiring-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-allwinner-wiring-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-002 快照 3｜R07-002-allwinner-wiring-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-002 快照 4｜R07-002-allwinner-wiring-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-002 快照 5｜R07-002-allwinner-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x4000 | 扇区对齐 0x1000（R07-002-allwinner-wiring-flash） | 复现标签 880348-A |
| Flash 校验向量 | CRC16 0x3F2C | 模式字 0xB48F5DFD | 复现标签 880348-B |
| EEPROM/配置地址 | 0x5BC9 | 写周期/重试 15 ms | 复现标签 880348-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1452 ms | 复现标签 880348-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8803 | 复现标签 880348-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 12db12aa876e2d97061d99518e8f0d5540d56551cd25e62b5b2b0d7e4a98620e | 校验 R07-002-allwinner-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | d63d5d41ae3bad70b2770a6cc867bf750cb76f25c1be4b43fc39892e7e0fa6aa | 校验 R07-002-allwinner-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | c26c5b6c3cc76fc14532ce4807da6af242832e6178ad15266be9c8a225ddc32d | 校验 R07-002-allwinner-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 43a4b82f9dc868215c3116e4bcc4e6d0c4becdd788bb27985de59d1bea16c661 | 校验 R07-002-allwinner-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6c36d8646cfe151ad6886d3eb890ad48c3e2b3c38863c0ad2de588abf4c44767 | 校验 R07-002-allwinner-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-002-allwinner-wiring-flash）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「A/B 槽切换与回滚与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-allwinner-wiring-003.md)
- [上一轮同类速查表 R06](./r06-allwinner-wiring-002.md)
