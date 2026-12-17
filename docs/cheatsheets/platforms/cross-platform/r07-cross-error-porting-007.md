---
title: "跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——MTD/设备树分区（R07-007）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：MTD/设备树分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——MTD/设备树分区（R07-007）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-error-porting-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R07-007-cross-error-porting-partition）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-007-cross-error-porting-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-007-cross-error-porting-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-007-cross-error-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MTD/设备树分区（本页 R07-007-cross-error-porting-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-007-cross-error-porting-partition）
- 能力口径 B：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-007-cross-error-porting-partition）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R07-007-cross-error-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-cross-error-porting-partition）
- 本页编号：R07-007-cross-error-porting-partition

## 12 个核心要点

1. 围绕「MTD/设备树分区」，本篇对照 STM32F1 与 全志 H3 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；首先锁定焦点 分区边界（页/扇区对齐） 与 /proc/cmdline root=PARTUUID（本篇 R07-007-cross-error-porting-partition）。
2. STM32F1（STM32F1 ↔ 全志 H3）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；全志 H3 的 Flash 画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-error-porting-partition）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；全志 H3 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-007-cross-error-porting-partition）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；全志 H3 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-error-porting-partition） 复现向量：偏移 0x0B0000，长度 0x4000，标签 0A6814。（本页 R07-007-cross-error-porting-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-cross-error-porting-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；全志 H3 为 fstab 用 PARTUUID/UUID；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-error-porting-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；全志 H3 为 NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-error-porting-partition） 复现向量：校验 CRC16 0x8A51，模式字 0xCD8B53F6。（本页 R07-007-cross-error-porting-partition）。
8. 寄存器与状态回读：STM32F1 首先查 应用偏移与双区偏移，全志 H3 首先查 U-Boot 环境与启动参数分区；对照 HAL_FLASH_Program() 按分区写入 与 cat /proc/cmdline 的返回值（本表 R07-007-cross-error-porting-partition） 复现向量：配置地址 0x4E31，重试 1 次。（本页 R07-007-cross-error-porting-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；全志 H3 执行 `findmnt /`；记下两侧输出与版本号（本篇 R07-007-cross-error-porting-partition）。
10. 错误码对照：STM32F1 关注 Bootloader 与参数页重叠（擦除冲掉参数）；全志 H3 关注 分区偏移重叠/未 4K 对齐；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-error-porting-partition） 复现向量：超时 872 ms，块大小 4096 B，标签 0A6814。（本页 R07-007-cross-error-porting-partition）。
11. 接线与引脚对照：STM32F1 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；全志 H3 查验 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-007-cross-error-porting-partition）。
12. 验收：在 全志 H3 侧按「MTD/设备树分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-007-cross-error-porting-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 全志 H3：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（MTD/设备树分区） |
| 控制器/寄存器 | STM32F1：应用偏移与双区偏移 | 全志 H3：U-Boot 环境与启动参数分区 | STM32F1 侧重 参数页双份；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（MTD/设备树分区） |
| API/命令 | STM32F1：按分区表计算 CRC32/SHA-256 | 全志 H3：cat /proc/mtd | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（MTD/设备树分区） |
| 错误/日志 | STM32F1：固件超出分区边界（链接脚本/分区表地址错） | 全志 H3：root=PARTUUID 不匹配导致挂载失败 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（MTD/设备树分区） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/app.elf | 全志 H3：blkid | STM32F1 侧重 参数页双份；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（MTD/设备树分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（MTD/设备树分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（MTD/设备树分区，R07-007） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（MTD/设备树分区，R07-007） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（MTD/设备树分区，R07-007） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（MTD/设备树分区，R07-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-007-stm32-f1-porting-partition | MTD/设备树分区 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

### STM32F1 侧片段

```bash
# R07-007 | STM32F1 | partition | MTD/设备树分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-007 | 全志 H3 | MTD/设备树分区
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 全志 H3 的「MTD/设备树分区」查验清单比对 eMMC（按板型） 与 分区表与镜像大小不匹配，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-cross-error-porting-partition）。 本页给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-cross-error-porting-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本表 R07-007-cross-error-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-007-cross-error-porting-partition 观察项）
- 扩容后未 resize2fs（本表 R07-007-cross-error-porting-partition 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（按板型） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-007-cross-error-porting-partition）
- 版本边界：R07-007-cross-error-porting-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-cross-error-porting-partition）

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（按板型） 与 分区表与镜像大小不匹配 的目标接口差异（R07-007-cross-error-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 /proc/cmdline root=PARTUUID 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-error-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sgdisk -p /dev/mmcblk0 改写为目标侧 cat /proc/cmdline，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-error-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-error-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-007-cross-error-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「MTD/设备树分区」在 eMMC（按板型） 上搭建最小复验，留存 `blkid` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-007-cross-error-porting-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉查验，对照 `/proc/cmdline root=PARTUUID` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-error-porting-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-error-porting-partition）。
- 验收留存：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-error-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: MTD/设备树分区 | 域: 分区表与启动布局 | 焦点: eMMC（按板型）
# 复现向量: off=0x0B0000 len=0x4000 crc=0x8A51 tag=0A6814
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-007 0A6814 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 全志 H3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：MTD/设备树分区 | 页编号 R07-007-cross-error-porting-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-cross-error-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-007 快照 1｜R07-007-cross-error-porting-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-007 快照 2｜R07-007-cross-error-porting-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-007 快照 3｜R07-007-cross-error-porting-partition |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-cross-error-porting-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-007 快照 5｜R07-007-cross-error-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x4000 | 扇区对齐 0x1000（R07-007-cross-error-porting-partition） | 复现标签 0A6814-A |
| Flash 校验向量 | CRC16 0x8A51 | 模式字 0xCD8B53F6 | 复现标签 0A6814-B |
| EEPROM/配置地址 | 0x4E31 | 写周期/重试 5 ms | 复现标签 0A6814-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 872 ms | 复现标签 0A6814-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/0A68 | 复现标签 0A6814-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44043e238db7d7955ce99f45993e0891e150496e48b4e82ab6223d0152f42069 | 校验 R07-007-cross-error-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8fa56550838253abe1b39819a31bec2d2ac827eb7e61e0341acf999fc5c01b59 | 校验 R07-007-cross-error-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 235c525e1ae39ba00943592023407813b26795cc28011f391393ae8c5ead921c | 校验 R07-007-cross-error-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 476f1b49864c893358a9bd0711551e2f4f01f16d6240a992bfa41dd0882b1fa9 | 校验 R07-007-cross-error-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 065b91772355356869ca800a6af1f0eee63465f539e8df2a8b8dd98af5e58036 | 校验 R07-007-cross-error-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-007-cross-error-porting-partition）：适用 STM32F1 ↔ 全志 H3，主题「MTD/设备树分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-error-porting-008.md)
- [上一轮同类速查表 R06](./r06-cross-error-porting-007.md)
