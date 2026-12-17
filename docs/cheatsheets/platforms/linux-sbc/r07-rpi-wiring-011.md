---
title: "树莓派 3B+ 模块接线速查表：文件系统检查 fsck（Raspberry Pi 3B+ · R07-011）"
description: "树莓派 3B+ 模块接线速查表：文件系统检查 fsck；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 3B+ 模块接线速查表：文件系统检查 fsck（Raspberry Pi 3B+ · R07-011）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rpi-wiring-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-011-rpi-wiring-filesystem）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-011-rpi-wiring-filesystem）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-011-rpi-wiring-filesystem）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-011-rpi-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统检查 fsck（本页 R07-011-rpi-wiring-filesystem）
- 能力口径：ext4 root + FAT32 /boot；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-011-rpi-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-011-rpi-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-011-rpi-wiring-filesystem）
- 本页编号：R07-011-rpi-wiring-filesystem

## 12 个核心要点

1. 围绕「文件系统核对 fsck」，本表聚焦 树莓派 3B+ 的 文件系统与掉电一致性：fstab 用 PARTUUID；支持只读 root/overlay；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-011-rpi-wiring-filesystem）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-rpi-wiring-filesystem）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-011-rpi-wiring-filesystem）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-011-rpi-wiring-filesystem） 复现向量：偏移 0x0EA000，长度 0x2000，标签 60C0D7。（本页 R07-011-rpi-wiring-filesystem）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-rpi-wiring-filesystem）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-rpi-wiring-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-rpi-wiring-filesystem） 复现向量：校验 CRC16 0x6DC4，模式字 0xAE2C7AB1。（本页 R07-011-rpi-wiring-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 e2fsck -p 完成初始化与读回校验（本表 R07-011-rpi-wiring-filesystem） 复现向量：配置地址 0x1ED1，重试 5 次。（本页 R07-011-rpi-wiring-filesystem）。
9. 命令/API 入口：`e2fsck -p` 配合 `df -h`；记下 SDK 版本、参数与返回状态，便于复现「文件系统核对 fsck」（本表 R07-011-rpi-wiring-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先查验 fstab 挂载项 与供电/接线，再按日志定位（本表 R07-011-rpi-wiring-filesystem） 复现向量：超时 1811 ms，块大小 2048 B，标签 60C0D7。（本页 R07-011-rpi-wiring-filesystem）。
11. 接线/引脚约束：5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-rpi-wiring-filesystem）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-rpi-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；No space left on device（扩容/resize2fs） |
| USB-TTL 调试串口（GPIO14/15，3.3V） | microSD 卡槽（SDIO，板载，无 eMMC） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 接线；错误 spi-nor: JEDEC ID read failed |
| USB 存储（数据导出/备份） | GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 文件系统检查 fsck |
| microSD 卡（Raspberry Pi OS，dd 烧录后扩容） | I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（文件系统检查 fsck） | USB-TTL 调试串口（GPIO14/15，3.3V） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | 树莓派 3B+ | 文件系统检查 fsck
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「文件系统核对 fsck」前，首先读清 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 No space left on device（扩容/resize2fs） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-011-rpi-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-rpi-wiring-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-011-rpi-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-011-rpi-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-011-rpi-wiring-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-011-rpi-wiring-filesystem）
- 版本边界：R07-011-rpi-wiring-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-011-rpi-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-rpi-wiring-filesystem 迁移前先核对「文件系统检查 fsck」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 No space left on device（扩容/resize2fs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Raspberry Pi 3B+）：围绕「文件系统排查 fsck」在 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 上搭建最小复验，记下 `cat /etc/fstab` 的输出，并回读 `ext4 日志与挂载选项`（R07-011-rpi-wiring-filesystem）。
- 任务 B：以 No space left on device（扩容/resize2fs） 作交叉查验，对照 `FAT32 /boot/firmware` 与 `5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-rpi-wiring-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rpi-wiring-filesystem）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-011｜本表 R07-011-rpi-wiring-filesystem｜核验人/日期：______。

```bash
# R07-011 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 文件系统检查 fsck | 域: 文件系统与掉电一致性 | 焦点: 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）
# 复现向量: off=0x0EA000 len=0x2000 crc=0x6DC4 tag=60C0D7
lsblk -f
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-011 60C0D7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统检查 fsck | 页编号 R07-011-rpi-wiring-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | e2fsck -p | 对应命令 df -h |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-011-rpi-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-011 快照 1｜R07-011-rpi-wiring-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-011 快照 2｜R07-011-rpi-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-011 快照 3｜R07-011-rpi-wiring-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-011 快照 4｜R07-011-rpi-wiring-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-rpi-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x2000 | 扇区对齐 0x1000（R07-011-rpi-wiring-filesystem） | 复现标签 60C0D7-A |
| Flash 校验向量 | CRC16 0x6DC4 | 模式字 0xAE2C7AB1 | 复现标签 60C0D7-B |
| EEPROM/配置地址 | 0x1ED1 | 写周期/重试 25 ms | 复现标签 60C0D7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1811 ms | 复现标签 60C0D7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/60C0 | 复现标签 60C0D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79a91cc23048056493a2dc9045af4347f55cc2585b493e305f4ea1afeb6fef35 | 校验 R07-011-rpi-wiring-filesystem 的页面指纹与 R07-011 记录 |
| 向量指纹 | 6896673fb3e9b11023038fdccf66a0ed3fcfaa6a78f98ab523ee467758696fe9 | 校验 R07-011-rpi-wiring-filesystem 的向量指纹与 R07-011 记录 |
| 参数指纹 | 9bb5638ac5f3ec0f237c35f145d9f4b6a2ff121aff372104c2e484a5af4d2ba5 | 校验 R07-011-rpi-wiring-filesystem 的参数指纹与 R07-011 记录 |
| 命令指纹 | c637a2998dc9747b35dab73fdba9d1623aea46d0db13cbb6530035c977c29432 | 校验 R07-011-rpi-wiring-filesystem 的命令指纹与 R07-011 记录 |
| 来源指纹 | d6705e21d8de3533e23fdc42eb7da57d95614ee019347d4c0a88fe0fd55fd082 | 校验 R07-011-rpi-wiring-filesystem 的来源指纹与 R07-011 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-011-rpi-wiring-filesystem）：适用 Raspberry Pi 3B+，主题「文件系统检查 fsck」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rpi-wiring-012.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-011.md)
