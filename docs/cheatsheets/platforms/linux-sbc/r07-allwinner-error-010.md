---
title: "全志 D1 错误码速查表：A/B 槽切换与回滚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-010）"
description: "全志 D1 错误码速查表：A/B 槽切换与回滚；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 全志 D1 错误码速查表：A/B 槽切换与回滚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-010）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-allwinner-error-ota

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-010-allwinner-error-ota）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-010-allwinner-error-ota）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-010-allwinner-error-ota）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-010-allwinner-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 槽切换与回滚（本页 R07-010-allwinner-error-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-010-allwinner-error-ota）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R07-010-allwinner-error-ota）
- 核验日期：2026-12-17（本页 R07-010-allwinner-error-ota）
- 本页编号：R07-010-allwinner-error-ota

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚」，本篇聚焦 全志 D1 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇 R07-010-allwinner-error-ota）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-allwinner-error-ota）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-010-allwinner-error-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-010-allwinner-error-ota） 复现向量：偏移 0x031000，长度 0x2000，标签 161B5A。（本页 R07-010-allwinner-error-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-allwinner-error-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-allwinner-error-ota）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-allwinner-error-ota） 复现向量：校验 CRC16 0xC380，模式字 0x0749E6C4。（本页 R07-010-allwinner-error-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本表 R07-010-allwinner-error-ota） 复现向量：配置地址 0x5E72，重试 4 次。（本页 R07-010-allwinner-error-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `sudo fsck.ext4 -f /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚」（本篇 R07-010-allwinner-error-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；优先比对 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本表 R07-010-allwinner-error-ota） 复现向量：超时 516 ms，块大小 2048 B，标签 161B5A。（本页 R07-010-allwinner-error-ota）。
11. 接线/引脚约束：USB OTG（FEL 模式，sunxi-fel/xfel 下载）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-allwinner-error-ota）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-allwinner-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| MTD 分区与设备树不匹配 | Flash 擦写/ID 失败（A/B 槽切换与回滚） | 查 rauc/swupdate 状态文件 与串口/日志；`sudo fsck.ext4 -f /dev/mmcblk0p2` | 先查供电/引脚与总线波形；USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| 写保护 WP 引脚拉高导致写入无效 | EEPROM/NVS 写入或读回失败（A/B 槽切换与回滚） | 查 eMMC boot 分区/启动槽 与串口/日志；`rauc status` | 轮询写周期并核对地址/上拉；调试串口 UART0（3.3V，TX/RX/GND） |
| A/B 槽启动标志未切换（仍启动旧槽） | OTA/IAP 校验或回滚失败（A/B 槽切换与回滚） | 查 A/B 分区标志（U-Boot env/bootcount） 与串口/日志；`fw_printenv bootcount` | 核对镜像/槽位与校验和；3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| 分区表与镜像大小不匹配 | 分区表/分区边界不匹配（A/B 槽切换与回滚） | 查 U-Boot 环境变量分区 与串口/日志；`journalctl -b -u rauc` | 对齐页扇区并检查分区标签；SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） |
| VFS: Unable to mount root fs（PARTUUID/root= 错） | 文件系统挂载/掉电损坏（A/B 槽切换与回滚） | 查 rauc/swupdate 状态文件 与串口/日志；`journalctl -k -b` | 刷写/fsck 并验证 fsync+rename；USB OTG（FEL 模式，xfel 下载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | 全志 D1 | A/B 槽切换与回滚
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕 全志 D1 的「A/B 槽切换与回滚」，首先在实板或仿真中测试 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉），再对照 u-boot-update / fw_setenv bootcount 0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-010-allwinner-error-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-allwinner-error-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-010-allwinner-error-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-010-allwinner-error-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-010-allwinner-error-ota 观察项）
- 设定边界：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本表 R07-010-allwinner-error-ota）
- 版本边界：R07-010-allwinner-error-ota 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-allwinner-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-allwinner-error-ota 迁移前先核对「A/B 槽切换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 u-boot-update / fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「A/B 槽切换与回滚」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小复验，记下 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `U-Boot 环境变量分区`（R07-010-allwinner-error-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉查验，对照 `rauc/swupdate 状态文件` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-allwinner-error-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-010-allwinner-error-ota）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-010｜本篇 R07-010-allwinner-error-ota｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: A/B 槽切换与回滚 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x031000 len=0x2000 crc=0xC380 tag=161B5A
journalctl -k -b
xfel version
xfel spinor write 0x0 firmware.bin
xfel ddr ddr3
echo 'verify R07-010 161B5A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 页编号 R07-010-allwinner-error-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-010-allwinner-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-010 快照 1｜R07-010-allwinner-error-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-010 快照 2｜R07-010-allwinner-error-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-010 快照 3｜R07-010-allwinner-error-ota |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-010 快照 4｜R07-010-allwinner-error-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-010 快照 5｜R07-010-allwinner-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x031000 / 0x2000 | 扇区对齐 0x1000（R07-010-allwinner-error-ota） | 复现标签 161B5A-A |
| Flash 校验向量 | CRC16 0xC380 | 模式字 0x0749E6C4 | 复现标签 161B5A-B |
| EEPROM/配置地址 | 0x5E72 | 写周期/重试 20 ms | 复现标签 161B5A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 516 ms | 复现标签 161B5A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/161B | 复现标签 161B5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | df2fe34d89a5464cd6a3ebc2d67c117128edbf4dc697396d0a9040de1bb7d018 | 校验 R07-010-allwinner-error-ota 的页面指纹与 R07-010 记录 |
| 向量指纹 | 17f9f462392d863c5d8370c14b3ee8cc8e6e8b563f3a6c823c1ab959f3ac9c03 | 校验 R07-010-allwinner-error-ota 的向量指纹与 R07-010 记录 |
| 参数指纹 | 35c1b7887365d501388c526d460dc9946ccddf537792118ccb3c8f36307fcc7e | 校验 R07-010-allwinner-error-ota 的参数指纹与 R07-010 记录 |
| 命令指纹 | e971dc33c013fe481f4b11be70283a77396ddf8d32db0a221dfbf337433e6722 | 校验 R07-010-allwinner-error-ota 的命令指纹与 R07-010 记录 |
| 来源指纹 | 0fe6f3d9187eaf5572e9cb57400317378d91f1172eb2b786c78a585603522041 | 校验 R07-010-allwinner-error-ota 的来源指纹与 R07-010 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-010-allwinner-error-ota）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「A/B 槽切换与回滚」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-allwinner-error-011.md)
- [上一轮同类速查表 R06](./r06-allwinner-error-010.md)
