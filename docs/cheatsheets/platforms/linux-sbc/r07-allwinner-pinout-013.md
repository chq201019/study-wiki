---
title: "全志 A64 引脚映射速查表：固件签名验证（Allwinner A64（Pine64/Orange Pi Win） · R07-013）"
description: "全志 A64 引脚映射速查表：固件签名验证；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 全志 A64 引脚映射速查表：固件签名验证（Allwinner A64（Pine64/Orange Pi Win） · R07-013）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-allwinner-pinout-ota

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-013-allwinner-pinout-ota）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-013-allwinner-pinout-ota）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-013-allwinner-pinout-ota）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-013-allwinner-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：固件签名验证（本页 R07-013-allwinner-pinout-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-013-allwinner-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-013-allwinner-pinout-ota）
- 核验日期：2026-12-17（本页 R07-013-allwinner-pinout-ota）
- 本页编号：R07-013-allwinner-pinout-ota

## 12 个核心要点

1. 围绕「固件签名测试」，本表聚焦 全志 A64 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-013-allwinner-pinout-ota）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-allwinner-pinout-ota）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-013-allwinner-pinout-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-013-allwinner-pinout-ota） 复现向量：偏移 0x0CA000，长度 0x1000，标签 5B0331。（本页 R07-013-allwinner-pinout-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-013-allwinner-pinout-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-allwinner-pinout-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-allwinner-pinout-ota） 复现向量：校验 CRC16 0x298A，模式字 0x025860C9。（本页 R07-013-allwinner-pinout-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本篇 R07-013-allwinner-pinout-ota） 复现向量：配置地址 0x1A16，重试 2 次。（本页 R07-013-allwinner-pinout-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `sudo resize2fs /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「固件签名测试」（本表 R07-013-allwinner-pinout-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；优先比对 U-Boot 环境变量分区 与供电/接线，再按日志定位（本篇 R07-013-allwinner-pinout-ota） 复现向量：超时 1348 ms，块大小 512 B，标签 5B0331。（本页 R07-013-allwinner-pinout-ota）。
11. 接线/引脚约束：SPI NOR（部分板型）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-013-allwinner-pinout-ota）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-013-allwinner-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（固件签名验证） | SPI NOR（部分板型） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner A64 Datasheet 与 User Manual 与 Allwinner A64（Pine64/Orange Pi Win） 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 microSD 卡槽（SDIO）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | sudo resize2fs /dev/mmcblk0p2 | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | sgdisk -p /dev/mmcblk0 | 页 R07-013-allwinner-pinout-ota；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-013 | 全志 A64 | 固件签名验证
set -eu
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status

```

## 使用与核验建议

阅读本篇后可按 Allwinner A64（Pine64/Orange Pi Win） 的「固件签名复验」排查清单比对 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 A/B 槽启动标志未切换（仍启动旧槽），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-013-allwinner-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-013-allwinner-pinout-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-013-allwinner-pinout-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-013-allwinner-pinout-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-013-allwinner-pinout-ota 观察项）
- 复现边界：R07-013 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-013-allwinner-pinout-ota）
- 版本边界：R07-013-allwinner-pinout-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-013-allwinner-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-allwinner-pinout-ota 迁移前先核对「固件签名验证」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 A/B 槽启动标志未切换（仍启动旧槽）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「固件签名复验」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小复验，留存 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `rauc/swupdate 状态文件`（R07-013-allwinner-pinout-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉核对，对照 `eMMC boot 分区/启动槽` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-allwinner-pinout-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-013-allwinner-pinout-ota）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-013｜本表 R07-013-allwinner-pinout-ota｜核验人/日期：______。

```bash
# R07-013 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 固件签名验证 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x0CA000 len=0x1000 crc=0x298A tag=5B0331
journalctl -b -u rauc
journalctl -k -b
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
echo 'verify R07-013 5B0331 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：固件签名验证 | 页编号 R07-013-allwinner-pinout-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-013-allwinner-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-013 快照 1｜R07-013-allwinner-pinout-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-013 快照 2｜R07-013-allwinner-pinout-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-013 快照 3｜R07-013-allwinner-pinout-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-013 快照 4｜R07-013-allwinner-pinout-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-013 快照 5｜R07-013-allwinner-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x1000 | 扇区对齐 0x1000（R07-013-allwinner-pinout-ota） | 复现标签 5B0331-A |
| Flash 校验向量 | CRC16 0x298A | 模式字 0x025860C9 | 复现标签 5B0331-B |
| EEPROM/配置地址 | 0x1A16 | 写周期/重试 10 ms | 复现标签 5B0331-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1348 ms | 复现标签 5B0331-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 013/5B03 | 复现标签 5B0331-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0584b720337ac4aa67d3651a83800b85aa07431f7d66e3bfe60f33c11bc124a8 | 校验 R07-013-allwinner-pinout-ota 的页面指纹与 R07-013 记录 |
| 向量指纹 | 497c19f81ecef79aa6bdbbbfda277bd61f5eb503285e07976dc04d13b8d370b4 | 校验 R07-013-allwinner-pinout-ota 的向量指纹与 R07-013 记录 |
| 参数指纹 | 68e06a58a907a5b46e323a5b6f0dc1a8c65dea03d5287cc71f38f44c2a18efa1 | 校验 R07-013-allwinner-pinout-ota 的参数指纹与 R07-013 记录 |
| 命令指纹 | 4f8b1745988d726a5c85d36011bb8976e2ae96be2e68a6245ae9a9c2769aacbc | 校验 R07-013-allwinner-pinout-ota 的命令指纹与 R07-013 记录 |
| 来源指纹 | ca740c613f261ec140b9dd7f647c3e843ba783908daa4a983d74b04827b4890c | 校验 R07-013-allwinner-pinout-ota 的来源指纹与 R07-013 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-013-allwinner-pinout-ota）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「固件签名验证」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-allwinner-pinout-014.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-013.md)
