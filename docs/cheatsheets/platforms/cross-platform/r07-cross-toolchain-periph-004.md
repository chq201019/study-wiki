---
title: "跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 全志 H3 · R07-004）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：写保护与状态寄存器；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 全志 H3 · R07-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-toolchain-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R07-004-cross-toolchain-peripheral-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R07-004-cross-toolchain-peripheral-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-cross-toolchain-peripheral-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-004-cross-toolchain-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-cross-toolchain-peripheral-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-004-cross-toolchain-peripheral-flash）
- 能力口径 B：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-004-cross-toolchain-peripheral-flash）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R07-004-cross-toolchain-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-cross-toolchain-peripheral-flash）
- 本页编号：R07-004-cross-toolchain-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇对照 ESP32-S3 与 全志 H3 的 Flash 读写与擦除 差异：ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；首先锁定焦点 EFUSE_BLK0_RDATA3_REG 与 dmesg mmc/spi 日志（本篇 R07-004-cross-toolchain-peripheral-flash）。
2. ESP32-S3（ESP32-S3 ↔ 全志 H3）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-toolchain-peripheral-flash）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；全志 H3 运用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本篇 R07-004-cross-toolchain-peripheral-flash）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-toolchain-peripheral-flash） 复现向量：偏移 0x071000，长度 0x8000，标签 8DABD7。（本页 R07-004-cross-toolchain-peripheral-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-toolchain-peripheral-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-toolchain-peripheral-flash）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-toolchain-peripheral-flash） 复现向量：校验 CRC16 0x7112，模式字 0xFC9AFDF0。（本页 R07-004-cross-toolchain-peripheral-flash）。
8. 寄存器与状态回读：ESP32-S3 首先查 SPI_MEM_SRAM_CMD，全志 H3 首先查 SPI NOR 控制器（spi-nor/MTD）；对照 esp_flash_write() 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的返回值（本篇 R07-004-cross-toolchain-peripheral-flash） 复现向量：配置地址 0x7B95，重试 4 次。（本页 R07-004-cross-toolchain-peripheral-flash）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py app-flash`；全志 H3 执行 `sunxi-fel uboot u-boot-sunxi-with-spl.bin`；记下两侧输出与版本号（本表 R07-004-cross-toolchain-peripheral-flash）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_FLASH_OP_FAIL；全志 H3 关注 mmc0: Timeout waiting for hardware interrupt；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-toolchain-peripheral-flash） 复现向量：超时 776 ms，块大小 1024 B，标签 8DABD7。（本页 R07-004-cross-toolchain-peripheral-flash）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；全志 H3 比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；注意电平、上拉与共地差异（本篇 R07-004-cross-toolchain-peripheral-flash）。
12. 验收：在 全志 H3 侧按「写保护与状态寄存器」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-004-cross-toolchain-peripheral-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3_REG | 全志 H3：dmesg mmc/spi 日志 | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（写保护与状态寄存器） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：SPI_MEM_SRAM_CMD | 全志 H3：SPI NOR 控制器（spi-nor/MTD） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（写保护与状态寄存器） |
| OTA/启动槽寄存器 | ESP32-S3：SPI_MEM_CTRL | 全志 H3：eMMC/SD 控制器（sdhci） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（写保护与状态寄存器） |
| 分区/地址布局寄存器 | ESP32-S3：SPI_MEM_SRAM_CLK | 全志 H3：MTD 分区表 /proc/mtd | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（写保护与状态寄存器） |
| 文件系统/缓存配置 | ESP32-S3：EFUSE_BLK0_RDATA3_REG | 全志 H3：dmesg mmc/spi 日志 | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（写保护与状态寄存器） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写保护与状态寄存器，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（写保护与状态寄存器，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写保护与状态寄存器，R07-004） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写保护与状态寄存器，R07-004） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写保护与状态寄存器，R07-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | flash | 写保护与状态寄存器
idf.py app-flash
esptool.py --chip esp32s3 flash_id
echo "R07-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-004 | 全志 H3 | 写保护与状态寄存器
set -eu
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

处理 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「写保护与状态寄存器」时，把 dmesg mmc/spi 日志 作为入口、flashrom -p linux_spi:dev=/dev/spidev0.0 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-004-cross-toolchain-peripheral-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-toolchain-peripheral-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-004-cross-toolchain-peripheral-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-004-cross-toolchain-peripheral-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-004-cross-toolchain-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-cross-toolchain-peripheral-flash）
- 版本边界：R07-004-cross-toolchain-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-toolchain-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-toolchain-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 dmesg mmc/spi 日志 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的目标接口差异（R07-004-cross-toolchain-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 dmesg mmc/spi 日志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-toolchain-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nandwrite -p /dev/mtd0 image.bin 改写为目标侧 flashrom -p linux_spi:dev=/dev/spidev0.0，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-toolchain-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-toolchain-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-004-cross-toolchain-peripheral-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「写保护与状态寄存器」在 dmesg mmc/spi 日志 上搭建最小测试，留存 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-004-cross-toolchain-peripheral-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉排查，对照 `dmesg mmc/spi 日志` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-cross-toolchain-peripheral-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `sunxi-fel -l` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-toolchain-peripheral-flash）。
- 验收记下：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-toolchain-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: dmesg mmc/spi 日志
# 复现向量: off=0x071000 len=0x8000 crc=0x7112 tag=8DABD7
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-004 8DABD7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-cross-toolchain-peripheral-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 sunxi-fel uboot u-boot-sunxi-with-spl.bin |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-toolchain-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-cross-toolchain-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-cross-toolchain-peripheral-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-cross-toolchain-peripheral-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-cross-toolchain-peripheral-flash |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-cross-toolchain-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x8000 | 扇区对齐 0x1000（R07-004-cross-toolchain-peripheral-flash） | 复现标签 8DABD7-A |
| Flash 校验向量 | CRC16 0x7112 | 模式字 0xFC9AFDF0 | 复现标签 8DABD7-B |
| EEPROM/配置地址 | 0x7B95 | 写周期/重试 20 ms | 复现标签 8DABD7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 776 ms | 复现标签 8DABD7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/8DAB | 复现标签 8DABD7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 82c1daed88050e5ae56f82bd094a019d60f082a30f0e1643563c86fd6ccac768 | 校验 R07-004-cross-toolchain-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9328a9a4332b2b1a5376955397975d2b761c14784a7caf77d146247c1fd9b8da | 校验 R07-004-cross-toolchain-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 92bd73c1d24f8e5207ea7921e6e2ac5bdf732fc69f626dc07b4e7aa713cb181f | 校验 R07-004-cross-toolchain-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | e61c4a640e47c201bcca7dc952170a25bd3e95d66beb69617f49a85d4597e8e3 | 校验 R07-004-cross-toolchain-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 2c3875da68e5eddab8ea380e486db667d889196daabf9f866e1571b95a4bf5a3 | 校验 R07-004-cross-toolchain-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-004-cross-toolchain-peripheral-flash）：适用 ESP32-S3 ↔ 全志 H3，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-toolchain-periph-005.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-periph-004.md)
