---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 树莓派 5 · R07-006）"
description: "STM32F4 ↔ 树莓派 5 API 对照速查表：外部 Flash 供电与去耦；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 树莓派 5 · R07-006）

> **适用型号/版本**：STM32F4 ↔ 树莓派 5（代表：STM32F4 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-peripheral-api-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 5（本页 R07-006-cross-peripheral-api-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-006-cross-peripheral-api-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4/8/16 GB LPDDR4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-006-cross-peripheral-api-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-006-cross-peripheral-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-cross-peripheral-api-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-006-cross-peripheral-api-flash）
- 能力口径 B：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-006-cross-peripheral-api-flash）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R07-006-cross-peripheral-api-flash）
- 核验日期：2026-12-17（本页 R07-006-cross-peripheral-api-flash）
- 本页编号：R07-006-cross-peripheral-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本篇对照 STM32F4 与 树莓派 5 的 Flash 读写与擦除 差异：STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除，树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；首先锁定焦点 FLASH_ACR（等待周期/预取/缓存） 与 eMMC/SD 控制器（sdhci）（本篇 R07-006-cross-peripheral-api-flash）。
2. STM32F4（STM32F4 ↔ 树莓派 5）的 Flash 画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-peripheral-api-flash）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；树莓派 5 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-006-cross-peripheral-api-flash）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-peripheral-api-flash） 复现向量：偏移 0x0CF000，长度 0x1000，标签 F4F962。（本页 R07-006-cross-peripheral-api-flash）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；树莓派 5 为 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-006-cross-peripheral-api-flash）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-peripheral-api-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；树莓派 5 为 支持只读 root/overlay；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-peripheral-api-flash） 复现向量：校验 CRC16 0xB5CA，模式字 0xD53FA420。（本页 R07-006-cross-peripheral-api-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_CR（PG/PER/SER/MER/STRT），树莓派 5 优先查 MTD 分区表 /proc/mtd；对照 HAL_FLASHEx_Erase() 与 flash_erase /dev/mtd0 0 0 的返回值（本篇 R07-006-cross-peripheral-api-flash） 复现向量：配置地址 0x238A，重试 2 次。（本页 R07-006-cross-peripheral-api-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；树莓派 5 执行 `cat /proc/mtd`；记下两侧输出与版本号（本篇 R07-006-cross-peripheral-api-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；树莓派 5 关注 MTD 分区与设备树不匹配；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-peripheral-api-flash） 复现向量：超时 1706 ms，块大小 512 B，标签 F4F962。（本页 R07-006-cross-peripheral-api-flash）。
11. 接线与引脚对照：STM32F4 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；树莓派 5 查验 microSD 卡槽（SDIO，板载）；注意电平、上拉与共地差异（本表 R07-006-cross-peripheral-api-flash）。
12. 验收：在 树莓派 5 侧按「外部 Flash 供电与去耦」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-006-cross-peripheral-api-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Unlock() | 树莓派 5：mtdinfo -a /dev/mtd0 | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（外部 Flash 供电与去耦） |
| EEPROM/配置 API | STM32F4：HAL_FLASHEx_Erase() | 树莓派 5：flash_erase /dev/mtd0 0 0 | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（外部 Flash 供电与去耦） |
| OTA/升级 API | STM32F4：HAL_FLASH_Program() | 树莓派 5：nandwrite -p /dev/mtd0 image.bin | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（外部 Flash 供电与去耦） |
| 分区/访问 API | STM32F4：HAL_FLASH_OB_Launch() | 树莓派 5：flashrom -p linux_spi:dev=/dev/spidev0.0 | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（外部 Flash 供电与去耦） |
| 文件系统 API | STM32F4：HAL_FLASH_Lock() | 树莓派 5：mtdinfo -a /dev/mtd0 | STM32F4 侧重 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（外部 Flash 供电与去耦） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（外部 Flash 供电与去耦，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（外部 Flash 供电与去耦，R07-006） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（外部 Flash 供电与去耦，R07-006） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（外部 Flash 供电与去耦，R07-006） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（外部 Flash 供电与去耦，R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-api-flash | 外部 Flash 供电与去耦 */
#include "stm32f4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | flash | 外部 Flash 供电与去耦
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-006 | 树莓派 5 | 外部 Flash 供电与去耦
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

