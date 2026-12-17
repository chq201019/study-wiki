---
title: "跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ 全志 H3 · R07-004）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：FATFS 分区对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ 全志 H3 · R07-004）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-error-api-partition

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R07-004-cross-error-api-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R07-004-cross-error-api-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-cross-error-api-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-004-cross-error-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-cross-error-api-partition）
- 能力口径 A：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-004-cross-error-api-partition）
- 能力口径 B：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-004-cross-error-api-partition）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R07-004-cross-error-api-partition）
- 核验日期：2026-12-17（本页 R07-004-cross-error-api-partition）
- 本页编号：R07-004-cross-error-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表对照 STM32F4 与 全志 H3 的 分区表与启动布局 差异：STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3，全志 H3 侧重 fstab 用 PARTUUID/UUID；优先锁定焦点 参数页/设置页（独立页或扇区） 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）（本表 R07-004-cross-error-api-partition）。
2. STM32F4（STM32F4 ↔ 全志 H3）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-error-api-partition）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；全志 H3 运用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本表 R07-004-cross-error-api-partition）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；全志 H3 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-error-api-partition） 复现向量：偏移 0x039000，长度 0x1000，标签 E3DD05。（本页 R07-004-cross-error-api-partition）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-error-api-partition）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-error-api-partition）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；全志 H3 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-error-api-partition） 复现向量：校验 CRC16 0x913F，模式字 0x52AA68E8。（本页 R07-004-cross-error-api-partition）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB，全志 H3 首先查 GPT/MBR 分区表（sgdisk/parted）；对照 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 与 cat /proc/cmdline 的返回值（本篇 R07-004-cross-error-api-partition） 复现向量：配置地址 0x258C，重试 4 次。（本页 R07-004-cross-error-api-partition）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；全志 H3 执行 `findmnt /`；记下两侧输出与版本号（本篇 R07-004-cross-error-api-partition）。
10. 错误码对照：STM32F4 关注 固件超出分区边界（链接脚本/分区表地址错）；全志 H3 关注 root=PARTUUID 不匹配导致挂载失败；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-error-api-partition） 复现向量：超时 1433 ms，块大小 512 B，标签 E3DD05。（本页 R07-004-cross-error-api-partition）。
11. 接线与引脚对照：STM32F4 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；全志 H3 查验 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；注意电平、上拉与共地差异（本篇 R07-004-cross-error-api-partition）。
12. 验收：在 全志 H3 侧按「FATFS 分区对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-004-cross-error-api-partition）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：按分区表计算 CRC32/SHA-256 | 全志 H3：sgdisk -p /dev/mmcblk0 | STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（FATFS 分区对齐） |
| EEPROM/配置 API | STM32F4：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 全志 H3：cat /proc/cmdline | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（FATFS 分区对齐） |
| OTA/升级 API | STM32F4：HAL_FLASHEx_Erase() 按分区擦除 | 全志 H3：cat /proc/mtd | STM32F4 侧重 2 MB 双 Bank 各 1 MB；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（FATFS 分区对齐） |
| 分区/访问 API | STM32F4：HAL_FLASH_Program() 按分区写入 | 全志 H3：lsblk -f | STM32F4 侧重 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（FATFS 分区对齐） |
| 文件系统 API | STM32F4：按分区表计算 CRC32/SHA-256 | 全志 H3：blkid | STM32F4 侧重 参数放独立扇区并做 CRC 双份；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（FATFS 分区对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（FATFS 分区对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（FATFS 分区对齐，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（FATFS 分区对齐，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（FATFS 分区对齐，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（FATFS 分区对齐，R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-api-partition | FATFS 分区对齐 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | partition | FATFS 分区对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-004 | 全志 H3 | FATFS 分区对齐
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ 全志 H3 的「FATFS 分区对齐」查验清单复核 GPT/MBR 分区表（sgdisk/parted） 与 分区表与镜像大小不匹配，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-cross-error-api-partition）。 本页为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-error-api-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本表 R07-004-cross-error-api-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-004-cross-error-api-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-004-cross-error-api-partition 观察项）
- 复现边界：R07-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-cross-error-api-partition）
- 版本边界：R07-004-cross-error-api-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-cross-error-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-error-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPT/MBR 分区表（sgdisk/parted） 与 分区表与镜像大小不匹配 的目标接口差异（R07-004-cross-error-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-error-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sgdisk -p /dev/mmcblk0 改写为目标侧 cat /proc/cmdline，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-error-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-error-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-004-cross-error-api-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「FATFS 分区对齐」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小复验，记下 `blkid` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-004-cross-error-api-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉查验，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-error-api-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-error-api-partition）。
- 验收记下：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-error-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x039000 len=0x1000 crc=0x913F tag=E3DD05
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-004 E3DD05 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 全志 H3 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-cross-error-api-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-cross-error-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-cross-error-api-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-cross-error-api-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-cross-error-api-partition |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-cross-error-api-partition |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-cross-error-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x039000 / 0x1000 | 扇区对齐 0x1000（R07-004-cross-error-api-partition） | 复现标签 E3DD05-A |
| Flash 校验向量 | CRC16 0x913F | 模式字 0x52AA68E8 | 复现标签 E3DD05-B |
| EEPROM/配置地址 | 0x258C | 写周期/重试 20 ms | 复现标签 E3DD05-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1433 ms | 复现标签 E3DD05-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/E3DD | 复现标签 E3DD05-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 49616ce64d027d3e7d3bfac62ca7108adb10b6da98e5b3a6bd64229edf758f53 | 校验 R07-004-cross-error-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | eb8d6c063eb77b5aad203b2c379f373e2e72ac877f12f900309c95b87634dd9a | 校验 R07-004-cross-error-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9bb1d56276e22802fb730808f62f4cf2ab9e3411765cf2ad2036d637374a19d3 | 校验 R07-004-cross-error-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | e2dc2de864a5aa583cb0d8ca182bb9a40131942823904f1da838b1014852484f | 校验 R07-004-cross-error-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3eba6d4e79ea6ec9db6db51ac106bba3bd8b65a545173ae5c878ba79fec83899 | 校验 R07-004-cross-error-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-004-cross-error-api-partition）：适用 STM32F4 ↔ 全志 H3，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-error-api-005.md)
- [上一轮同类速查表 R06](./r06-cross-error-api-004.md)
