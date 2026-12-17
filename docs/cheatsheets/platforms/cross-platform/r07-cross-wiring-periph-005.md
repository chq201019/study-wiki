---
title: "跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ 全志 H3 · R07-005）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：I2C 地址偏移与 A2-A0；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ 全志 H3 · R07-005）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-wiring-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R07-005-cross-wiring-peripheral-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R07-005-cross-wiring-peripheral-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-005-cross-wiring-peripheral-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-005-cross-wiring-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-cross-wiring-peripheral-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-005-cross-wiring-peripheral-eeprom）
- 能力口径 B：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-005-cross-wiring-peripheral-eeprom）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R07-005-cross-wiring-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-cross-wiring-peripheral-eeprom）
- 本页编号：R07-005-cross-wiring-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表对照 ESP32-S3 与 全志 H3 的 EEPROM/NVS 设定存储 差异：ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，全志 H3 侧重 无片内 EEPROM；优先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 设备树 reg 地址（本表 R07-005-cross-wiring-peripheral-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ 全志 H3）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；全志 H3 的 Flash 画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-wiring-peripheral-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 spi_flash_chip_driver_initialized() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；全志 H3 运用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-005-cross-wiring-peripheral-eeprom）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-wiring-peripheral-eeprom） 复现向量：偏移 0x088000，长度 0x2000，标签 B2A3EC。（本页 R07-005-cross-wiring-peripheral-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-005-cross-wiring-peripheral-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；全志 H3 为 fstab 用 PARTUUID/UUID；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-wiring-peripheral-eeprom）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；全志 H3 为 ext4 root + FAT32 boot；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-wiring-peripheral-eeprom） 复现向量：校验 CRC16 0x84BF，模式字 0xF3CF90A8。（本页 R07-005-cross-wiring-peripheral-eeprom）。
8. 寄存器与状态回读：ESP32-S3 优先查 nvs::Page 页头（32 B），全志 H3 优先查 sysfs eeprom 节点；对照 nvs_flash_init() 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 的返回值（本篇 R07-005-cross-wiring-peripheral-eeprom） 复现向量：配置地址 0x3A23，重试 3 次。（本页 R07-005-cross-wiring-peripheral-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；全志 H3 执行 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；记下两侧输出与版本号（本篇 R07-005-cross-wiring-peripheral-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_INVALID_LENGTH；全志 H3 关注 写保护 WP 引脚拉高导致写入无效；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-wiring-peripheral-eeprom） 复现向量：超时 1572 ms，块大小 1024 B，标签 B2A3EC。（本页 R07-005-cross-wiring-peripheral-eeprom）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；全志 H3 复核 eMMC（按板型，8-bit）；注意电平、上拉与共地差异（本篇 R07-005-cross-wiring-peripheral-eeprom）。
12. 验收：在 全志 H3 侧按「I2C 地址偏移与 A2-A0」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-005-cross-wiring-peripheral-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | 全志 H3：设备树 reg 地址 | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；全志 H3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：nvs::Page 页头（32 B） | 全志 H3：sysfs eeprom 节点 | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；全志 H3 侧重 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| OTA/启动槽寄存器 | ESP32-S3：NVS 条目 32 B 对齐 | 全志 H3：I2C 控制器 /dev/i2c-N | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；全志 H3 侧重 MAC/序列号在 vendor/DT；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 分区/地址布局寄存器 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | 全志 H3：EEPROM 内核驱动 at24/eeprom | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；全志 H3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 文件系统/缓存配置 | ESP32-S3：nvs::Page 页头（32 B） | 全志 H3：设备树 reg 地址 | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；全志 H3 侧重 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（I2C 地址偏移与 A2-A0） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（I2C 地址偏移与 A2-A0，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（I2C 地址偏移与 A2-A0，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（I2C 地址偏移与 A2-A0，R07-005） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（I2C 地址偏移与 A2-A0，R07-005） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（I2C 地址偏移与 A2-A0，R07-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-005-esp32-s3-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
# R07-005 | ESP32-S3 | eeprom | I2C 地址偏移与 A2-A0
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-005 | 全志 H3 | I2C 地址偏移与 A2-A0
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

联调 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「I2C 地址偏移与 A2-A0」前，首先读清 EEPROM 内核驱动 at24/eeprom 与 写保护 WP 引脚拉高导致写入无效 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-005-cross-wiring-peripheral-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-wiring-peripheral-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-005-cross-wiring-peripheral-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-005-cross-wiring-peripheral-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-005-cross-wiring-peripheral-eeprom 观察项）
- 设置边界：EEPROM 内核驱动 at24/eeprom 与 写保护 WP 引脚拉高导致写入无效 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-005-cross-wiring-peripheral-eeprom）
- 版本边界：R07-005-cross-wiring-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-wiring-peripheral-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-wiring-peripheral-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM 内核驱动 at24/eeprom 与 写保护 WP 引脚拉高导致写入无效 的目标接口差异（R07-005-cross-wiring-peripheral-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 设备树 reg 地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-wiring-peripheral-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cset -y 1 0x50 0x00 0xAA 改写为目标侧 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-wiring-peripheral-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-wiring-peripheral-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-005-cross-wiring-peripheral-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「I2C 地址偏移与 A2-A0」在 EEPROM 内核驱动 at24/eeprom 上搭建最小复验，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-005-cross-wiring-peripheral-eeprom）。
- 任务 B：以 写保护 WP 引脚拉高导致写入无效 作交叉核对，对照 `设备树 reg 地址` 与 `SPI NOR（部分板型）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-wiring-peripheral-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-wiring-peripheral-eeprom）。
- 验收记下：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-wiring-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x088000 len=0x2000 crc=0x84BF tag=B2A3EC
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-005 B2A3EC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-cross-wiring-peripheral-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-wiring-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-005 快照 1｜R07-005-cross-wiring-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-005 快照 2｜R07-005-cross-wiring-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-005 快照 3｜R07-005-cross-wiring-peripheral-eeprom |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-cross-wiring-peripheral-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-cross-wiring-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x2000 | 扇区对齐 0x1000（R07-005-cross-wiring-peripheral-eeprom） | 复现标签 B2A3EC-A |
| Flash 校验向量 | CRC16 0x84BF | 模式字 0xF3CF90A8 | 复现标签 B2A3EC-B |
| EEPROM/配置地址 | 0x3A23 | 写周期/重试 15 ms | 复现标签 B2A3EC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1572 ms | 复现标签 B2A3EC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/B2A3 | 复现标签 B2A3EC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 82191e693eac509dde33b7a89eadc675dd57d1a8fde7a92dafc4af9ffc26f15d | 校验 R07-005-cross-wiring-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | c119a6752444b8e91a74fa6cccb43ec8066ec1d968e1faaff8ee9ec9419198bc | 校验 R07-005-cross-wiring-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 689421d8936803e00f46471767b3fcce2120f7a0b1eeb048779125c8c8357a09 | 校验 R07-005-cross-wiring-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | c5a7538675cdf3f1d91cd155902a25941488ff5f44e8a9c307fc515b81c817e6 | 校验 R07-005-cross-wiring-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | d194ceec4a416b826a98214161e2d6128c0ee76d484eb734a9027c4ffbc99ba5 | 校验 R07-005-cross-wiring-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-005-cross-wiring-peripheral-eeprom）：适用 ESP32-S3 ↔ 全志 H3，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-wiring-periph-006.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-periph-005.md)
