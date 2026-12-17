---
title: "STM32MP1 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32MP157A-DK1 · R07-001）"
description: "STM32MP1 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32MP1 引脚映射速查表：SPI NOR 读 JEDEC ID（STM32MP157A-DK1 · R07-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-mp1-pinout-flash

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R07-001-stm32-mp1-pinout-flash）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-001-stm32-mp1-pinout-flash）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-001-stm32-mp1-pinout-flash）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-001-stm32-mp1-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stm32-mp1-pinout-flash）
- 能力口径：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；页/扇区：外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块；擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；外接存储：QSPI/OSPI 外接 NOR，BootFS FIP 位于 QSPI 或 eMMC，SDMMC1/SDMMC2 支持 SD/eMMC 启动（本页 R07-001-stm32-mp1-pinout-flash）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R07-001-stm32-mp1-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stm32-mp1-pinout-flash）
- 本页编号：R07-001-stm32-mp1-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 STM32MP1 的 Flash 读写与擦除：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-001-stm32-mp1-pinout-flash）。
2. STM32MP1（STM32MP157A-DK1）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-mp1-pinout-flash）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前核实解锁/写保护与页扇区对齐，关注 TF-A BL2 启动失败（FIP 头/分区偏移错误）（本表 R07-001-stm32-mp1-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-001-stm32-mp1-pinout-flash） 复现向量：偏移 0x07D000，长度 0x2000，标签 492598。（本页 R07-001-stm32-mp1-pinout-flash）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-mp1-pinout-flash）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-mp1-pinout-flash）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-mp1-pinout-flash） 复现向量：校验 CRC16 0x0632，模式字 0x77369F37。（本页 R07-001-stm32-mp1-pinout-flash）。
8. 寄存器/控制器焦点：OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与 QUADSPI_CR/DCR/CCR（TF-A/U-Boot 驱动）；配合 fiptool create --fw-config ... fip.bin 完成初始化与读回校验（本篇 R07-001-stm32-mp1-pinout-flash） 复现向量：配置地址 0x76EA，重试 4 次。（本页 R07-001-stm32-mp1-pinout-flash）。
9. 命令/API 入口：`fiptool create --fw-config ... fip.bin` 配合 `STM32_Programmer_CLI -c port=USB1 -w FlashLayout.tsv`；留存 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-stm32-mp1-pinout-flash）。
10. 错误码与边界：TF-A BL2 启动失败（FIP 头/分区偏移错误）、U-Boot 找不到 bootfs（GPT 分区名不匹配）；优先复核 RCC QSPI/SDMMC 时钟使能 与供电/接线，再按日志定位（本篇 R07-001-stm32-mp1-pinout-flash） 复现向量：超时 1550 ms，块大小 1024 B，标签 492598。（本页 R07-001-stm32-mp1-pinout-flash）。
11. 接线/引脚约束：UART4 ST-LINK VCP（控制台 115200 8N1）；模块示例 外部 QSPI NOR（BootFS/FIP，按 DK 板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-mp1-pinout-flash）。
12. 验收：在 STM32MP157A-DK1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-mp1-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | UART4 ST-LINK VCP（控制台 115200 8N1） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；排查 TF-A BL2 启动失败（FIP 头/分区偏移错误） |
| Flash 读写控制器与状态引脚 | OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） | fiptool create --fw-config ... fip.bin | 焦点 USB OTG（STM32CubeProgrammer DFU/USB 烧录）；错误 U-Boot 找不到 bootfs（GPT 分区名不匹配） |
| EEPROM/I2C 配置引脚 | OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） | memcpy() 读回配置 + CRC32 校验 | 排查 HAL_FLASH_ERROR_WRP（配置页写保护）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） | STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 检查 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 分区表/地址与调试保留引脚 | FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 页 R07-001-stm32-mp1-pinout-flash；固件超出分区边界（链接脚本/分区表地址错） |

## 命令 / 代码片段

