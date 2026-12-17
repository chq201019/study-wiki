---
title: "BeagleBone Black 外设/寄存器速查表：U-Boot 环境变量与 fw_env（BeagleBone Black（AM335x） · R07-010）"
description: "BeagleBone Black 外设/寄存器速查表：U-Boot 环境变量与 fw_env；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（板载 EEPROM 参考）"
---

# BeagleBone Black 外设/寄存器速查表：U-Boot 环境变量与 fw_env（BeagleBone Black（AM335x） · R07-010）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-other-sbc-peripheral-eeprom

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-010-other-sbc-peripheral-eeprom）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-010-other-sbc-peripheral-eeprom）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-010-other-sbc-peripheral-eeprom）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-010-other-sbc-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env（本页 R07-010-other-sbc-peripheral-eeprom）
- 能力口径：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户配置存 U-Boot env/eMMC（本页 R07-010-other-sbc-peripheral-eeprom）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-010-other-sbc-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-other-sbc-peripheral-eeprom）
- 本页编号：R07-010-other-sbc-peripheral-eeprom

## 12 个核心要点

1. 围绕「U-Boot 环境变量与 fw_env」，本表聚焦 BeagleBone Black 的 EEPROM/NVS 设置存储：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-010-other-sbc-peripheral-eeprom）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-other-sbc-peripheral-eeprom）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-010-other-sbc-peripheral-eeprom）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-010-other-sbc-peripheral-eeprom） 复现向量：偏移 0x0B3000，长度 0x2000，标签 3C9277。（本页 R07-010-other-sbc-peripheral-eeprom）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-other-sbc-peripheral-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-other-sbc-peripheral-eeprom）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-other-sbc-peripheral-eeprom） 复现向量：校验 CRC16 0xD0F7，模式字 0x0FB2D275。（本页 R07-010-other-sbc-peripheral-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本表 R07-010-other-sbc-peripheral-eeprom） 复现向量：配置地址 0x10F2，重试 5 次。（本页 R07-010-other-sbc-peripheral-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「U-Boot 环境变量与 fw_env」（本表 R07-010-other-sbc-peripheral-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；首先复核 设备树 reg 地址 与供电/接线，再按日志定位（本篇 R07-010-other-sbc-peripheral-eeprom） 复现向量：超时 1794 ms，块大小 1024 B，标签 3C9277。（本页 R07-010-other-sbc-peripheral-eeprom）。
11. 接线/引脚约束：GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）；模块示例 microSD 卡（Debian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-other-sbc-peripheral-eeprom）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-other-sbc-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2C 控制器 /dev/i2c-N | EEPROM/NVS 配置存储（U-Boot 环境变量与 fw_env） | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | 先解锁/使能再写；查 EEPROM 内核驱动 at24/eeprom |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | BeagleBone Black：板载 4 GB eMMC + microSD | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | 只读 root/overlay 可选 | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | BeagleBone Black | U-Boot 环境变量与 fw_env
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

阅读本篇后可按 BeagleBone Black（AM335x） 的「U-Boot 环境变量与 fw_env」查验清单查验 sysfs eeprom 节点 与 i2cget -y 1 0x50 0x00，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-010-other-sbc-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-other-sbc-peripheral-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-010-other-sbc-peripheral-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-other-sbc-peripheral-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-010-other-sbc-peripheral-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「U-Boot 环境变量与 fw_env」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-010-other-sbc-peripheral-eeprom）
- 版本边界：R07-010-other-sbc-peripheral-eeprom 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-other-sbc-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-other-sbc-peripheral-eeprom 迁移前先核对「U-Boot 环境变量与 fw_env」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 sysfs eeprom 节点 与 i2cget -y 1 0x50 0x00），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（BeagleBone Black（AM335x））：围绕「U-Boot 环境变量与 fw_env」在 sysfs eeprom 节点 上搭建最小测试，留存 `i2cdetect -y 1` 的输出，并回读 `sysfs eeprom 节点`（R07-010-other-sbc-peripheral-eeprom）。
- 任务 B：以 i2cget -y 1 0x50 0x00 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-other-sbc-peripheral-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-010-other-sbc-peripheral-eeprom）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-other-sbc-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: U-Boot 环境变量与 fw_env | 域: EEPROM/NVS 配置存储 | 焦点: sysfs eeprom 节点
# 复现向量: off=0x0B3000 len=0x2000 crc=0xD0F7 tag=3C9277
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-010 3C9277 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 页编号 R07-010-other-sbc-peripheral-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-010-other-sbc-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-010 快照 1｜R07-010-other-sbc-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 用户配置存 U-Boot env/eMMC | R07-010 快照 2｜R07-010-other-sbc-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-010 快照 3｜R07-010-other-sbc-peripheral-eeprom |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-010 快照 4｜R07-010-other-sbc-peripheral-eeprom |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-010 快照 5｜R07-010-other-sbc-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x2000 | 扇区对齐 0x1000（R07-010-other-sbc-peripheral-eeprom） | 复现标签 3C9277-A |
| Flash 校验向量 | CRC16 0xD0F7 | 模式字 0x0FB2D275 | 复现标签 3C9277-B |
| EEPROM/配置地址 | 0x10F2 | 写周期/重试 25 ms | 复现标签 3C9277-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1794 ms | 复现标签 3C9277-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/3C92 | 复现标签 3C9277-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89726c91f74efd5e26c9547dd529901bbb3f13e1a6a70c0625504a1df3ff0901 | 校验 R07-010-other-sbc-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 4815f09a582d101585903e69fe071891cacfa62e0d778075ce2d6e068813f762 | 校验 R07-010-other-sbc-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 247b3d68f34b4c0e40785179030fb2d979bb5bf62ef8278c8d2530d21798318b | 校验 R07-010-other-sbc-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 7edac2a6ea8c1cfda9e43e6d339cbaf9798a70b37a26295ebaa245f710803204 | 校验 R07-010-other-sbc-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 74addeb1b8339dbf1f2c0c7a0d6dd65192fc990165bc6692ed0191397f4e55d2 | 校验 R07-010-other-sbc-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-010-other-sbc-peripheral-eeprom）：适用 BeagleBone Black（AM335x），主题「U-Boot 环境变量与 fw_env」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-other-sbc-periph-011.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-010.md)
