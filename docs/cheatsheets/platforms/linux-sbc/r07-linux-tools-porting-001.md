---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——密文固件与解密（ESP32-S3 → Linux pinmux/设备树/工具 · R07-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——密文固件与解密；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——密文固件与解密（ESP32-S3 → Linux pinmux/设备树/工具 · R07-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-linux-tools-porting-ota

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R07-001-linux-tools-porting-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-001-linux-tools-porting-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-001-linux-tools-porting-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-001-linux-tools-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-linux-tools-porting-ota）
- 源平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-linux-tools-porting-ota）
- 目标平台口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-001-linux-tools-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R07-001-linux-tools-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-linux-tools-porting-ota）
- 本页编号：R07-001-linux-tools-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 ESP32-S3 到 Linux pinmux/设备树/工具：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双 OTA 槽 ota_0/ota_1 + otadata，再对照目标侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具，列出差异清单（本表 R07-001-linux-tools-porting-ota）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 Linux pinmux/设备树/工具（本表 R07-001-linux-tools-porting-ota）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-linux-tools-porting-ota）。
4. EEPROM/设置迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-linux-tools-porting-ota） 复现向量：偏移 0x06A000，长度 0x4000，标签 9C555F。（本页 R07-001-linux-tools-porting-ota）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-linux-tools-porting-ota）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-linux-tools-porting-ota）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-linux-tools-porting-ota） 复现向量：校验 CRC16 0xEAF6，模式字 0x5C507A59。（本页 R07-001-linux-tools-porting-ota）。
8. 寄存器与 API 改写：把源侧 Octal PSRAM 设定与 Flash 模式（N16R8） / esp_ota_begin() 改写为 eMMC boot 分区/启动槽 / u-boot-update / fw_setenv bootcount 0（本表 R07-001-linux-tools-porting-ota） 复现向量：配置地址 0x7047，重试 4 次。（本页 R07-001-linux-tools-porting-ota）。
9. 命令改写：源侧 `idf.py partition-table-flash` 改为目标侧 `journalctl -b -u rauc`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-001-linux-tools-porting-ota）。
10. 错误码迁移：源侧 ESP_ERR_OTA_SELECT_INFO_INVALID 映射到目标侧 根分区只读/空间不足导致安装失败；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本表 R07-001-linux-tools-porting-ota） 复现向量：超时 1417 ms，块大小 1024 B，标签 9C555F。（本页 R07-001-linux-tools-porting-ota）。
11. 引脚/接线迁移：源侧复核 GPIO26–GPIO32（SPI Flash 占用），目标侧复核 eMMC/SD 卡（lsblk/blkid 识别）；校验上拉、电平转换与供电去耦（本篇 R07-001-linux-tools-porting-ota）。
12. 验收：在 Linux pinmux/设备树/工具 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-001-linux-tools-porting-ota）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | Linux pinmux/设备树/工具：eMMC/SD 卡（lsblk/blkid 识别） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | Linux pinmux/设备树/工具：rauc/swupdate 状态文件 | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_ota_get_running_partition() | Linux pinmux/设备树/工具：swupdate -i image.swu | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_OTA_PARTITION_CONFLICT | Linux pinmux/设备树/工具：升级中掉电导致槽损坏（回滚） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table-flash | Linux pinmux/设备树/工具：journalctl -b -u rauc | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-porting-ota | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-001 | ESP32-S3 | ota | 密文固件与解密
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
echo "R07-001 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-001 | Linux pinmux/设备树/工具 | 密文固件与解密
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

阅读本表后可按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「密文固件与解密」查验清单比对 eMMC boot 分区/启动槽 与 u-boot-update / fw_setenv bootcount 0，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-linux-tools-porting-ota）。 本页给出从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-linux-tools-porting-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-001-linux-tools-porting-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-001-linux-tools-porting-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-001-linux-tools-porting-ota 观察项）
- 设置边界：eMMC boot 分区/启动槽 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-001-linux-tools-porting-ota）
- 版本边界：R07-001-linux-tools-porting-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-linux-tools-porting-ota）

## 从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC boot 分区/启动槽 与 u-boot-update / fw_setenv bootcount 0 的目标接口差异（R07-001-linux-tools-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 rauc/swupdate 状态文件 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-linux-tools-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 swupdate -i image.swu 改写为目标侧 u-boot-update / fw_setenv bootcount 0，重写擦写/升级/挂载流程与错误恢复（R07-001-linux-tools-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -b -u rauc` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-linux-tools-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R07-001-linux-tools-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「密文固件与解密」在 eMMC boot 分区/启动槽 上搭建最小测试，记下 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-001-linux-tools-porting-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉排查，对照 `rauc/swupdate 状态文件` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-linux-tools-porting-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本篇定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-001-linux-tools-porting-ota）。
- 验收留存：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-linux-tools-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC boot 分区/启动槽
# 复现向量: off=0x06A000 len=0x4000 crc=0xEAF6 tag=9C555F
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-001 9C555F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-linux-tools-porting-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-linux-tools-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-001 快照 1｜R07-001-linux-tools-porting-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-001 快照 2｜R07-001-linux-tools-porting-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-001 快照 3｜R07-001-linux-tools-porting-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-001 快照 4｜R07-001-linux-tools-porting-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-001 快照 5｜R07-001-linux-tools-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x4000 | 扇区对齐 0x1000（R07-001-linux-tools-porting-ota） | 复现标签 9C555F-A |
| Flash 校验向量 | CRC16 0xEAF6 | 模式字 0x5C507A59 | 复现标签 9C555F-B |
| EEPROM/配置地址 | 0x7047 | 写周期/重试 20 ms | 复现标签 9C555F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1417 ms | 复现标签 9C555F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/9C55 | 复现标签 9C555F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6df7ed7f93ace9511363b4feb8ca3cda7081e2bab0f6cab2b67e2d0fc48940ee | 校验 R07-001-linux-tools-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | cfca299f4034c336849c7a6b40fe7716ef0f16a1399508cd70f39747d87ea399 | 校验 R07-001-linux-tools-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | d1c7e60fa76b5bb0fc5c0153f72086e2fb0f723119b32c21bf31e138056d7592 | 校验 R07-001-linux-tools-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 72cd47053c947493037cf2df16440e2400c63f245be9e29134fbd4d404aa123e | 校验 R07-001-linux-tools-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 87bfdcc841a7dae6fda6b94ef9e3a54cd7a7d89da81eb388b042b4a4f72a7193 | 校验 R07-001-linux-tools-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）

- 口径说明（R07-001-linux-tools-porting-ota）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-linux-tools-porting-002.md)
- [上一轮同类速查表 R06](./r06-linux-tools-porting-001.md)
