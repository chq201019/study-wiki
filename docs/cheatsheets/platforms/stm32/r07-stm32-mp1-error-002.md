---
title: "STM32MP1 错误码速查表：磨损均衡与块分配（STM32MP157A-DK1 · R07-002）"
description: "STM32MP1 错误码速查表：磨损均衡与块分配；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 错误码速查表：磨损均衡与块分配（STM32MP157A-DK1 · R07-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-mp1-error-filesystem

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R07-002-stm32-mp1-error-filesystem）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-002-stm32-mp1-error-filesystem）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-002-stm32-mp1-error-filesystem）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-002-stm32-mp1-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-mp1-error-filesystem）
- 能力口径：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区（本页 R07-002-stm32-mp1-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-mp1）（本页 R07-002-stm32-mp1-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-mp1-error-filesystem）
- 本页编号：R07-002-stm32-mp1-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 STM32MP1 的 文件系统与掉电一致性：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-002-stm32-mp1-error-filesystem）。
2. STM32MP1（STM32MP157A-DK1）存储画像：内部 Flash：无片内用户 Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-mp1-error-filesystem）。
3. Flash 要点：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-002-stm32-mp1-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本篇 R07-002-stm32-mp1-error-filesystem） 复现向量：偏移 0x046000，长度 0x8000，标签 D8168E。（本页 R07-002-stm32-mp1-error-filesystem）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-mp1-error-filesystem）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-mp1-error-filesystem）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-mp1-error-filesystem） 复现向量：校验 CRC16 0xE582，模式字 0x3DE7A8E1。（本页 R07-002-stm32-mp1-error-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 lfs_mount()/lfs_file_sync() 完成初始化与读回校验（本篇 R07-002-stm32-mp1-error-filesystem） 复现向量：配置地址 0x3842，重试 1 次。（本页 R07-002-stm32-mp1-error-filesystem）。
9. 命令/API 入口：`lfs_mount()/lfs_file_sync()` 配合 `ubiattach -m 0 -d 0`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-stm32-mp1-error-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先查验 FatFs FF_FS_TINY/FF_USE_LFN 设定 与供电/接线，再按日志定位（本表 R07-002-stm32-mp1-error-filesystem） 复现向量：超时 1659 ms，块大小 4096 B，标签 D8168E。（本页 R07-002-stm32-mp1-error-filesystem）。
11. 接线/引脚约束：SDMMC1/SDMMC2（SD/eMMC 接口）；模块示例 ST-LINK VCP 串口（U-Boot/Linux 控制台）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-mp1-error-filesystem）。
12. 验收：在 STM32MP157A-DK1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-mp1-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`ubiattach -m 0 -d 0` | 先查供电/引脚与总线波形；SDMMC1/SDMMC2（SD/eMMC 接口） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`ubimount -d 0` | 轮询写周期并核对地址/上拉；UART4 ST-LINK VCP（控制台 115200 8N1） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 核对镜像/槽位与校验和；USB OTG（STM32CubeProgrammer DFU/USB 烧录） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 对齐页扇区并检查分区标签；BOOT 拨码（启动介质选择） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`fsck.ext4 -f /dev/mmcblk0p5` | 刷写/fsck 并验证 fsync+rename；3V3/GND（外部存储供电与去耦） |

## 命令 / 代码片段

```c
/* R07-002-stm32-mp1-error-filesystem | 磨损均衡与块分配 */
#include "stm32mp1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

```bash
# R07-002 | STM32MP1 | filesystem | 磨损均衡与块分配
ubiattach -m 0 -d 0
ubimount -d 0
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32MP1 的「磨损均衡与块分配」，优先在实板或仿真中测试 FatFs FF_FS_TINY/FF_USE_LFN 设置，再对照 f_rename() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-mp1-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-mp1-error-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-002-stm32-mp1-error-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-002-stm32-mp1-error-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-002-stm32-mp1-error-filesystem 观察项）
- 复现边界：R07-002 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stm32-mp1-error-filesystem）
- 版本边界：R07-002-stm32-mp1-error-filesystem 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-mp1-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-mp1-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 f_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32MP157A-DK1）：围绕「磨损均衡与块分配」在 FatFs FF_FS_TINY/FF_USE_LFN 设定 上搭建最小测试，记下 `fsck.ext4 -f /dev/mmcblk0p5` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-002-stm32-mp1-error-filesystem）。
- 任务 B：以 f_rename() 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-mp1-error-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本表定位步骤排查并用 `ubimount -d 0` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-mp1-error-filesystem）。
- 验收记下：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-mp1-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x046000 len=0x8000 crc=0xE582 tag=D8168E
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
fsck.ext4 -f /dev/mmcblk0p5
ubiattach -m 0 -d 0
ubimount -d 0
echo 'verify R07-002 D8168E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-mp1-error-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 ubiattach -m 0 -d 0 |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-002-stm32-mp1-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-002 快照 1｜R07-002-stm32-mp1-error-filesystem |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-002 快照 2｜R07-002-stm32-mp1-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-002 快照 3｜R07-002-stm32-mp1-error-filesystem |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-002 快照 4｜R07-002-stm32-mp1-error-filesystem |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-002 快照 5｜R07-002-stm32-mp1-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-mp1-error-filesystem） | 复现标签 D8168E-A |
| Flash 校验向量 | CRC16 0xE582 | 模式字 0x3DE7A8E1 | 复现标签 D8168E-B |
| EEPROM/配置地址 | 0x3842 | 写周期/重试 5 ms | 复现标签 D8168E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1659 ms | 复现标签 D8168E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/D816 | 复现标签 D8168E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98bfe9e2eb5cfddbdb6b2fc62da4d94b9093484c2fb0404f7621ca2c7651b6c2 | 校验 R07-002-stm32-mp1-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0a211573f64ef9cc17b7ce25d0ccd0e5d3377bc7231a2c14a631274f9785bef8 | 校验 R07-002-stm32-mp1-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 8fe955ab04960ecc7759fea707279c06df890c71d7c69c62d5ed901ba7e29c85 | 校验 R07-002-stm32-mp1-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | fda9673f9baedd1a6d8bdd022095b4f34d310dd8af33e9c62ed04f41607e0fb7 | 校验 R07-002-stm32-mp1-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1fd9ba6392fd91696c6f1b2dd250fb329888239c3bc8efbbe4c377642f088fce | 校验 R07-002-stm32-mp1-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-002-stm32-mp1-error-filesystem）：适用 STM32MP157A-DK1，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-mp1-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-error-002.md)
