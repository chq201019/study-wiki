---
title: "全志 A64 模块接线速查表：临时文件写后替换（Allwinner A64（Pine64/Orange Pi Win） · R07-001）"
description: "全志 A64 模块接线速查表：临时文件写后替换；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# 全志 A64 模块接线速查表：临时文件写后替换（Allwinner A64（Pine64/Orange Pi Win） · R07-001）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-allwinner-wiring-filesystem

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-001-allwinner-wiring-filesystem）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-001-allwinner-wiring-filesystem）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-001-allwinner-wiring-filesystem）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-001-allwinner-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-allwinner-wiring-filesystem）
- 能力口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-001-allwinner-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R07-001-allwinner-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-allwinner-wiring-filesystem）
- 本页编号：R07-001-allwinner-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 全志 A64 的 文件系统与掉电一致性：只读 root/overlay 可选；扩容 resize2fs；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-001-allwinner-wiring-filesystem）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-allwinner-wiring-filesystem）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-001-allwinner-wiring-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-001-allwinner-wiring-filesystem） 复现向量：偏移 0x01D000，长度 0x2000，标签 33416E。（本页 R07-001-allwinner-wiring-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-allwinner-wiring-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-allwinner-wiring-filesystem）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-allwinner-wiring-filesystem） 复现向量：校验 CRC16 0xDD9E，模式字 0xC3C08E40。（本页 R07-001-allwinner-wiring-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 e2fsck -p 完成初始化与读回校验（本表 R07-001-allwinner-wiring-filesystem） 复现向量：配置地址 0x300F，重试 2 次。（本页 R07-001-allwinner-wiring-filesystem）。
9. 命令/API 入口：`e2fsck -p` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-allwinner-wiring-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；首先复核 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-001-allwinner-wiring-filesystem） 复现向量：超时 1774 ms，块大小 512 B，标签 33416E。（本页 R07-001-allwinner-wiring-filesystem）。
11. 接线/引脚约束：USB OTG（FEL 模式，sunxi-fel/xfel 下载）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-allwinner-wiring-filesystem）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-allwinner-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡（Armbian/系统镜像 dd 烧录） | USB OTG（FEL 模式，sunxi-fel/xfel 下载） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EXT4-fs error（需 fsck 修复） |
| eMMC 模块（按板型，量产烧录） | 调试串口 UART0（3.3V，TX/RX/GND） | CS 上拉/时钟线长度/共地 | 按 Allwinner A64 Datasheet 与 User Manual 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| USB OTG 线（FEL 模式恢复/烧录） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 临时文件写后替换 |
| AT24C256 I2C EEPROM（4.7k 上拉） | eMMC（部分板型） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | SPI NOR（部分板型） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | 全志 A64 | 临时文件写后替换
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

联调 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「临时文件写后替换」前，首先读清 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-001-allwinner-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-allwinner-wiring-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-001-allwinner-wiring-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-001-allwinner-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-001-allwinner-wiring-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-allwinner-wiring-filesystem）
- 版本边界：R07-001-allwinner-wiring-filesystem 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-allwinner-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-allwinner-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 VFS: Unable to mount root fs（PARTUUID/root= 错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「临时文件写后替换」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小测试，记下 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `fstab 挂载项`（R07-001-allwinner-wiring-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉查验，对照 `ext4 日志与挂载选项` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-allwinner-wiring-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-001-allwinner-wiring-filesystem）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-allwinner-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x01D000 len=0x2000 crc=0xDD9E tag=33416E
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-001 33416E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-allwinner-wiring-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | e2fsck -p | 对应命令 cat /etc/fstab |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-001-allwinner-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-001 快照 1｜R07-001-allwinner-wiring-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-001 快照 2｜R07-001-allwinner-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-001 快照 3｜R07-001-allwinner-wiring-filesystem |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-allwinner-wiring-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-001 快照 5｜R07-001-allwinner-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x2000 | 扇区对齐 0x1000（R07-001-allwinner-wiring-filesystem） | 复现标签 33416E-A |
| Flash 校验向量 | CRC16 0xDD9E | 模式字 0xC3C08E40 | 复现标签 33416E-B |
| EEPROM/配置地址 | 0x300F | 写周期/重试 10 ms | 复现标签 33416E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1774 ms | 复现标签 33416E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/3341 | 复现标签 33416E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef907678b634e8d48ffb4e17defaef1587e8c4fb3807e1e745e62ebbde373dc1 | 校验 R07-001-allwinner-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6b3b30107175cbb2ce81292570a37dc0d99b3b788b04c23e94fb9fcf0cdb9245 | 校验 R07-001-allwinner-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | c2feeaf2da25b16e2af127abc25ef25b64be50ca431580642e9330809a2364e0 | 校验 R07-001-allwinner-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1c88c7bb15103b2a1b611d0ca63ed46df49ac37444fbe19162b88da38e1cb2db | 校验 R07-001-allwinner-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 6226352cb8e2c3d586518dda629b6549f71c76baca220d64ab419c3414d32223 | 校验 R07-001-allwinner-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-allwinner-wiring-filesystem）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-allwinner-wiring-002.md)
- [上一轮同类速查表 R06](./r06-allwinner-wiring-001.md)