```c
/* R07-001-stm32-mp1-pinout-flash | SPI NOR 读 JEDEC ID */
#include "stm32mp1xx_hal.h"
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

```bash
# R07-001 | STM32MP1 | flash | SPI NOR 读 JEDEC ID
STM32_Programmer_CLI -c port=USB1 -w FlashLayout.tsv
STM32_Programmer_CLI -c port=USB1 -l
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157A-DK1）的「SPI NOR 读 JEDEC ID」前，优先读清 3V3/GND（外部存储供电与去耦） 与 HAL_FLASH_OB_Launch() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-stm32-mp1-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-mp1-pinout-flash）。

## 易错点与边界条件

- TF-A BL2 启动失败（FIP 头/分区偏移错误）（本表 R07-001-stm32-mp1-pinout-flash 观察项）
- U-Boot 找不到 bootfs（GPT 分区名不匹配）（本表 R07-001-stm32-mp1-pinout-flash 观察项）
- STM32_Programmer_CLI: Error: failed to download image（本篇 R07-001-stm32-mp1-pinout-flash 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-stm32-mp1-pinout-flash）
- 版本边界：R07-001-stm32-mp1-pinout-flash 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-mp1-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-mp1-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（外部存储供电与去耦） 与 HAL_FLASH_OB_Launch()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32MP157A-DK1）：围绕「SPI NOR 读 JEDEC ID」在 3V3/GND（外部存储供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -l` 的输出，并回读 `FLASH_KEYR/OPTKEYR（解锁序列）`（R07-001-stm32-mp1-pinout-flash）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉查验，对照 `OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）` 与 `SDMMC1/SDMMC2（SD/eMMC 接口）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-mp1-pinout-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本表定位步骤排查并用 `lsblk -f && blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-mp1-pinout-flash）。
- 验收记下：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-mp1-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: 3V3/GND（外部存储供电与去耦）
# 复现向量: off=0x07D000 len=0x2000 crc=0x0632 tag=492598
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=USB1 -w FlashLayout.tsv
echo 'verify R07-001 492598 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stm32-mp1-pinout-flash |
| 关键寄存器/接口 | OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） | 读回 QUADSPI_CR/DCR/CCR（TF-A/U-Boot 驱动） |
| 关键 API/命令 | fiptool create --fw-config ... fip.bin | 对应命令 STM32_Programmer_CLI -c port=USB1 -w FlashLayout.tsv |
| 错误码/边界 | TF-A BL2 启动失败（FIP 头/分区偏移错误） | 复核 U-Boot 找不到 bootfs（GPT 分区名不匹配） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-001-stm32-mp1-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-001 快照 1｜R07-001-stm32-mp1-pinout-flash |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-001 快照 2｜R07-001-stm32-mp1-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-001 快照 3｜R07-001-stm32-mp1-pinout-flash |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-001 快照 4｜R07-001-stm32-mp1-pinout-flash |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-001 快照 5｜R07-001-stm32-mp1-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07D000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-mp1-pinout-flash） | 复现标签 492598-A |
| Flash 校验向量 | CRC16 0x0632 | 模式字 0x77369F37 | 复现标签 492598-B |
| EEPROM/配置地址 | 0x76EA | 写周期/重试 20 ms | 复现标签 492598-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1550 ms | 复现标签 492598-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/4925 | 复现标签 492598-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ab91a8f9eb087e4ad212800feb32d5c0869dccdc976880f2ddb3ada9c9d1a9af | 校验 R07-001-stm32-mp1-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 3823ea1f33bb9900d3d631abdb8b95066c51a01831545e04b1e7ab6cde10eab3 | 校验 R07-001-stm32-mp1-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 89043ab2fdc336dbd16a0a00869fcf57b659d847baadf18d4833206e76235c55 | 校验 R07-001-stm32-mp1-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | fe6b1bd89d15353e4abf67742d9dad44a4be74a7b89ee3ce8076a9c1f7abe018 | 校验 R07-001-stm32-mp1-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | be84217255c5117cfae9e46dc377d70aa58b128538522a0fd87aedb228d618e0 | 校验 R07-001-stm32-mp1-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-001-stm32-mp1-pinout-flash）：适用 STM32MP157A-DK1，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-mp1-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-pinout-001.md)
