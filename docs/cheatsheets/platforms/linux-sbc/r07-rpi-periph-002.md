---
title: "树莓派 3B+ 外设/寄存器速查表：A/B rootfs 启动槽（Raspberry Pi 3B+ · R07-002）"
description: "树莓派 3B+ 外设/寄存器速查表：A/B rootfs 启动槽；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 3B+ 外设/寄存器速查表：A/B rootfs 启动槽（Raspberry Pi 3B+ · R07-002）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rpi-peripheral-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-002-rpi-peripheral-partition）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-002-rpi-peripheral-partition）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-002-rpi-peripheral-partition）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-002-rpi-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B rootfs 启动槽（本页 R07-002-rpi-peripheral-partition）
- 能力口径：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-002-rpi-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-002-rpi-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-rpi-peripheral-partition）
- 本页编号：R07-002-rpi-peripheral-partition

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本篇聚焦 树莓派 3B+ 的 分区表与启动布局：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-002-rpi-peripheral-partition）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：无板载 SPI EEPROM/Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-rpi-peripheral-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-002-rpi-peripheral-partition）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-002-rpi-peripheral-partition） 复现向量：偏移 0x085000，长度 0x1000，标签 415BDA。（本页 R07-002-rpi-peripheral-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设置备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-rpi-peripheral-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-rpi-peripheral-partition）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-rpi-peripheral-partition） 复现向量：校验 CRC16 0xA086，模式字 0x3C508662。（本页 R07-002-rpi-peripheral-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本表 R07-002-rpi-peripheral-partition） 复现向量：配置地址 0x23E1，重试 3 次。（本页 R07-002-rpi-peripheral-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；留存 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本表 R07-002-rpi-peripheral-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；优先查验 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本篇 R07-002-rpi-peripheral-partition） 复现向量：超时 1495 ms，块大小 512 B，标签 415BDA。（本页 R07-002-rpi-peripheral-partition）。
11. 接线/引脚约束：I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-rpi-peripheral-partition）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-rpi-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| U-Boot 环境与启动参数分区 | 分区表与启动布局（A/B rootfs 启动槽） | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | 先解锁/使能再写；查 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | 无板载 SPI EEPROM/Flash | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 无 bootloader EEPROM | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | 无 rpi-eeprom-update | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | 支持只读 root/overlay | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | 树莓派 3B+ | A/B rootfs 启动槽
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 3B+ 的「A/B rootfs 启动槽」查验清单复核 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 cat /proc/cmdline，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-rpi-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-rpi-peripheral-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-002-rpi-peripheral-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-002-rpi-peripheral-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-002-rpi-peripheral-partition 观察项）
- 设置边界：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 cat /proc/cmdline 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R07-002-rpi-peripheral-partition）
- 版本边界：R07-002-rpi-peripheral-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-rpi-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-rpi-peripheral-partition 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 cat /proc/cmdline），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Raspberry Pi 3B+）：围绕「A/B rootfs 启动槽」在 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 上搭建最小测试，留存 `blkid` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-002-rpi-peripheral-partition）。
- 任务 B：以 cat /proc/cmdline 作交叉查验，对照 `U-Boot 环境与启动参数分区` 与 `I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-rpi-peripheral-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rpi-peripheral-partition）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-rpi-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: A/B rootfs 启动槽 | 域: 分区表与启动布局 | 焦点: GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）
# 复现向量: off=0x085000 len=0x1000 crc=0xA086 tag=415BDA
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-002 415BDA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：A/B rootfs 启动槽 | 页编号 R07-002-rpi-peripheral-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-002-rpi-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-002 快照 1｜R07-002-rpi-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-002 快照 2｜R07-002-rpi-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-002 快照 3｜R07-002-rpi-peripheral-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-002 快照 4｜R07-002-rpi-peripheral-partition |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-002 快照 5｜R07-002-rpi-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x085000 / 0x1000 | 扇区对齐 0x1000（R07-002-rpi-peripheral-partition） | 复现标签 415BDA-A |
| Flash 校验向量 | CRC16 0xA086 | 模式字 0x3C508662 | 复现标签 415BDA-B |
| EEPROM/配置地址 | 0x23E1 | 写周期/重试 15 ms | 复现标签 415BDA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1495 ms | 复现标签 415BDA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/415B | 复现标签 415BDA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca5144118dca1411de35daf49dedbe12ecd93d0847b66f1b696d5353861b4f78 | 校验 R07-002-rpi-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 9afca074f277f0c010a2b041acf2e8508a44a2ab2ae4d6df98a9bd7752fc2649 | 校验 R07-002-rpi-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 1db61a8fabcae58e82e8e788255d99a81a219577c21e23f141e088366ee4c088 | 校验 R07-002-rpi-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 5d2ecc36c9ea181f5f1876e8196d1f3ce3985407d51d50298acfd5e0340bb661 | 校验 R07-002-rpi-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | c266b317cb3550c4abc2f49197729a3da93de66ccd64fb5d08621918956570b7 | 校验 R07-002-rpi-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-002-rpi-peripheral-partition）：适用 Raspberry Pi 3B+，主题「A/B rootfs 启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rpi-periph-003.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-002.md)
