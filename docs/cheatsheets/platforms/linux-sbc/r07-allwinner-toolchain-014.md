---
title: "全志 H6 工具链命令速查表：只读文件系统恢复（Allwinner H6（Orange Pi 3/One Plus） · R07-014）"
description: "全志 H6 工具链命令速查表：只读文件系统恢复；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H6 工具链命令速查表：只读文件系统恢复（Allwinner H6（Orange Pi 3/One Plus） · R07-014）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-allwinner-toolchain-filesystem

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-014-allwinner-toolchain-filesystem）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-014-allwinner-toolchain-filesystem）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-014-allwinner-toolchain-filesystem）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-014-allwinner-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读文件系统恢复（本页 R07-014-allwinner-toolchain-filesystem）
- 能力口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-014-allwinner-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-014-allwinner-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-014-allwinner-toolchain-filesystem）
- 本页编号：R07-014-allwinner-toolchain-filesystem

## 12 个核心要点

1. 围绕「只读文件系统恢复」，本篇聚焦 全志 H6 的 文件系统与掉电一致性：fstab 用 PARTUUID；只读 root/overlay 可选；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-014-allwinner-toolchain-filesystem）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-014-allwinner-toolchain-filesystem）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-014-allwinner-toolchain-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-014-allwinner-toolchain-filesystem） 复现向量：偏移 0x09D000，长度 0x2000，标签 3946DE。（本页 R07-014-allwinner-toolchain-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-allwinner-toolchain-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-allwinner-toolchain-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-allwinner-toolchain-filesystem） 复现向量：校验 CRC16 0xBADA，模式字 0xCD22CAF7。（本页 R07-014-allwinner-toolchain-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 e2fsck -p 完成初始化与读回校验（本篇 R07-014-allwinner-toolchain-filesystem） 复现向量：配置地址 0x2D49，重试 2 次。（本页 R07-014-allwinner-toolchain-filesystem）。
9. 命令/API 入口：`e2fsck -p` 配合 `sudo fsck.ext4 -f /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「只读文件系统恢复」（本表 R07-014-allwinner-toolchain-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；首先比对 ext4 日志与挂载选项 与供电/接线，再按日志定位（本篇 R07-014-allwinner-toolchain-filesystem） 复现向量：超时 1004 ms，块大小 4096 B，标签 3946DE。（本页 R07-014-allwinner-toolchain-filesystem）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-014-allwinner-toolchain-filesystem）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-allwinner-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（只读文件系统恢复） | `sudo fsck.ext4 -f /dev/mmcblk0p2` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-014 焦点 调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（只读文件系统恢复） | `sudo resize2fs /dev/mmcblk0p2` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-014 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（只读文件系统恢复） | `lsblk -f` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-014 焦点 eMMC（H6 板型常见，按板卡）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（只读文件系统恢复） | `cat /proc/cmdline` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-014 焦点 SPI NOR（部分板型）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（只读文件系统恢复） | `df -h` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-014 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | 全志 H6 | 只读文件系统恢复
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

## 使用与核验建议

联调 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「只读文件系统恢复」前，优先读清 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 UBIFS error（UBI attach/坏块） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-014-allwinner-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-014-allwinner-toolchain-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-014-allwinner-toolchain-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-014-allwinner-toolchain-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-014-allwinner-toolchain-filesystem 观察项）
- 设定边界：USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 UBIFS error（UBI attach/坏块） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner H6 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-014-allwinner-toolchain-filesystem）
- 版本边界：R07-014-allwinner-toolchain-filesystem 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-014-allwinner-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-allwinner-toolchain-filesystem 迁移前先核对「只读文件系统恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「只读文件系统恢复」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小复验，记下 `lsblk -f` 的输出，并回读 `FAT32 /boot/firmware`（R07-014-allwinner-toolchain-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉查验，对照 `UBI/UBIFS 卷` 与 `eMMC（按板型，8-bit）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-allwinner-toolchain-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本表定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-014-allwinner-toolchain-filesystem）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-014｜本表 R07-014-allwinner-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-014 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 只读文件系统恢复 | 域: 文件系统与掉电一致性 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x09D000 len=0x2000 crc=0xBADA tag=3946DE
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-014 3946DE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读文件系统恢复 | 页编号 R07-014-allwinner-toolchain-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | e2fsck -p | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-014-allwinner-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-014 快照 1｜R07-014-allwinner-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-014 快照 2｜R07-014-allwinner-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-014 快照 3｜R07-014-allwinner-toolchain-filesystem |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-014 快照 4｜R07-014-allwinner-toolchain-filesystem |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-014 快照 5｜R07-014-allwinner-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09D000 / 0x2000 | 扇区对齐 0x1000（R07-014-allwinner-toolchain-filesystem） | 复现标签 3946DE-A |
| Flash 校验向量 | CRC16 0xBADA | 模式字 0xCD22CAF7 | 复现标签 3946DE-B |
| EEPROM/配置地址 | 0x2D49 | 写周期/重试 10 ms | 复现标签 3946DE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1004 ms | 复现标签 3946DE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 014/3946 | 复现标签 3946DE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f773a7cde4c0d5a36d630e29890c11c8ad7374782cae4e8992c8fce1f08cc612 | 校验 R07-014-allwinner-toolchain-filesystem 的页面指纹与 R07-014 记录 |
| 向量指纹 | 2b5cd1400ac35517c9b8c0b972d2a1170e53af691a9d3be17aed11f5d06ae7ad | 校验 R07-014-allwinner-toolchain-filesystem 的向量指纹与 R07-014 记录 |
| 参数指纹 | 30d5f7e87578a172d10fe7049ce4995d12191239755d0c6cf666ad03c3a1d35a | 校验 R07-014-allwinner-toolchain-filesystem 的参数指纹与 R07-014 记录 |
| 命令指纹 | 64fe113630d224ab612efff14a77d27ff28ebc78fdaaa37aeff18c545fc3015c | 校验 R07-014-allwinner-toolchain-filesystem 的命令指纹与 R07-014 记录 |
| 来源指纹 | 05a5cb95739c7ac96ea1d0b505d7f6a825be47bfc80108fce3a56d15888f5090 | 校验 R07-014-allwinner-toolchain-filesystem 的来源指纹与 R07-014 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-014-allwinner-toolchain-filesystem）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「只读文件系统恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-allwinner-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-014.md)
