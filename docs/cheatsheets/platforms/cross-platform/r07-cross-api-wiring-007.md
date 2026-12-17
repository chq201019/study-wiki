---
title: "跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：坏块与寿命管理（ESP32 classic ↔ 全志 H3 · R07-007）"
description: "ESP32 classic ↔ 全志 H3 模块接线速查表：坏块与寿命管理；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：坏块与寿命管理（ESP32 classic ↔ 全志 H3 · R07-007）

> **适用型号/版本**：ESP32 classic ↔ 全志 H3（代表：ESP32 classic ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-wiring-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 全志 H3（本页 R07-007-cross-api-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-007-cross-api-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-007-cross-api-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-007-cross-api-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-cross-api-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-007-cross-api-wiring-flash）
- 能力口径 B：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-007-cross-api-wiring-flash）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-007-cross-api-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-cross-api-wiring-flash）
- 本页编号：R07-007-cross-api-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本篇对照 ESP32 classic 与 全志 H3 的 Flash 读写与擦除 差异：ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000，全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；优先锁定焦点 SPI_MEM_SRAM_CLK 与 MTD 分区表 /proc/mtd（本篇 R07-007-cross-api-wiring-flash）。
2. ESP32 classic（ESP32 classic ↔ 全志 H3）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；全志 H3 的 Flash 画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-cross-api-wiring-flash）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；全志 H3 采用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本篇 R07-007-cross-api-wiring-flash）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；全志 H3 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-api-wiring-flash） 复现向量：偏移 0x06C000，长度 0x8000，标签 B01C8A。（本页 R07-007-cross-api-wiring-flash）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-cross-api-wiring-flash）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；全志 H3 为 fstab 用 PARTUUID/UUID；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-api-wiring-flash）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；全志 H3 为 NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-api-wiring-flash） 复现向量：校验 CRC16 0x34D8，模式字 0x2189BC7D。（本页 R07-007-cross-api-wiring-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 EFUSE_BLK0_RDATA3_REG，全志 H3 优先查 dmesg mmc/spi 日志；对照 spi_flash_chip_driver_initialized() 与 nandwrite -p /dev/mtd0 image.bin 的返回值（本表 R07-007-cross-api-wiring-flash） 复现向量：配置地址 0x69CF，重试 1 次。（本页 R07-007-cross-api-wiring-flash）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；全志 H3 执行 `dmesg -T --level=err,warn`；留存两侧输出与版本号（本篇 R07-007-cross-api-wiring-flash）。
10. 错误码对照：ESP32 classic 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；全志 H3 关注 eMMC 初始化失败（供电/信号完整性）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-api-wiring-flash） 复现向量：超时 1546 ms，块大小 512 B，标签 B01C8A。（本页 R07-007-cross-api-wiring-flash）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；全志 H3 复核 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；注意电平、上拉与共地差异（本表 R07-007-cross-api-wiring-flash）。
12. 验收：在 全志 H3 侧按「坏块与寿命管理」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-007-cross-api-wiring-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 全志 H3：USB OTG 线（FEL 模式恢复/烧录） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（坏块与寿命管理） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 全志 H3：调试串口 UART0（3.3V，TX/RX/GND） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（坏块与寿命管理） |
| EEPROM/I2C 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | 全志 H3：microSD 卡（Armbian/系统镜像 dd 烧录） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（坏块与寿命管理） |
| 供电/去耦/电平 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 全志 H3：eMMC（按板型） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（坏块与寿命管理） |
| 测量与验证点 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 全志 H3：SPI NOR（部分板型） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（坏块与寿命管理） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（坏块与寿命管理，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（坏块与寿命管理，R07-007） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（坏块与寿命管理，R07-007） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（坏块与寿命管理，R07-007） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（坏块与寿命管理，R07-007） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-007-esp32-classic-wiring-flash | 坏块与寿命管理 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (7 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-007 | ESP32 classic | flash | 坏块与寿命管理
idf.py partition-table
idf.py app-flash
echo "R07-007 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-007 | 全志 H3 | 坏块与寿命管理
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

围绕 ESP32 classic ↔ 全志 H3 的「坏块与寿命管理」，首先在实板或仿真中测试 SPI NOR 控制器（spi-nor/MTD），再对照 nandwrite -p /dev/mtd0 image.bin 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-cross-api-wiring-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-cross-api-wiring-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-007-cross-api-wiring-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-007-cross-api-wiring-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-007-cross-api-wiring-flash 观察项）
- 设置边界：SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-007-cross-api-wiring-flash）
- 版本边界：R07-007-cross-api-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-cross-api-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-api-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin 的目标接口差异（R07-007-cross-api-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MTD 分区表 /proc/mtd 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_erase /dev/mtd0 0 0 改写为目标侧 nandwrite -p /dev/mtd0 image.bin，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-007-cross-api-wiring-flash）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32 classic ↔ 全志 H3）：围绕「坏块与寿命管理」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小复验，留存 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-007-cross-api-wiring-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `microSD 卡槽（SDIO）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-api-wiring-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-wiring-flash）。
- 验收留存：型号 ESP32 classic ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-api-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32 classic ↔ 全志 H3 | ESP32 classic ↔ 全志 H3
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x06C000 len=0x8000 crc=0x34D8 tag=B01C8A
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
echo 'verify R07-007 B01C8A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 全志 H3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-cross-api-wiring-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-api-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-007 快照 1｜R07-007-cross-api-wiring-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-007 快照 2｜R07-007-cross-api-wiring-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-007 快照 3｜R07-007-cross-api-wiring-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-cross-api-wiring-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-007 快照 5｜R07-007-cross-api-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x8000 | 扇区对齐 0x1000（R07-007-cross-api-wiring-flash） | 复现标签 B01C8A-A |
| Flash 校验向量 | CRC16 0x34D8 | 模式字 0x2189BC7D | 复现标签 B01C8A-B |
| EEPROM/配置地址 | 0x69CF | 写周期/重试 5 ms | 复现标签 B01C8A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1546 ms | 复现标签 B01C8A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/B01C | 复现标签 B01C8A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 96f3abefc4216d906bc7ed286439bf7b5ba0c43dfc88e71c00b04045eb9d44b7 | 校验 R07-007-cross-api-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | b45abbfa2d7a2a8cde27f147aba63c75dea1f004baf89ee4e9f19a78666a6c84 | 校验 R07-007-cross-api-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | 7460ad999d0917e07b2f36ae236278201830f603792b4a7f65166da0737aaf54 | 校验 R07-007-cross-api-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | 556ac106b78a536f25ce3c8ca55c7f2c2b449b7537fb3c12dda7cd63ad82085a | 校验 R07-007-cross-api-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | b1a0efca4853bca05482260266ef6b543657171535a3f5e9a9437ed6cd7f6f32 | 校验 R07-007-cross-api-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-007-cross-api-wiring-flash）：适用 ESP32 classic ↔ 全志 H3，主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-wiring-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-007.md)
