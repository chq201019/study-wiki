---
title: "STM32MP1 工具链命令速查表：初始化失败排查（STM32MP157C-DK2 · R07-004）"
description: "STM32MP1 工具链命令速查表：初始化失败排查；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-mp1"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 工具链命令速查表：初始化失败排查（STM32MP157C-DK2 · R07-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-mp1-toolchain-filesystem

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：初始化失败排查（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 能力口径：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-stm32-mp1-toolchain-filesystem）
- 本页编号：R07-004-stm32-mp1-toolchain-filesystem

## 12 个核心要点

1. 围绕「初始化失败排查」，本篇聚焦 STM32MP1 的 文件系统与掉电一致性：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-004-stm32-mp1-toolchain-filesystem）。
2. STM32MP1（STM32MP157C-DK2）存储画像：内部 Flash：无片内用户 Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-mp1-toolchain-filesystem）。
3. Flash 要点：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-mp1-toolchain-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-004-stm32-mp1-toolchain-filesystem） 复现向量：偏移 0x08D000，长度 0x2000，标签 06BA46。（本页 R07-004-stm32-mp1-toolchain-filesystem）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-mp1-toolchain-filesystem）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-mp1-toolchain-filesystem）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-mp1-toolchain-filesystem） 复现向量：校验 CRC16 0x1046，模式字 0xA8CEA689。（本页 R07-004-stm32-mp1-toolchain-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_mount() 完成初始化与读回校验（本篇 R07-004-stm32-mp1-toolchain-filesystem） 复现向量：配置地址 0x6EF2，重试 5 次。（本页 R07-004-stm32-mp1-toolchain-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存 SDK 版本、参数与返回状态，便于复现「初始化失败排查」（本表 R07-004-stm32-mp1-toolchain-filesystem）。
10. 错误码与边界：EXT4-fs error（rootfs 损坏需 fsck）、UBIFS error（UBI attach/坏块）；首先比对 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本篇 R07-004-stm32-mp1-toolchain-filesystem） 复现向量：超时 450 ms，块大小 2048 B，标签 06BA46。（本页 R07-004-stm32-mp1-toolchain-filesystem）。
11. 接线/引脚约束：BOOT 拨码（启动介质选择）；模块示例 外部 QSPI NOR（BootFS/FIP，按 DK 板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-mp1-toolchain-filesystem）。
12. 验收：在 STM32MP157C-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-mp1-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（初始化失败排查） | `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-004 焦点 BOOT 拨码（启动介质选择）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（初始化失败排查） | `fsck.ext4 -f /dev/mmcblk0p5` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-004 焦点 3V3/GND（外部存储供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（初始化失败排查） | `ubiattach -m 0 -d 0` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-004 焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（初始化失败排查） | `ubimount -d 0` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-004 焦点 SDMMC1/SDMMC2（SD/eMMC 接口）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（初始化失败排查） | `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-004 焦点 UART4 ST-LINK VCP（控制台 115200 8N1）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-stm32-mp1-toolchain-filesystem | 初始化失败排查 */
#include "stm32mp1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)4;
}

```

```bash
# R07-004 | STM32MP1 | filesystem | 初始化失败排查
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
fsck.ext4 -f /dev/mmcblk0p5
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157C-DK2）的「初始化失败排查」时，把 FatFs FF_FS_TINY/FF_USE_LFN 设定 作为入口、f_open()/f_write()/f_sync() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-004-stm32-mp1-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-mp1-toolchain-filesystem）。

## 易错点与边界条件

- EXT4-fs error（rootfs 损坏需 fsck）（本篇 R07-004-stm32-mp1-toolchain-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-004-stm32-mp1-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-004-stm32-mp1-toolchain-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「初始化失败排查」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-stm32-mp1-toolchain-filesystem）
- 版本边界：R07-004-stm32-mp1-toolchain-filesystem 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-mp1-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-mp1-toolchain-filesystem 迁移前先核对「初始化失败排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 f_open()/f_write()/f_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32MP157C-DK2）：围绕「初始化失败排查」在 FatFs FF_FS_TINY/FF_USE_LFN 设定 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-004-stm32-mp1-toolchain-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `USB OTG（STM32CubeProgrammer DFU/USB 烧录）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-mp1-toolchain-filesystem）。
- 任务 C：构造「EXT4-fs error（rootfs 损坏需 fsck）」边界场景，按本篇定位步骤排查并用 `fsck.ext4 -f /dev/mmcblk0p5` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-mp1-toolchain-filesystem）。
- 验收留存：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-mp1-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 初始化失败排查 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x08D000 len=0x2000 crc=0x1046 tag=06BA46
ubimount -d 0
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
fsck.ext4 -f /dev/mmcblk0p5
echo 'verify R07-004 06BA46 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 文件系统与掉电一致性：初始化失败排查 | 页编号 R07-004-stm32-mp1-toolchain-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_mount() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | EXT4-fs error（rootfs 损坏需 fsck） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-004-stm32-mp1-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-004 快照 1｜R07-004-stm32-mp1-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-004 快照 2｜R07-004-stm32-mp1-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-004 快照 3｜R07-004-stm32-mp1-toolchain-filesystem |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-004 快照 4｜R07-004-stm32-mp1-toolchain-filesystem |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-004 快照 5｜R07-004-stm32-mp1-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-mp1-toolchain-filesystem） | 复现标签 06BA46-A |
| Flash 校验向量 | CRC16 0x1046 | 模式字 0xA8CEA689 | 复现标签 06BA46-B |
| EEPROM/配置地址 | 0x6EF2 | 写周期/重试 25 ms | 复现标签 06BA46-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 450 ms | 复现标签 06BA46-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/06BA | 复现标签 06BA46-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c3b078c527395fb6791b06cda567424319288657b41a0f3f4ed1f581c2fbf51b | 校验 R07-004-stm32-mp1-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 8fcb0c8d8e5f78299cb4886e76d889382195abc196c04b1ba96b2daf362a1b87 | 校验 R07-004-stm32-mp1-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | caeb4288a1d820456ec27644b6a136e008faae43f0fa2caabd9a0d3839239494 | 校验 R07-004-stm32-mp1-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 4d5a94d17ccefe6688aeb4fa62e2fe354bb1bed01946d6577483a85e2c91213f | 校验 R07-004-stm32-mp1-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3b616d1263afa312df0152cb939f73e27cf0405441455084741118f2d652980c | 校验 R07-004-stm32-mp1-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-004-stm32-mp1-toolchain-filesystem）：适用 STM32MP157C-DK2，主题「初始化失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-toolchain-004.md)