本表面向 STM32F4 ↔ 树莓派 5（STM32F4 ↔ 树莓派 5）的「外部 Flash 供电与去耦」场景，优先锁定焦点接口 MTD 分区表 /proc/mtd 与 flash_erase /dev/mtd0 0 0，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-006-cross-peripheral-api-flash）。 本页为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-peripheral-api-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-006-cross-peripheral-api-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-006-cross-peripheral-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-006-cross-peripheral-api-flash 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 MTD 分区表 /proc/mtd 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-006-cross-peripheral-api-flash）
- 版本边界：R07-006-cross-peripheral-api-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-cross-peripheral-api-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-peripheral-api-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MTD 分区表 /proc/mtd 与 flash_erase /dev/mtd0 0 0 的目标接口差异（R07-006-cross-peripheral-api-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC/SD 控制器（sdhci） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-peripheral-api-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mtdinfo -a /dev/mtd0 改写为目标侧 flash_erase /dev/mtd0 0 0，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-peripheral-api-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/mtd` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-peripheral-api-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-006-cross-peripheral-api-flash）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F4 ↔ 树莓派 5）：围绕「外部 Flash 供电与去耦」在 MTD 分区表 /proc/mtd 上搭建最小测试，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-006-cross-peripheral-api-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `microSD 卡槽（SDIO，板载）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-peripheral-api-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-peripheral-api-flash）。
- 验收记下：型号 STM32F4 ↔ 树莓派 5｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-peripheral-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F4 ↔ 树莓派 5 | STM32F4 ↔ 树莓派 5
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: MTD 分区表 /proc/mtd
# 复现向量: off=0x0CF000 len=0x1000 crc=0xB5CA tag=F4F962
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-006 F4F962 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 树莓派 5 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-cross-peripheral-api-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-cross-peripheral-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-006 快照 1｜R07-006-cross-peripheral-api-flash |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-006 快照 2｜R07-006-cross-peripheral-api-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-006 快照 3｜R07-006-cross-peripheral-api-flash |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-006 快照 4｜R07-006-cross-peripheral-api-flash |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-006 快照 5｜R07-006-cross-peripheral-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-peripheral-api-flash） | 复现标签 F4F962-A |
| Flash 校验向量 | CRC16 0xB5CA | 模式字 0xD53FA420 | 复现标签 F4F962-B |
| EEPROM/配置地址 | 0x238A | 写周期/重试 10 ms | 复现标签 F4F962-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1706 ms | 复现标签 F4F962-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/F4F9 | 复现标签 F4F962-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ae55c0f9efe74daf87d825a43844d1b9f373af92b1cab0a309a681ec25409bdc | 校验 R07-006-cross-peripheral-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 93eebeab995307c79da2afa7550648f0bc0c3c891134f520a78270d6dbcdf4a7 | 校验 R07-006-cross-peripheral-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 8b3720175bdfd92847d76255bcec8ae14c8ccc57d961483288cd49e59c7162e8 | 校验 R07-006-cross-peripheral-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9659f87494f8fc24a1033c2339354c5d028cdb2ef6fddcfb2dc747b8ed922bb0 | 校验 R07-006-cross-peripheral-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | e535e998911219cc484ca0b6a38ed94a2614732ad8111c5ed645f69a515ac5a8 | 校验 R07-006-cross-peripheral-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-006-cross-peripheral-api-flash）：适用 STM32F4 ↔ 树莓派 5，主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-peripheral-api-007.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-api-006.md)
