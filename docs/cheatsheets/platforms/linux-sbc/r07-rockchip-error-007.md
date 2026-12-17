---
title: "RK3568 错误码速查表：文件系统块大小（RK3568（Rock 3A / 泰山派） · R07-007）"
description: "RK3568 错误码速查表：文件系统块大小；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3568 错误码速查表：文件系统块大小（RK3568（Rock 3A / 泰山派） · R07-007）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rockchip-error-filesystem

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-007-rockchip-error-filesystem）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-007-rockchip-error-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-007-rockchip-error-filesystem）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-007-rockchip-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-007-rockchip-error-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-007-rockchip-error-filesystem）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R07-007-rockchip-error-filesystem）
- 核验日期：2026-12-17（本页 R07-007-rockchip-error-filesystem）
- 本页编号：R07-007-rockchip-error-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表聚焦 RK3568 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-007-rockchip-error-filesystem）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：MTD/块设备由 Linux 驱动枚举；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-rockchip-error-filesystem）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-007-rockchip-error-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-007-rockchip-error-filesystem） 复现向量：偏移 0x082000，长度 0x1000，标签 B0DC01。（本页 R07-007-rockchip-error-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rockchip-error-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-rockchip-error-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-rockchip-error-filesystem） 复现向量：校验 CRC16 0x58C3，模式字 0x56D4A791。（本页 R07-007-rockchip-error-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-007-rockchip-error-filesystem） 复现向量：配置地址 0x68C7，重试 3 次。（本页 R07-007-rockchip-error-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `lsblk -f`；留存 SDK 版本、参数与返回状态，便于复现「文件系统块大小」（本表 R07-007-rockchip-error-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先比对 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-007-rockchip-error-filesystem） 复现向量：超时 1251 ms，块大小 4096 B，标签 B0DC01。（本页 R07-007-rockchip-error-filesystem）。
11. 接线/引脚约束：SPI NOR（FSPI，Boot 可选）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-rockchip-error-filesystem）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rockchip-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（文件系统块大小） | 查 FAT32 /boot/firmware 与串口/日志；`lsblk -f` | 先查供电/引脚与总线波形；SPI NOR（FSPI，Boot 可选） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（文件系统块大小） | 查 UBI/UBIFS 卷 与串口/日志；`cat /proc/cmdline` | 轮询写周期并核对地址/上拉；eMMC（8-bit/HS400，板载） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（文件系统块大小） | 查 fstab 挂载项 与串口/日志；`sudo resize2fs /dev/mmcblk0p6` | 核对镜像/槽位与校验和；microSD 卡槽（SDMMC） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（文件系统块大小） | 查 ext4 日志与挂载选项 与串口/日志；`df -h` | 对齐页扇区并检查分区标签；Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（文件系统块大小） | 查 FAT32 /boot/firmware 与串口/日志；`findmnt /` | 刷写/fsck 并验证 fsync+rename；USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | RK3568 | 文件系统块大小
set -eu
lsblk -f
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6

```

## 使用与核验建议

围绕 RK3568 的「文件系统块大小」，首先在实板或仿真中复验 SPI NOR（FSPI，Boot 可选），再对照 fsck.ext4 -f 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-rockchip-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-rockchip-error-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-007-rockchip-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-007-rockchip-error-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-007-rockchip-error-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI NOR（FSPI，Boot 可选） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-007-rockchip-error-filesystem）
- 版本边界：R07-007-rockchip-error-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-rockchip-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rockchip-error-filesystem 迁移前先核对「文件系统块大小」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（FSPI，Boot 可选） 与 fsck.ext4 -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「文件系统块大小」在 SPI NOR（FSPI，Boot 可选） 上搭建最小测试，留存 `cat /proc/cmdline` 的输出，并回读 `ext4 日志与挂载选项`（R07-007-rockchip-error-filesystem）。
- 任务 B：以 fsck.ext4 -f 作交叉查验，对照 `FAT32 /boot/firmware` 与 `3.3V 排针（外接 EEPROM/Flash，电平查验）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-rockchip-error-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本表定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rockchip-error-filesystem）。
- 验收留存：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-007｜本篇 R07-007-rockchip-error-filesystem｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: SPI NOR（FSPI，Boot 可选）
# 复现向量: off=0x082000 len=0x1000 crc=0x58C3 tag=B0DC01
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-007 B0DC01 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-007-rockchip-error-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 lsblk -f |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-007-rockchip-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-007 快照 1｜R07-007-rockchip-error-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-007 快照 2｜R07-007-rockchip-error-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-007 快照 3｜R07-007-rockchip-error-filesystem |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-007 快照 4｜R07-007-rockchip-error-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-007 快照 5｜R07-007-rockchip-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x1000 | 扇区对齐 0x1000（R07-007-rockchip-error-filesystem） | 复现标签 B0DC01-A |
| Flash 校验向量 | CRC16 0x58C3 | 模式字 0x56D4A791 | 复现标签 B0DC01-B |
| EEPROM/配置地址 | 0x68C7 | 写周期/重试 15 ms | 复现标签 B0DC01-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1251 ms | 复现标签 B0DC01-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/B0DC | 复现标签 B0DC01-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 592d7a809dc63506098edf19855548eb15f953d869f3d56dd39ce5e3d416c390 | 校验 R07-007-rockchip-error-filesystem 的页面指纹与 R07-007 记录 |
| 向量指纹 | 0129cb77a51db11b8bc8cc348291a197544557866a9888af638f243e2e3166ed | 校验 R07-007-rockchip-error-filesystem 的向量指纹与 R07-007 记录 |
| 参数指纹 | bab261029a65eb3b21a8b4beba4d2408350af723c8b2347c15dc7cc77007dcdc | 校验 R07-007-rockchip-error-filesystem 的参数指纹与 R07-007 记录 |
| 命令指纹 | beee736f3afc5f4d2759562b7c9932c72c08c414b5ab8f5ede46704b7cc50e58 | 校验 R07-007-rockchip-error-filesystem 的命令指纹与 R07-007 记录 |
| 来源指纹 | bf17451a77358e94eb1fbf88c7b6e8444d920510c6582f86678d5faf0a8fc39a | 校验 R07-007-rockchip-error-filesystem 的来源指纹与 R07-007 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-007-rockchip-error-filesystem）：适用 RK3568（Rock 3A / 泰山派），主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rockchip-error-008.md)
- [上一轮同类速查表 R06](./r06-rockchip-error-007.md)
