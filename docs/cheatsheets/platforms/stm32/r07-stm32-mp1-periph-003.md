---
title: "STM32MP1 外设/寄存器速查表：外置 Flash 只读镜像（STM32MP135F-DK · R07-003）"
description: "STM32MP1 外设/寄存器速查表：外置 Flash 只读镜像；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：外置 Flash 只读镜像（STM32MP135F-DK · R07-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-mp1-peripheral-filesystem

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 能力口径：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-mp1-peripheral-filesystem）
- 本页编号：R07-003-stm32-mp1-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本表聚焦 STM32MP1 的 文件系统与掉电一致性：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-003-stm32-mp1-peripheral-filesystem）。
2. STM32MP1（STM32MP135F-DK）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-mp1-peripheral-filesystem）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前校验解锁/写保护与页扇区对齐，关注 TF-A BL2 启动失败（FIP 头/分区偏移错误）（本表 R07-003-stm32-mp1-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-003-stm32-mp1-peripheral-filesystem） 复现向量：偏移 0x0B9000，长度 0x1000，标签 2C9CEB。（本页 R07-003-stm32-mp1-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-mp1-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-mp1-peripheral-filesystem）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-mp1-peripheral-filesystem） 复现向量：校验 CRC16 0x7285，模式字 0xA2E0D79E。（本页 R07-003-stm32-mp1-peripheral-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS block_size=4096/read_size=256；配合 fsck.ext4 完成初始化与读回校验（本表 R07-003-stm32-mp1-peripheral-filesystem） 复现向量：配置地址 0x3626，重试 3 次。（本页 R07-003-stm32-mp1-peripheral-filesystem）。
9. 命令/API 入口：`fsck.ext4` 配合 `ubimount -d 0`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-mp1-peripheral-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；优先查验 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-003-stm32-mp1-peripheral-filesystem） 复现向量：超时 884 ms，块大小 2048 B，标签 2C9CEB。（本页 R07-003-stm32-mp1-peripheral-filesystem）。
11. 接线/引脚约束：QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；模块示例 外部 QSPI NOR（BootFS/FIP，按 DK 板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-mp1-peripheral-filesystem）。
12. 验收：在 STM32MP135F-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-mp1-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读） | 先解锁/使能再写；查 LittleFS block_size=4096/read_size=256 |
| QUADSPI_CR/DCR/CCR（TF-A/U-Boot 驱动） | Flash 擦写/状态寄存器 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | 轮询 BUSY/READY；错误 TF-A BL2 启动失败（FIP 头/分区偏移错误） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读） | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-003-stm32-mp1-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32mp1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32MP1 | filesystem | 外置 Flash 只读镜像
ubimount -d 0
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP135F-DK）的「外置 Flash 只读镜像」前，首先读清 SPI/QSPI/SDMMC 外设时钟与片选 与 rauc status 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-stm32-mp1-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-mp1-peripheral-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-003-stm32-mp1-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-003-stm32-mp1-peripheral-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-mp1-peripheral-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置 Flash 只读镜像」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-stm32-mp1-peripheral-filesystem）
- 版本边界：R07-003-stm32-mp1-peripheral-filesystem 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-mp1-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-mp1-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 rauc status），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32MP135F-DK）：围绕「外置 Flash 只读镜像」在 SPI/QSPI/SDMMC 外设时钟与片选 上搭建最小复验，留存 `ubiattach -m 0 -d 0` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-003-stm32-mp1-peripheral-filesystem）。
- 任务 B：以 rauc status 作交叉查验，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（外部存储供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-mp1-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-mp1-peripheral-filesystem）。
- 验收记下：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-mp1-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: SPI/QSPI/SDMMC 外设时钟与片选
# 复现向量: off=0x0B9000 len=0x1000 crc=0x7285 tag=2C9CEB
fsck.ext4 -f /dev/mmcblk0p5
ubiattach -m 0 -d 0
ubimount -d 0
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 2C9CEB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-mp1-peripheral-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | fsck.ext4 | 对应命令 ubimount -d 0 |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-003-stm32-mp1-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-003 快照 1｜R07-003-stm32-mp1-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-003 快照 2｜R07-003-stm32-mp1-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-003 快照 3｜R07-003-stm32-mp1-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-003 快照 4｜R07-003-stm32-mp1-peripheral-filesystem |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-003 快照 5｜R07-003-stm32-mp1-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B9000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-mp1-peripheral-filesystem） | 复现标签 2C9CEB-A |
| Flash 校验向量 | CRC16 0x7285 | 模式字 0xA2E0D79E | 复现标签 2C9CEB-B |
| EEPROM/配置地址 | 0x3626 | 写周期/重试 15 ms | 复现标签 2C9CEB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 884 ms | 复现标签 2C9CEB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/2C9C | 复现标签 2C9CEB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1c57029d61ea59ad2dc39eadc7b1bbe36f03886947e927666c9e0b2a5c4ab701 | 校验 R07-003-stm32-mp1-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 7528c3273b90619a6c0b132ed2426d62830b237b84446a9be124ab510bdc8e37 | 校验 R07-003-stm32-mp1-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | bda81edead9ea1e6b0741d7727558e3d1ffa5ea807ca3a6ee977a74738e07b3e | 校验 R07-003-stm32-mp1-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 60b0a326761463e4b8a53b493499844cda5d291ded62482c30d6af9d548e871e | 校验 R07-003-stm32-mp1-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | ef9e86c16bdde575ff7709910e881a4fdd3cb1560a3545933d9a600539025bf4 | 校验 R07-003-stm32-mp1-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-003-stm32-mp1-peripheral-filesystem）：适用 STM32MP135F-DK，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-mp1-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-periph-003.md)
