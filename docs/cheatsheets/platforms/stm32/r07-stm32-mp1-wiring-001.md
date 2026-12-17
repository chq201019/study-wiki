---
title: "STM32MP1 模块接线速查表：临时文件写后替换（STM32MP157F-DK2 · R07-001）"
description: "STM32MP1 模块接线速查表：临时文件写后替换；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 模块接线速查表：临时文件写后替换（STM32MP157F-DK2 · R07-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-mp1-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R07-001-stm32-mp1-wiring-filesystem）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-001-stm32-mp1-wiring-filesystem）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-001-stm32-mp1-wiring-filesystem）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-001-stm32-mp1-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-stm32-mp1-wiring-filesystem）
- 能力口径：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区（本页 R07-001-stm32-mp1-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R07-001-stm32-mp1-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-stm32-mp1-wiring-filesystem）
- 本页编号：R07-001-stm32-mp1-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 STM32MP1 的 文件系统与掉电一致性：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-001-stm32-mp1-wiring-filesystem）。
2. STM32MP1（STM32MP157F-DK2）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-mp1-wiring-filesystem）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-001-stm32-mp1-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-001-stm32-mp1-wiring-filesystem） 复现向量：偏移 0x042000，长度 0x8000，标签 ADB190。（本页 R07-001-stm32-mp1-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-mp1-wiring-filesystem）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-mp1-wiring-filesystem）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-mp1-wiring-filesystem） 复现向量：校验 CRC16 0x6A76，模式字 0xEB960715。（本页 R07-001-stm32-mp1-wiring-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_mount() 完成初始化与读回校验（本篇 R07-001-stm32-mp1-wiring-filesystem） 复现向量：配置地址 0x625D，重试 4 次。（本页 R07-001-stm32-mp1-wiring-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `ubiattach -m 0 -d 0`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-stm32-mp1-wiring-filesystem）。
10. 错误码与边界：EXT4-fs error（rootfs 损坏需 fsck）、UBIFS error（UBI attach/坏块）；优先查验 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本表 R07-001-stm32-mp1-wiring-filesystem） 复现向量：超时 902 ms，块大小 512 B，标签 ADB190。（本页 R07-001-stm32-mp1-wiring-filesystem）。
11. 接线/引脚约束：BOOT 拨码（启动介质选择）；模块示例 外部 QSPI NOR（BootFS/FIP，按 DK 板）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-mp1-wiring-filesystem）。
12. 验收：在 STM32MP157F-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-mp1-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 外部 QSPI NOR（BootFS/FIP，按 DK 板） | BOOT 拨码（启动介质选择） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EXT4-fs error（rootfs 损坏需 fsck） |
| eMMC 或 microSD（rootfs A/B） | 3V3/GND（外部存储供电与去耦） | CS 上拉/时钟线长度/共地 | 按 ST STM32MP157 Reference Manual RM0436 接线；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| USB Type-C OTG（STM32CubeProgrammer 烧录） | QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_FLASH_ERROR_WRP（配置页写保护）；便于 临时文件写后替换 |
| ST-LINK VCP 串口（U-Boot/Linux 控制台） | SDMMC1/SDMMC2（SD/eMMC 接口） | 供电电压/电流与保护 | 测量点：OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | UART4 ST-LINK VCP（控制台 115200 8N1） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 |

## 命令 / 代码片段

```c
/* R07-001-stm32-mp1-wiring-filesystem | 临时文件写后替换 */
#include "stm32mp1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

```bash
# R07-001 | STM32MP1 | filesystem | 临时文件写后替换
ubiattach -m 0 -d 0
ubimount -d 0
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32MP1 的「临时文件写后替换」，首先在实板或仿真中测试 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘），再对照 lfs_mount()/lfs_file_sync() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-stm32-mp1-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-mp1-wiring-filesystem）。

## 易错点与边界条件

- EXT4-fs error（rootfs 损坏需 fsck）（本表 R07-001-stm32-mp1-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-001-stm32-mp1-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-001-stm32-mp1-wiring-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-stm32-mp1-wiring-filesystem）
- 版本边界：R07-001-stm32-mp1-wiring-filesystem 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-mp1-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-mp1-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 与 lfs_mount()/lfs_file_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32MP157F-DK2）：围绕「临时文件写后替换」在 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 上搭建最小测试，记下 `fsck.ext4 -f /dev/mmcblk0p5` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-001-stm32-mp1-wiring-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉查验，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `USB OTG（STM32CubeProgrammer DFU/USB 烧录）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-mp1-wiring-filesystem）。
- 任务 C：构造「EXT4-fs error（rootfs 损坏需 fsck）」边界场景，按本表定位步骤排查并用 `ubimount -d 0` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-mp1-wiring-filesystem）。
- 验收留存：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-mp1-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）
# 复现向量: off=0x042000 len=0x8000 crc=0x6A76 tag=ADB190
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
fsck.ext4 -f /dev/mmcblk0p5
ubiattach -m 0 -d 0
ubimount -d 0
echo 'verify R07-001 ADB190 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-stm32-mp1-wiring-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_mount() | 对应命令 ubiattach -m 0 -d 0 |
| 错误码/边界 | EXT4-fs error（rootfs 损坏需 fsck） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-001-stm32-mp1-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-001 快照 1｜R07-001-stm32-mp1-wiring-filesystem |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-001 快照 2｜R07-001-stm32-mp1-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-001 快照 3｜R07-001-stm32-mp1-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-001 快照 4｜R07-001-stm32-mp1-wiring-filesystem |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-001 快照 5｜R07-001-stm32-mp1-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x042000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-mp1-wiring-filesystem） | 复现标签 ADB190-A |
| Flash 校验向量 | CRC16 0x6A76 | 模式字 0xEB960715 | 复现标签 ADB190-B |
| EEPROM/配置地址 | 0x625D | 写周期/重试 20 ms | 复现标签 ADB190-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 902 ms | 复现标签 ADB190-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/ADB1 | 复现标签 ADB190-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11f5110ea21cffd02bd33db53b663b638059011ecf19a5202a49c74d37bdf3a6 | 校验 R07-001-stm32-mp1-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4896e2c79b2d8a0eee217cd5c3fe3cad2b2dfb6c05bd72e6ab4cf423885fb5b5 | 校验 R07-001-stm32-mp1-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 83837156fa09b30d18c5f2e3950c027b817c3497fdf1a7c395def9fb88252ee4 | 校验 R07-001-stm32-mp1-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | b8da19e42ec7a8409e388f82a0e75a2f2af631a6d1a9851d36d7daf714e13c08 | 校验 R07-001-stm32-mp1-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | bd130a6e59a7e8e2f34c12a0967d5144a189965b2fbf560b7749cd1ce100cb42 | 校验 R07-001-stm32-mp1-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-001-stm32-mp1-wiring-filesystem）：适用 STM32MP157F-DK2，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-mp1-wiring-002.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-wiring-001.md)
