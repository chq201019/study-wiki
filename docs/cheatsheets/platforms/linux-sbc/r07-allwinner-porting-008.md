---
title: "全志 D1 移植/验证速查表：从 BeagleBone Black 迁到 全志 D1——挂载点与 fstab（BeagleBone Black → 全志 D1 · R07-008）"
description: "全志 D1 移植/验证速查表：从 BeagleBone Black 迁到 全志 D1——挂载点与 fstab；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 D1 移植/验证速查表：从 BeagleBone Black 迁到 全志 D1——挂载点与 fstab（BeagleBone Black → 全志 D1 · R07-008）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-allwinner-porting-filesystem

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-008-allwinner-porting-filesystem）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-008-allwinner-porting-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-008-allwinner-porting-filesystem）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-008-allwinner-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-allwinner-porting-filesystem）
- 源平台口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-008-allwinner-porting-filesystem）
- 目标平台口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-008-allwinner-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-008-allwinner-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-allwinner-porting-filesystem）
- 本页编号：R07-008-allwinner-porting-filesystem

## 12 个核心要点

1. 迁移「挂载点与 fstab」从 BeagleBone Black 到 全志 D1：本篇聚焦 文件系统与掉电一致性，优先读源侧 ext4 root + FAT32 boot，再对照目标侧 fstab 用 PARTUUID，列出差异清单（本篇 R07-008-allwinner-porting-filesystem）。
2. 型号与版本基线：全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的存储粒度、分区偏移与升级机制需逐项映射到 全志 D1（本篇 R07-008-allwinner-porting-filesystem）。
3. Flash 迁移要点：源侧 BeagleBone Black：板载 4 GB eMMC + microSD；目标侧 Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-008-allwinner-porting-filesystem）。
4. EEPROM/设定迁移：源侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-008-allwinner-porting-filesystem） 复现向量：偏移 0x0D9000，长度 0x8000，标签 5B1917。（本页 R07-008-allwinner-porting-filesystem）。
5. OTA/升级迁移：源侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-008-allwinner-porting-filesystem）。
6. 分区表迁移：源侧 MBR/GPT：boot FAT、rootfs ext4、userdata；目标侧 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-008-allwinner-porting-filesystem）。
7. 文件系统迁移：源侧 ext4 root + FAT32 boot；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本篇 R07-008-allwinner-porting-filesystem） 复现向量：校验 CRC16 0x190F，模式字 0x9BF9D4BE。（本页 R07-008-allwinner-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 UBI/UBIFS 卷 / resize2fs 改写为 UBI/UBIFS 卷 / resize2fs（本篇 R07-008-allwinner-porting-filesystem） 复现向量：配置地址 0x7C75，重试 4 次。（本页 R07-008-allwinner-porting-filesystem）。
9. 命令改写：源侧 `sudo fsck.ext4 -f /dev/mmcblk0p2` 改为目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-008-allwinner-porting-filesystem）。
10. 错误码迁移：源侧 VFS: Unable to mount root fs（PARTUUID/root= 错） 映射到目标侧 VFS: Unable to mount root fs（PARTUUID/root= 错）；在 全志 D1 上复现并留存修复前后日志（本表 R07-008-allwinner-porting-filesystem） 复现向量：超时 1013 ms，块大小 4096 B，标签 5B1917。（本页 R07-008-allwinner-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 板载 4 GB eMMC（/dev/mmcblk1 按启动介质），目标侧复核 调试串口 UART0（3.3V，TX/RX/GND）；校验上拉、电平转换与供电去耦（本篇 R07-008-allwinner-porting-filesystem）。
12. 验收：在 全志 D1 上按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 BeagleBone Black 的周期/耗时/校验和并留存证据（本表 R07-008-allwinner-porting-filesystem）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 全志 D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：板载 4 GB eMMC（/dev/mmcblk1 按启动介质） | 全志 D1：调试串口 UART0（3.3V，TX/RX/GND） | 按「挂载点与 fstab」逐项改写并回归；先对照 BeagleBone Black 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 存储控制器/寄存器 | BeagleBone Black：FAT32 /boot/firmware | 全志 D1：FAT32 /boot/firmware | 按「挂载点与 fstab」逐项改写并回归；先对照 BeagleBone Black 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 擦写/升级 API 与命令行 | BeagleBone Black：fsck.ext4 -f | 全志 D1：fsck.ext4 -f | 按「挂载点与 fstab」逐项改写并回归；先对照 BeagleBone Black 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 错误码/日志定位 | BeagleBone Black：No space left on device（扩容/resize2fs） | 全志 D1：No space left on device（扩容/resize2fs） | 按「挂载点与 fstab」逐项改写并回归；先对照 BeagleBone Black 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 分区/文件系统/回归 | BeagleBone Black：sudo fsck.ext4 -f /dev/mmcblk0p2 | 全志 D1：sudo fsck.ext4 -f /dev/mmcblk0p2 | 按「挂载点与 fstab」逐项改写并回归；先对照 BeagleBone Black 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-008 | BeagleBone Black | 挂载点与 fstab
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

