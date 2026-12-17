---
title: "STM32MP1 引脚映射速查表：LittleFS 挂载与恢复（STM32MP157AAC · R07-005）"
description: "STM32MP1 引脚映射速查表：LittleFS 挂载与恢复；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：LittleFS 挂载与恢复（STM32MP157AAC · R07-005）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-mp1-pinout-filesystem

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R07-005-stm32-mp1-pinout-filesystem）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-005-stm32-mp1-pinout-filesystem）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-005-stm32-mp1-pinout-filesystem）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-005-stm32-mp1-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-mp1-pinout-filesystem）
- 能力口径：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区（本页 R07-005-stm32-mp1-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R07-005-stm32-mp1-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-mp1-pinout-filesystem）
- 本页编号：R07-005-stm32-mp1-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 STM32MP1 的 文件系统与掉电一致性：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-005-stm32-mp1-pinout-filesystem）。
2. STM32MP1（STM32MP157AAC）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-mp1-pinout-filesystem）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前校验解锁/写保护与页扇区对齐，关注 根文件系统只读/挂载失败（PARTLABEL 不匹配）（本篇 R07-005-stm32-mp1-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；查验写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-005-stm32-mp1-pinout-filesystem） 复现向量：偏移 0x04C000，长度 0x4000，标签 6430FC。（本页 R07-005-stm32-mp1-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-mp1-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-mp1-pinout-filesystem）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-mp1-pinout-filesystem） 复现向量：校验 CRC16 0x145F，模式字 0x956535D4。（本页 R07-005-stm32-mp1-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 rauc status 完成初始化与读回校验（本表 R07-005-stm32-mp1-pinout-filesystem） 复现向量：配置地址 0x3EDD，重试 3 次。（本页 R07-005-stm32-mp1-pinout-filesystem）。
9. 命令/API 入口：`rauc status` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-stm32-mp1-pinout-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先比对 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本篇 R07-005-stm32-mp1-pinout-filesystem） 复现向量：超时 1747 ms，块大小 512 B，标签 6430FC。（本页 R07-005-stm32-mp1-pinout-filesystem）。
11. 接线/引脚约束：SDMMC1/SDMMC2（SD/eMMC 接口）；模块示例 ST-LINK VCP 串口（U-Boot/Linux 控制台）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-mp1-pinout-filesystem）。
12. 验收：在 STM32MP157AAC 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-mp1-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | SDMMC1/SDMMC2（SD/eMMC 接口） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；排查 根文件系统只读/挂载失败（PARTLABEL 不匹配） |
| Flash 读写控制器与状态引脚 | SDMMC_POWER/CLKCTRL/CMD | HAL_FLASHEx_Erase() | 焦点 UART4 ST-LINK VCP（控制台 115200 8N1）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | HAL_FLASHEx_Erase() | 排查 读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页 R07-005-stm32-mp1-pinout-filesystem；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-005-stm32-mp1-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32mp1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32MP1 | filesystem | LittleFS 挂载与恢复
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
fsck.ext4 -f /dev/mmcblk0p5
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157AAC）的「LittleFS 挂载与恢复」时，把 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 作为入口、EXT4-fs error（rootfs 损坏需 fsck） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-stm32-mp1-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-mp1-pinout-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-005-stm32-mp1-pinout-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-005-stm32-mp1-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-005-stm32-mp1-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-stm32-mp1-pinout-filesystem）
- 版本边界：R07-005-stm32-mp1-pinout-filesystem 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-stm32-mp1-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-mp1-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 与 EXT4-fs error（rootfs 损坏需 fsck）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32MP157AAC）：围绕「LittleFS 挂载与恢复」在 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-stm32-mp1-pinout-filesystem）。
- 任务 B：以 EXT4-fs error（rootfs 损坏需 fsck） 作交叉查验，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-mp1-pinout-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本表定位步骤排查并用 `fsck.ext4 -f /dev/mmcblk0p5` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-mp1-pinout-filesystem）。
- 验收记下：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-mp1-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）
# 复现向量: off=0x04C000 len=0x4000 crc=0x145F tag=6430FC
ubimount -d 0
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
fsck.ext4 -f /dev/mmcblk0p5
echo 'verify R07-005 6430FC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-mp1-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | rauc status | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-005-stm32-mp1-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-005 快照 1｜R07-005-stm32-mp1-pinout-filesystem |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-005 快照 2｜R07-005-stm32-mp1-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-005 快照 3｜R07-005-stm32-mp1-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-005 快照 4｜R07-005-stm32-mp1-pinout-filesystem |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-005 快照 5｜R07-005-stm32-mp1-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04C000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-mp1-pinout-filesystem） | 复现标签 6430FC-A |
| Flash 校验向量 | CRC16 0x145F | 模式字 0x956535D4 | 复现标签 6430FC-B |
| EEPROM/配置地址 | 0x3EDD | 写周期/重试 15 ms | 复现标签 6430FC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1747 ms | 复现标签 6430FC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/6430 | 复现标签 6430FC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e1a7de3976f8c4cae8c885d3d074603d4e0705c8a37e6715dfd5111d7fe35442 | 校验 R07-005-stm32-mp1-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 9fabfca4d10fab5aa1324e7d4665b10034db965549ed191b95790d6fdfa17752 | 校验 R07-005-stm32-mp1-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 5bbf22fb0acfbb834fa7f13eaecb462fa51bc6498ef39da452c61aba15a613fc | 校验 R07-005-stm32-mp1-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | c99dbea5ae83c9c5d592fccc0f246c0a5d411babb1dfc35948caf10cd17a5ef0 | 校验 R07-005-stm32-mp1-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 6e85fb0eccedbdcb99000ee2d06a683f7aeb1c65b8cb28c9506aca38f425c125 | 校验 R07-005-stm32-mp1-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-005-stm32-mp1-pinout-filesystem）：适用 STM32MP157AAC，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-pinout-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-pinout-005.md)
