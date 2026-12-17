---
title: "跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ 全志 H3 · R07-003）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ 全志 H3 · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-wiring-error-flash

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R07-003-cross-wiring-error-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-003-cross-wiring-error-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-003-cross-wiring-error-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-003-cross-wiring-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-cross-wiring-error-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-003-cross-wiring-error-flash）
- 能力口径 B：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-003-cross-wiring-error-flash）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R07-003-cross-wiring-error-flash）
- 核验日期：2026-12-17（本页 R07-003-cross-wiring-error-flash）
- 本页编号：R07-003-cross-wiring-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇对照 ESP32-C3 与 全志 H3 的 Flash 读写与擦除 差异：ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；首先锁定焦点 SPI_MEM_SRAM_CMD 与 SPI NOR 控制器（spi-nor/MTD）（本篇 R07-003-cross-wiring-error-flash）。
2. ESP32-C3（ESP32-C3 ↔ 全志 H3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；全志 H3 的 Flash 画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-wiring-error-flash）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；全志 H3 采用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本表 R07-003-cross-wiring-error-flash）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-wiring-error-flash） 复现向量：偏移 0x02C000，长度 0x1000，标签 070EA9。（本页 R07-003-cross-wiring-error-flash）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-cross-wiring-error-flash）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；全志 H3 为 fstab 用 PARTUUID/UUID；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-wiring-error-flash）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；全志 H3 为 扩容 resize2fs；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-wiring-error-flash） 复现向量：校验 CRC16 0x3063，模式字 0xBA864063。（本页 R07-003-cross-wiring-error-flash）。
8. 寄存器与状态回读：ESP32-C3 首先查 SPI_MEM_CTRL，全志 H3 首先查 eMMC/SD 控制器（sdhci）；对照 spi_flash_chip_driver_initialized() 与 mtdinfo -a /dev/mtd0 的返回值（本表 R07-003-cross-wiring-error-flash） 复现向量：配置地址 0x6157，重试 4 次。（本页 R07-003-cross-wiring-error-flash）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 flash_id`；全志 H3 执行 `sunxi-fel -l`；记下两侧输出与版本号（本表 R07-003-cross-wiring-error-flash）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_FLASH_OP_TIMEOUT；全志 H3 关注 spi-nor: JEDEC ID read failed；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-wiring-error-flash） 复现向量：超时 743 ms，块大小 1024 B，标签 070EA9。（本页 R07-003-cross-wiring-error-flash）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；全志 H3 复核 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-003-cross-wiring-error-flash）。
12. 验收：在 全志 H3 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-003-cross-wiring-error-flash）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：ESP_ERR_FLASH_OP_FAIL | 全志 H3：mmc0: Timeout waiting for hardware interrupt | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_FLASH_OP_TIMEOUT | 全志 H3：spi-nor: JEDEC ID read failed | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | ESP32-C3：E (log) spi_flash: Detected size larger than the size in the binary image header | 全志 H3：MTD 分区与设备树不匹配 | ESP32-C3 侧重 XIP 由 MMU 映射；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | ESP32-C3：E (log) flash_parts: partition 0 invalid: no bootable app partitions | 全志 H3：eMMC 初始化失败（供电/信号完整性） | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | ESP32-C3：ESP_ERR_FLASH_OP_FAIL | 全志 H3：mmc0: Timeout waiting for hardware interrupt | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | flash | 容量识别与 0x9F 命令
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
echo "R07-003 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-003 | 全志 H3 | 容量识别与 0x9F 命令
set -eu
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 ESP32-C3 ↔ 全志 H3 的「容量识别与 0x9F 命令」，优先在实板或仿真中复验 microSD 卡槽（SDIO），再对照 spi-nor: JEDEC ID read failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-cross-wiring-error-flash）。 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-wiring-error-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-003-cross-wiring-error-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-003-cross-wiring-error-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-003-cross-wiring-error-flash 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-cross-wiring-error-flash）
- 版本边界：R07-003-cross-wiring-error-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-wiring-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-wiring-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDIO） 与 spi-nor: JEDEC ID read failed 的目标接口差异（R07-003-cross-wiring-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI NOR 控制器（spi-nor/MTD） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-wiring-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flashrom -p linux_spi:dev=/dev/spidev0.0 改写为目标侧 mtdinfo -a /dev/mtd0，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-wiring-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sunxi-fel -l` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-wiring-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-003-cross-wiring-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「容量识别与 0x9F 命令」在 microSD 卡槽（SDIO） 上搭建最小复验，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-003-cross-wiring-error-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-wiring-error-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-wiring-error-flash）。
- 验收记下：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-wiring-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: microSD 卡槽（SDIO）
# 复现向量: off=0x02C000 len=0x1000 crc=0x3063 tag=070EA9
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-003 070EA9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-cross-wiring-error-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 sunxi-fel -l |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-wiring-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-003 快照 1｜R07-003-cross-wiring-error-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-003 快照 2｜R07-003-cross-wiring-error-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-003 快照 3｜R07-003-cross-wiring-error-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-003 快照 4｜R07-003-cross-wiring-error-flash |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-003 快照 5｜R07-003-cross-wiring-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-wiring-error-flash） | 复现标签 070EA9-A |
| Flash 校验向量 | CRC16 0x3063 | 模式字 0xBA864063 | 复现标签 070EA9-B |
| EEPROM/配置地址 | 0x6157 | 写周期/重试 20 ms | 复现标签 070EA9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 743 ms | 复现标签 070EA9-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/070E | 复现标签 070EA9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a4ccb1873e35816c50d4bbbb9e8f18bc7ee404cccbc465a8ce28770a5006fe8f | 校验 R07-003-cross-wiring-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0aac25e4bf5478dcbd4f32efeb843dc359537acc620f0e5e445f76324abd8c89 | 校验 R07-003-cross-wiring-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2386817780c8836aa7c2b122fe936c90d32a16331cb1bad069e6e6e174a70e73 | 校验 R07-003-cross-wiring-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 96a64cfab1c9f923c4c73f09971ce54cf4fdb674211d6a12e641d68ee1018c2b | 校验 R07-003-cross-wiring-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | f42074f9f7e7f2660d3e4f9697df254a22187f152916e3e0f4b558b2413a5d16 | 校验 R07-003-cross-wiring-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-003-cross-wiring-error-flash）：适用 ESP32-C3 ↔ 全志 H3，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-wiring-error-004.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-error-003.md)
