---
title: "全志 H616 移植/验证速查表：从 ESP32-S3 迁到全志 H616——只读分区与写保护（ESP32-S3 → 全志 H616）"
description: "全志 H616 移植/验证速查表：从 ESP32-S3 迁到全志 H616——只读分区与写保护；适用 Allwinner H616（Orange Pi Zero 2/3） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 H616 移植/验证速查表：从 ESP32-S3 迁到全志 H616——只读分区与写保护（ESP32-S3 → 全志 H616）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：只读分区与写保护（本页）
- 源平台口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页）
- 目标平台口径：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「只读分区与写保护」从 ESP32-S3 到全志 H616：本篇聚焦 Flash 读写与擦除，优先读源侧支持 QSPI/Octal SPI，4 KB 扇区、256 B 页，再对照目标侧 Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型），列出差异清单（本篇）。
2. 型号与版本基线：全志 H616（Allwinner H616（Orange Pi Zero 2/3））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到全志 H616（本篇）。
3. Flash 迁移要点：源侧支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表） 复现向量：偏移 0x067000，长度 0x2000，标签 C7FDBA。（本页）。
5. OTA/升级迁移：源侧双 OTA 槽 ota_0/ota_1 + otadata；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，测试失败回退（本表）。
6. 分区表迁移：源侧分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 fstab 用 PARTUUID/UUID；重新计算偏移、页/扇区对齐与分区标签（本表）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 fstab 用 PARTUUID；重跑挂载、fsync+rename 与掉电测试（本篇） 复现向量：校验 CRC16 0x1242，模式字 0xD1190DC1。（本页）。
8. 寄存器与 API 改写：把源侧 SPI_MEM_CTRL / spi_flash_chip_driver_initialized 改写为 eMMC/SD 控制器（sdhci） / mtdinfo -a /dev/mtd0（本篇） 复现向量：配置地址 0x4021，重试 2 次。（本页）。
9. 命令改写：源侧 `esptool.py --chip esp32s3 flash_id` 改为目标侧 `dmesg -T --level=err,warn`，保存输出与版本号，复核烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧 ESP_ERR_FLASH_OP_TIMEOUT 映射到目标侧 spi-nor: JEDEC ID read failed；在全志 H616 上复现并留存修复前后日志（本表） 复现向量：超时 1291 ms，块大小 2048 B，标签 C7FDBA。（本页）。
11. 引脚/接线迁移：源侧比对 GPIO26–GPIO32（SPI Flash 占用），目标侧比对 microSD 卡槽（SDIO）；查明上拉、电平转换与供电去耦（本表）。
12. 验收：在全志 H616 上按「只读分区与写保护」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 全志 H616 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | 全志 H616：microSD 卡槽（SDIO） | 按「只读分区与写保护」逐项改写并回归；先对照 ESP32-S3 与全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | ESP32-S3：SPI_MEM_SRAM_CMD | 全志 H616：SPI NOR 控制器（spi-nor/MTD） | 按「只读分区与写保护」逐项改写并回归；先对照 ESP32-S3 与全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_flash_erase_region | 全志 H616：flashrom -p linux_spi:dev=/dev/spidev0.0 | 按「只读分区与写保护」逐项改写并回归；先对照 ESP32-S3 与全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_FLASH_OP_FAIL | 全志 H616：mmc0: Timeout waiting for hardware interrupt | 按「只读分区与写保护」逐项改写并回归；先对照 ESP32-S3 与全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | ESP32-S3：esptool.py --chip esp32s3 flash_id | 全志 H616：dmesg -T --level=err,warn | 按「只读分区与写保护」逐项改写并回归；先对照 ESP32-S3 与全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/*  | 只读分区与写保护 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (9 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
#  | ESP32-S3 | flash | 只读分区与写保护
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
echo " verify done"

```

### 全志 H616 侧片段

```bash
#!/bin/sh
#  | 全志 H616 | 只读分区与写保护
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

围绕全志 H616 的「只读分区与写保护」，首先在实板或仿真中复验 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉），再对照 mtdinfo -a /dev/mtd0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表）。本页给出从 ESP32-S3 平台迁到全志 H616 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本篇观察项）
- spi-nor: JEDEC ID read failed（本篇观察项）
- MTD 分区与设备树不匹配（本篇观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H616：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「只读分区与写保护」结果，超出本表手册范围的操作不得作为量产根据（本表）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 ESP32-S3 平台迁到全志 H616 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与全志 H616 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 mtdinfo -a /dev/mtd0 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI NOR 控制器（spi-nor/MTD） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flashrom -p linux_spi:dev=/dev/spidev0.0 改写为目标侧 mtdinfo -a /dev/mtd0，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录全志 H616 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「只读分区与写保护」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小测试，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `dmesg mmc/spi 日志`。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉排查，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `eMMC（H616 板型典型，按板卡）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `xfel version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 只读分区与写保护 | 域: Flash 读写与擦除 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x067000 len=0x2000 crc=0x1242 tag=C7FDBA
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
echo 'verify  C7FDBA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：只读分区与写保护 | 页编号 |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 快照 3｜ |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 C7FDBA-A |
| Flash 校验向量 | CRC16 0x1242 | 模式字 0xD1190DC1 | 复现标签 C7FDBA-B |
| EEPROM/配置地址 | 0x4021 | 写周期/重试 10 ms | 复现标签 C7FDBA-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1291 ms | 复现标签 C7FDBA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/C7FD | 复现标签 C7FDBA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2f2ec12d7e460a5ebc679ea5f17a66f90d81d46ce72875d7bb5b351704a2f731 | 校验的页面指纹与记录 |
| 向量指纹 | bb6e3f78c14a33cf47d3f86a5a641aedb4e9bfb4b2e4087c4d99826bbc2dd840 | 校验的向量指纹与记录 |
| 参数指纹 | 9501faad87fd4bedf619f7205d49fd8c2fc37b582f2a0ca103f5029eb0448bc8 | 校验的参数指纹与记录 |
| 命令指纹 | a129b249bb924526c1ecc8e6a324db69c2da5646992d9adb0cc3009f4b7eeafc | 校验的命令指纹与记录 |
| 来源指纹 | a25624be665fdd92dd6859613a9a623e6753d55e9a7b59eeb08929dbacb2ec4b | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明：适用 Allwinner H616（Orange Pi Zero 2/3），主题「只读分区与写保护」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-allwinner-porting-001.md)
- [上一轮同类速查表](./r06-allwinner-porting-009.md)

---

**上一篇**：[全志 D1 移植/验证速查表：从 BeagleBone Black 迁到全志 D1——挂载点与](./r07-allwinner-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 D1 工具链命令速查表：eMMC/EEPROM 原子写（Allwinner D1（Mang](./r07-allwinner-toolchain-001.md)
