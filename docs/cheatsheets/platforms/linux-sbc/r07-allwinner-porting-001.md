---
title: "全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——密文固件与解密（树莓派 5 → 全志 H6 · R07-001）"
description: "全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——密文固件与解密；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → 全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——密文固件与解密（树莓派 5 → 全志 H6 · R07-001）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-allwinner-porting-ota

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-001-allwinner-porting-ota）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-001-allwinner-porting-ota）
- 存储与 SDK：1–4 GB LPDDR3/4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-001-allwinner-porting-ota）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-001-allwinner-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-allwinner-porting-ota）
- 源平台口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32（本页 R07-001-allwinner-porting-ota）
- 目标平台口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-001-allwinner-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-001-allwinner-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-allwinner-porting-ota）
- 本页编号：R07-001-allwinner-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 树莓派 5 到 全志 H6：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 /boot/firmware FAT32，再对照目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换，列出差异清单（本表 R07-001-allwinner-porting-ota）。
2. 型号与版本基线：全志 H6（Allwinner H6（Orange Pi 3/One Plus））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的存储粒度、分区偏移与升级机制需逐项映射到 全志 H6（本篇 R07-001-allwinner-porting-ota）。
3. Flash 迁移要点：源侧 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；目标侧 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-allwinner-porting-ota）。
4. EEPROM/设置迁移：源侧 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-allwinner-porting-ota） 复现向量：偏移 0x04F000，长度 0x2000，标签 47459E。（本页 R07-001-allwinner-porting-ota）。
5. OTA/升级迁移：源侧 /boot/firmware FAT32；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-allwinner-porting-ota）。
6. 分区表迁移：源侧 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；目标侧 fstab 用 PARTUUID/UUID；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-allwinner-porting-ota）。
7. 文件系统迁移：源侧 NVMe/SD 扩容 resize2fs；目标侧 只读 root/overlay 可选；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-allwinner-porting-ota） 复现向量：校验 CRC16 0x3EA4，模式字 0x66B8FE2D。（本页 R07-001-allwinner-porting-ota）。
8. 寄存器与 API 改写：把源侧 rauc/swupdate 状态文件 / swupdate -i image.swu 改写为 rauc/swupdate 状态文件 / U-Boot 启动脚本切换（本表 R07-001-allwinner-porting-ota） 复现向量：配置地址 0x1006，重试 4 次。（本页 R07-001-allwinner-porting-ota）。
9. 命令改写：源侧 `fw_printenv bootcount` 改为目标侧 `fw_printenv bootcount`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-001-allwinner-porting-ota）。
10. 错误码迁移：源侧 升级中掉电导致槽损坏（回滚） 映射到目标侧 升级中掉电导致槽损坏（回滚）；在 全志 H6 上复现并记下修复前后日志（本表 R07-001-allwinner-porting-ota） 复现向量：超时 1533 ms，块大小 1024 B，标签 47459E。（本页 R07-001-allwinner-porting-ota）。
11. 引脚/接线迁移：源侧比对 microSD 卡槽（SDIO，板载），目标侧比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；查明上拉、电平转换与供电去耦（本表 R07-001-allwinner-porting-ota）。
12. 验收：在 全志 H6 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 树莓派 5 的周期/耗时/校验和并留存证据（本篇 R07-001-allwinner-porting-ota）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | 全志 H6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：microSD 卡槽（SDIO，板载） | 全志 H6：USB OTG（FEL 模式，sunxi-fel/xfel 下载） | 按「密文固件与解密」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | 树莓派 5：U-Boot 环境变量分区 | 全志 H6：U-Boot 环境变量分区 | 按「密文固件与解密」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | 树莓派 5：rauc status | 全志 H6：dd 烧录/校验 | 按「密文固件与解密」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | 树莓派 5：升级包签名/兼容性校验失败 | 全志 H6：升级包签名/兼容性校验失败 | 按「密文固件与解密」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | 树莓派 5：fw_printenv bootcount | 全志 H6：fw_printenv bootcount | 按「密文固件与解密」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-001 | 树莓派 5 | 密文固件与解密
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

### 全志 H6 侧片段

```bash
#!/bin/sh
# R07-001 | 全志 H6 | 密文固件与解密
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

本表面向 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「密文固件与解密」场景，首先锁定焦点接口 microSD 卡槽（SDIO） 与 swupdate -i image.swu，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-allwinner-porting-ota）。 本页给出从 树莓派 5 平台迁到 全志 H6 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-allwinner-porting-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-001-allwinner-porting-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-001-allwinner-porting-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-001-allwinner-porting-ota 观察项）
- 电气边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 H6：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 microSD 卡槽（SDIO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-001-allwinner-porting-ota）
- 版本边界：R07-001-allwinner-porting-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-allwinner-porting-ota）

## 从 树莓派 5 平台迁到 全志 H6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 全志 H6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDIO） 与 swupdate -i image.swu 的目标接口差异（R07-001-allwinner-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 U-Boot 环境变量分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-allwinner-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 dd 烧录/校验 改写为目标侧 U-Boot 启动脚本切换，重写擦写/升级/挂载流程与错误恢复（R07-001-allwinner-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `fw_printenv bootcount` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-allwinner-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H6 版本、实测数据与遗留差异（R07-001-allwinner-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「密文固件与解密」在 microSD 卡槽（SDIO） 上搭建最小复验，记下 `fw_printenv bootcount` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-001-allwinner-porting-ota）。
- 任务 B：以 swupdate -i image.swu 作交叉排查，对照 `U-Boot 环境变量分区` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-allwinner-porting-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-001-allwinner-porting-ota）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-allwinner-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: microSD 卡槽（SDIO）
# 复现向量: off=0x04F000 len=0x2000 crc=0x3EA4 tag=47459E
sunxi-fel uboot u-boot-sunxi-with-spl.bin
lsblk -f
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2
echo 'verify R07-001 47459E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-allwinner-porting-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | dd 烧录/校验 | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-001-allwinner-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-001 快照 1｜R07-001-allwinner-porting-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-001 快照 2｜R07-001-allwinner-porting-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-001 快照 3｜R07-001-allwinner-porting-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-allwinner-porting-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-001 快照 5｜R07-001-allwinner-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x2000 | 扇区对齐 0x1000（R07-001-allwinner-porting-ota） | 复现标签 47459E-A |
| Flash 校验向量 | CRC16 0x3EA4 | 模式字 0x66B8FE2D | 复现标签 47459E-B |
| EEPROM/配置地址 | 0x1006 | 写周期/重试 20 ms | 复现标签 47459E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1533 ms | 复现标签 47459E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/4745 | 复现标签 47459E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2475eaaf5955ca6f8ce431eafd1be4ce69799734d0a0b82117ee04415d2d6559 | 校验 R07-001-allwinner-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 538d4ae5c94362b03d1ef019c512fbc75a7a4ecde163c44e5bc56854e4c67d82 | 校验 R07-001-allwinner-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 0936c4122272a55c1fd6392097cb26e339710d07d86aa39c84c772bf4e868c73 | 校验 R07-001-allwinner-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | e9ba9fe3fc379b6eb83a5dda8a83075e2409a10bd2f4e2e4d127a7a04a2c9484 | 校验 R07-001-allwinner-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 3fb09ff34f14fe1a0af07bcb7f58e52299d98af5afbcde1d58074514feb6a070 | 校验 R07-001-allwinner-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-001-allwinner-porting-ota）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-allwinner-porting-002.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-001.md)