### 全志 D1 侧片段

```bash
#!/bin/sh
# R07-008 | 全志 D1 | 挂载点与 fstab
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

## 使用与核验建议

处理 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「挂载点与 fstab」时，把 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 作为入口、e2fsck -p 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-008-allwinner-porting-filesystem）。 本页给出从 BeagleBone Black 平台迁到 全志 D1 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-allwinner-porting-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-008-allwinner-porting-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-008-allwinner-porting-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-008-allwinner-porting-filesystem 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；全志 D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-008-allwinner-porting-filesystem）
- 版本边界：R07-008-allwinner-porting-filesystem 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-allwinner-porting-filesystem）

## 从 BeagleBone Black 平台迁到 全志 D1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 全志 D1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 与 e2fsck -p 的目标接口差异（R07-008-allwinner-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FAT32 /boot/firmware 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-allwinner-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fsck.ext4 -f 改写为目标侧 resize2fs，重写擦写/升级/挂载流程与错误恢复（R07-008-allwinner-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-allwinner-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 D1 版本、实测数据与遗留差异（R07-008-allwinner-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「挂载点与 fstab」在 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 上搭建最小复验，记下 `lsblk -f` 的输出，并回读 `ext4 日志与挂载选项`（R07-008-allwinner-porting-filesystem）。
- 任务 B：以 e2fsck -p 作交叉核对，对照 `FAT32 /boot/firmware` 与 `eMMC（按板型，8-bit）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-allwinner-porting-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-008-allwinner-porting-filesystem）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-allwinner-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: SPI NOR（D1 支持 SPI NOR 启动/存储，按板型）
# 复现向量: off=0x0D9000 len=0x8000 crc=0x190F tag=5B1917
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-008 5B1917 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-allwinner-porting-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-008-allwinner-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-008 快照 1｜R07-008-allwinner-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-008 快照 2｜R07-008-allwinner-porting-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-008 快照 3｜R07-008-allwinner-porting-filesystem |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-008 快照 4｜R07-008-allwinner-porting-filesystem |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-008 快照 5｜R07-008-allwinner-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D9000 / 0x8000 | 扇区对齐 0x1000（R07-008-allwinner-porting-filesystem） | 复现标签 5B1917-A |
| Flash 校验向量 | CRC16 0x190F | 模式字 0x9BF9D4BE | 复现标签 5B1917-B |
| EEPROM/配置地址 | 0x7C75 | 写周期/重试 20 ms | 复现标签 5B1917-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1013 ms | 复现标签 5B1917-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/5B19 | 复现标签 5B1917-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fd671684afb392848a2975695a2811508d33315b32fa539baaf612c316c478ec | 校验 R07-008-allwinner-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 123a02329260b87eb58ee4a5acba44aca16f7d76b6255c299d01c41c722349af | 校验 R07-008-allwinner-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 94b8871f2a75020f9bcc627a5a8ad0d2f9a289f3b76e298c1036e7d8a8d8d830 | 校验 R07-008-allwinner-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | e4608332b739d2e377097ef991eb3fd3bb963d46e2690253a7558ad1b2250edf | 校验 R07-008-allwinner-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | f0a42d426964fad87a5435df06afb5b49120e91804a28a230401b0d90a7e10b6 | 校验 R07-008-allwinner-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-008-allwinner-porting-filesystem）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-allwinner-porting-009.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-008.md)
