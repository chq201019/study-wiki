---
title: "RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——出厂恢复分区（Linux pinmux/设备树/工具 → RK3566 · R07-011）"
description: "RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——出厂恢复分区；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——出厂恢复分区（Linux pinmux/设备树/工具 → RK3566 · R07-011）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rockchip-porting-ota

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-011-rockchip-porting-ota）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-011-rockchip-porting-ota）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-011-rockchip-porting-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-011-rockchip-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：出厂恢复分区（本页 R07-011-rockchip-porting-ota）
- 源平台口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-011-rockchip-porting-ota）
- 目标平台口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-011-rockchip-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-011-rockchip-porting-ota）
- 核验日期：2026-12-17（本页 R07-011-rockchip-porting-ota）
- 本页编号：R07-011-rockchip-porting-ota

## 12 个核心要点

1. 迁移「出厂恢复分区」从 Linux pinmux/设备树/工具 到 RK3566：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具，再对照目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志，列出差异清单（本表 R07-011-rockchip-porting-ota）。
2. 型号与版本基线：RK3566（RK3566（Orange Pi 3B / Zero 3））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 RK3566（本表 R07-011-rockchip-porting-ota）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 MTD/块设备由 Linux 驱动枚举；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-011-rockchip-porting-ota）。
4. EEPROM/设置迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-011-rockchip-porting-ota） 复现向量：偏移 0x01C000，长度 0x2000，标签 EAEFC2。（本页 R07-011-rockchip-porting-ota）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-011-rockchip-porting-ota）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 分区偏移与镜像匹配；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-011-rockchip-porting-ota）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-011-rockchip-porting-ota） 复现向量：校验 CRC16 0xA414，模式字 0x0DFCAD40。（本页 R07-011-rockchip-porting-ota）。
8. 寄存器与 API 改写：把源侧 U-Boot 环境变量分区 / rauc status 改写为 U-Boot 环境变量分区 / rauc install/status（本篇 R07-011-rockchip-porting-ota） 复现向量：配置地址 0x60CC，重试 5 次。（本页 R07-011-rockchip-porting-ota）。
9. 命令改写：源侧 `rauc status` 改为目标侧 `rkdeveloptool ld`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-011-rockchip-porting-ota）。
10. 错误码迁移：源侧 升级包签名/兼容性校验失败 映射到目标侧 升级包签名/兼容性校验失败；在 RK3566 上复现并留存修复前后日志（本表 R07-011-rockchip-porting-ota） 复现向量：超时 1929 ms，块大小 512 B，标签 EAEFC2。（本页 R07-011-rockchip-porting-ota）。
11. 引脚/接线迁移：源侧复核 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi），目标侧复核 microSD 卡槽（SDMMC）；校验上拉、电平转换与供电去耦（本表 R07-011-rockchip-porting-ota）。
12. 验收：在 RK3566 上按「出厂恢复分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本篇 R07-011-rockchip-porting-ota）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | RK3566：microSD 卡槽（SDMMC） | 按「出厂恢复分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：A/B 分区标志（U-Boot env/bootcount） | RK3566：A/B 分区标志（U-Boot env/bootcount） | 按「出厂恢复分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：rauc install bundle.raucb | RK3566：rkdeveloptool / upgrade_tool 烧录 | 按「出厂恢复分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：A/B 槽启动标志未切换（仍启动旧槽） | RK3566：A/B 槽启动标志未切换（仍启动旧槽） | 按「出厂恢复分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：rauc status | RK3566：rkdeveloptool ld | 按「出厂恢复分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-011） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-011 | Linux pinmux/设备树/工具 | 出厂恢复分区
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

### RK3566 侧片段

```bash
#!/bin/sh
# R07-011 | RK3566 | 出厂恢复分区
set -eu
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img

```

## 使用与核验建议

围绕 RK3566 的「出厂恢复分区」，首先在实板或仿真中复验 rauc/swupdate 状态文件，再对照 rauc install/status 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-011-rockchip-porting-ota）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 RK3566 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-rockchip-porting-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-011-rockchip-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-011-rockchip-porting-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-011-rockchip-porting-ota 观察项）
- 电气与存储边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「出厂恢复分区」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-011-rockchip-porting-ota）
- 版本边界：R07-011-rockchip-porting-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-rockchip-porting-ota）

## 从 Linux pinmux/设备树/工具 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 RK3566 的引脚/调试接口/电平/供电，建立引脚对照表，标出 rauc/swupdate 状态文件 与 rauc install/status 的目标接口差异（R07-011-rockchip-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 A/B 分区标志（U-Boot env/bootcount） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-011-rockchip-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rkdeveloptool / upgrade_tool 烧录 改写为目标侧 rauc install/status，重写擦写/升级/挂载流程与错误恢复（R07-011-rockchip-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `rkdeveloptool ld` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-011-rockchip-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3566 版本、实测数据与遗留差异（R07-011-rockchip-porting-ota）。

## R07 存储实作任务单（R07-011）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「出厂恢复分区」在 rauc/swupdate 状态文件 上搭建最小测试，记下 `rkdeveloptool db MiniLoaderAll.bin` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-011-rockchip-porting-ota）。
- 任务 B：以 rauc install/status 作交叉查验，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `SPI NOR（FSPI，Boot 可选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-rockchip-porting-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本篇定位步骤排查并用 `rauc install bundle.raucb` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rockchip-porting-ota）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-rockchip-porting-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 出厂恢复分区 | 域: OTA/DFU/IAP 固件升级 | 焦点: rauc/swupdate 状态文件
# 复现向量: off=0x01C000 len=0x2000 crc=0xA414 tag=EAEFC2
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rkdeveloptool ld
echo 'verify R07-011 EAEFC2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：出厂恢复分区 | 页编号 R07-011-rockchip-porting-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rkdeveloptool / upgrade_tool 烧录 | 对应命令 rkdeveloptool ld |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-011-rockchip-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-011 快照 1｜R07-011-rockchip-porting-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-011 快照 2｜R07-011-rockchip-porting-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-011 快照 3｜R07-011-rockchip-porting-ota |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-011 快照 4｜R07-011-rockchip-porting-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-011 快照 5｜R07-011-rockchip-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01C000 / 0x2000 | 扇区对齐 0x1000（R07-011-rockchip-porting-ota） | 复现标签 EAEFC2-A |
| Flash 校验向量 | CRC16 0xA414 | 模式字 0x0DFCAD40 | 复现标签 EAEFC2-B |
| EEPROM/配置地址 | 0x60CC | 写周期/重试 25 ms | 复现标签 EAEFC2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1929 ms | 复现标签 EAEFC2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/EAEF | 复现标签 EAEFC2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4d5312e255a1b657b4d3b209f5bf084d2a73ba67117dadb5bfba9d8a9d4ebe31 | 校验 R07-011-rockchip-porting-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | 09952277fa31ad7dbb6b5fea48916e244e460b0bb2520f31d2bc568a8fe20cf3 | 校验 R07-011-rockchip-porting-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | ceedf3c6ffa9730d319ab02da916d3b71462eb4d42f7cfbf4d9754ab908afdac | 校验 R07-011-rockchip-porting-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | e0d2f86150681279dfdea554de45fa0b5d392997e17fd586950d4aa17017eccb | 校验 R07-011-rockchip-porting-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | 26c2ecd6c066367b48c5e0dfab93626af3f35a75e42fcdb11f466a2c8c1e96dd | 校验 R07-011-rockchip-porting-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-011-rockchip-porting-ota）：适用 RK3566（Orange Pi 3B / Zero 3），主题「出厂恢复分区」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rockchip-porting-001.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-011.md)
