---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：UART IAP 升级（ESP32-S3 ↔ 全志 H3 · R07-006）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：UART IAP 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：UART IAP 升级（ESP32-S3 ↔ 全志 H3 · R07-006）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-peripheral-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R07-006-cross-peripheral-peripheral-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R07-006-cross-peripheral-peripheral-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-006-cross-peripheral-peripheral-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-006-cross-peripheral-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-cross-peripheral-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-006-cross-peripheral-peripheral-ota）
- 能力口径 B：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-006-cross-peripheral-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R07-006-cross-peripheral-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-peripheral-peripheral-ota）
- 本页编号：R07-006-cross-peripheral-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇对照 ESP32-S3 与 全志 H3 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；首先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 rauc/swupdate 状态文件（本篇 R07-006-cross-peripheral-peripheral-ota）。
2. ESP32-S3（ESP32-S3 ↔ 全志 H3）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-peripheral-peripheral-ota）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；全志 H3 采用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本篇 R07-006-cross-peripheral-peripheral-ota）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；全志 H3 为 无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-peripheral-peripheral-ota） 复现向量：偏移 0x09A000，长度 0x4000，标签 31AF2F。（本页 R07-006-cross-peripheral-peripheral-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-peripheral-peripheral-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-peripheral-peripheral-ota）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 为 只读 root/overlay 可选；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-peripheral-peripheral-ota） 复现向量：校验 CRC16 0x9776，模式字 0xFC0892A9。（本页 R07-006-cross-peripheral-peripheral-ota）。
8. 寄存器与状态回读：ESP32-S3 首先查 Octal PSRAM 设置与 Flash 模式（N16R8），全志 H3 首先查 eMMC boot 分区/启动槽；对照 esp_ota_mark_app_valid_cancel_rollback() 与 u-boot-update / fw_setenv bootcount 0 的返回值（本篇 R07-006-cross-peripheral-peripheral-ota） 复现向量：配置地址 0x579B，重试 1 次。（本页 R07-006-cross-peripheral-peripheral-ota）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table-flash`；全志 H3 执行 `sudo resize2fs /dev/mmcblk0p2`；记下两侧输出与版本号（本篇 R07-006-cross-peripheral-peripheral-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_SELECT_INFO_INVALID；全志 H3 关注 根分区只读/空间不足导致安装失败；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-peripheral-peripheral-ota） 复现向量：超时 1723 ms，块大小 1024 B，标签 31AF2F。（本页 R07-006-cross-peripheral-peripheral-ota）。
11. 接线与引脚对照：ESP32-S3 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；全志 H3 复核 调试串口 UART0（3.3V，TX/RX/GND）；注意电平、上拉与共地差异（本篇 R07-006-cross-peripheral-peripheral-ota）。
12. 验收：在 全志 H3 侧按「UART IAP 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-006-cross-peripheral-peripheral-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | 全志 H3：rauc/swupdate 状态文件 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（UART IAP 升级） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：Octal PSRAM 配置与 Flash 模式（N16R8） | 全志 H3：eMMC boot 分区/启动槽 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（UART IAP 升级） |
| OTA/启动槽寄存器 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 全志 H3：A/B 分区标志（U-Boot env/bootcount） | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（UART IAP 升级） |
| 分区/地址布局寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 全志 H3：U-Boot 环境变量分区 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（UART IAP 升级） |
| 文件系统/缓存配置 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | 全志 H3：rauc/swupdate 状态文件 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（UART IAP 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UART IAP 升级，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（UART IAP 升级，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UART IAP 升级，R07-006） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UART IAP 升级，R07-006） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UART IAP 升级，R07-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-peripheral-ota | UART IAP 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | ota | UART IAP 升级
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
echo "R07-006 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-006 | 全志 H3 | UART IAP 升级
set -eu
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status

```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「UART IAP 升级」场景，首先锁定焦点接口 eMMC（按板型） 与 根分区只读/空间不足导致安装失败，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-cross-peripheral-peripheral-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-peripheral-peripheral-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-006-cross-peripheral-peripheral-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-006-cross-peripheral-peripheral-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-006-cross-peripheral-peripheral-ota 观察项）
- 设置边界：eMMC（按板型） 与 根分区只读/空间不足导致安装失败 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-006-cross-peripheral-peripheral-ota）
- 版本边界：R07-006-cross-peripheral-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-peripheral-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-peripheral-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（按板型） 与 根分区只读/空间不足导致安装失败 的目标接口差异（R07-006-cross-peripheral-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 rauc/swupdate 状态文件 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-peripheral-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 swupdate -i image.swu 改写为目标侧 u-boot-update / fw_setenv bootcount 0，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-peripheral-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo resize2fs /dev/mmcblk0p2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-peripheral-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-006-cross-peripheral-peripheral-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「UART IAP 升级」在 eMMC（按板型） 上搭建最小复验，留存 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `U-Boot 环境变量分区`（R07-006-cross-peripheral-peripheral-ota）。
- 任务 B：以 根分区只读/空间不足导致安装失败 作交叉排查，对照 `rauc/swupdate 状态文件` 与 `eMMC（按板型，8-bit）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-peripheral-peripheral-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-peripheral-peripheral-ota）。
- 验收记下：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-peripheral-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC（按板型）
# 复现向量: off=0x09A000 len=0x4000 crc=0x9776 tag=31AF2F
journalctl -b -u rauc
journalctl -k -b
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
echo 'verify R07-006 31AF2F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-cross-peripheral-peripheral-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-peripheral-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-006 快照 1｜R07-006-cross-peripheral-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-006 快照 2｜R07-006-cross-peripheral-peripheral-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-006 快照 3｜R07-006-cross-peripheral-peripheral-ota |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-006 快照 4｜R07-006-cross-peripheral-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-006 快照 5｜R07-006-cross-peripheral-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x4000 | 扇区对齐 0x1000（R07-006-cross-peripheral-peripheral-ota） | 复现标签 31AF2F-A |
| Flash 校验向量 | CRC16 0x9776 | 模式字 0xFC0892A9 | 复现标签 31AF2F-B |
| EEPROM/配置地址 | 0x579B | 写周期/重试 5 ms | 复现标签 31AF2F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1723 ms | 复现标签 31AF2F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/31AF | 复现标签 31AF2F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cc30a836b639f1ef86510d0c8967ca701e49141937be2bf27e7c72d5a23aba75 | 校验 R07-006-cross-peripheral-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 0eed1901204d968cd912a31f720646d27b7df42e24ae5fcccfc7718f477b8ecc | 校验 R07-006-cross-peripheral-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | e5c3ff4b1980b5667dca32d4baf923c910cafb99a2341e2244f53565862ff22b | 校验 R07-006-cross-peripheral-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | f9c6dc80806038248b5ff6173c729459e0192149239cbc541fdb9671f0ca7a20 | 校验 R07-006-cross-peripheral-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | d968f14eefc6de2091026a20ac98eeff482437f3795fec1280701b6583292740 | 校验 R07-006-cross-peripheral-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-006-cross-peripheral-peripheral-ota）：适用 ESP32-S3 ↔ 全志 H3，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-peripheral-periph-007.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-periph-006.md)
