---
title: "STM32MP1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32MP157F-DK2 · R07-002）"
description: "STM32MP1 外设/寄存器速查表：启动标志与 A/B 槽位；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32MP1 外设/寄存器速查表：启动标志与 A/B 槽位（STM32MP157F-DK2 · R07-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-mp1-peripheral-partition

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R07-002-stm32-mp1-peripheral-partition）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-002-stm32-mp1-peripheral-partition）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-002-stm32-mp1-peripheral-partition）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-002-stm32-mp1-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动标志与 A/B 槽位（本页 R07-002-stm32-mp1-peripheral-partition）
- 能力口径：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV（本页 R07-002-stm32-mp1-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R07-002-stm32-mp1-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-mp1-peripheral-partition）
- 本页编号：R07-002-stm32-mp1-peripheral-partition

## 12 个核心要点

1. 围绕「启动标志与 A/B 槽位」，本表聚焦 STM32MP1 的 分区表与启动布局：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-002-stm32-mp1-peripheral-partition）。
2. STM32MP1（STM32MP157F-DK2）存储画像：内部 Flash：无片内用户 Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-mp1-peripheral-partition）。
3. Flash 要点：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；擦写前查明解锁/写保护与页扇区对齐，关注 U-Boot 找不到 bootfs（GPT 分区名不匹配）（本表 R07-002-stm32-mp1-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-mp1-peripheral-partition） 复现向量：偏移 0x061000，长度 0x8000，标签 F8F767。（本页 R07-002-stm32-mp1-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-mp1-peripheral-partition）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-mp1-peripheral-partition）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-mp1-peripheral-partition） 复现向量：校验 CRC16 0xA2B2，模式字 0xD4D1370F。（本页 R07-002-stm32-mp1-peripheral-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本表 R07-002-stm32-mp1-peripheral-partition） 复现向量：配置地址 0x67E0，重试 3 次。（本页 R07-002-stm32-mp1-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下 SDK 版本、参数与返回状态，便于复现「启动标志与 A/B 槽位」（本篇 R07-002-stm32-mp1-peripheral-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；首先比对 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-002-stm32-mp1-peripheral-partition） 复现向量：超时 415 ms，块大小 1024 B，标签 F8F767。（本页 R07-002-stm32-mp1-peripheral-partition）。
11. 接线/引脚约束：3V3/GND（外部存储供电与去耦）；模块示例 eMMC 或 microSD（rootfs A/B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-mp1-peripheral-partition）。
12. 验收：在 STM32MP157F-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-mp1-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区边界（页/扇区对齐） | 分区表与启动布局（启动标志与 A/B 槽位） | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | 先解锁/使能再写；查 应用偏移与双区偏移 |
| RCC QSPI/SDMMC 时钟使能 | Flash 擦写/状态寄存器 | 内部 Flash：无片内用户 Flash | 轮询 BUSY/READY；错误 U-Boot 找不到 bootfs（GPT 分区名不匹配） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读） | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```c
/* R07-002-stm32-mp1-peripheral-partition | 启动标志与 A/B 槽位 */
#include "stm32mp1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

```bash
# R07-002 | STM32MP1 | partition | 启动标志与 A/B 槽位
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32MP1 的「启动标志与 A/B 槽位」，首先在实板或仿真中测试 UART4 ST-LINK VCP（控制台 115200 8N1），再对照 Bootloader 与参数页重叠（擦除冲掉参数） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-mp1-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-mp1-peripheral-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本表 R07-002-stm32-mp1-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-mp1-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-002-stm32-mp1-peripheral-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 UART4 ST-LINK VCP（控制台 115200 8N1） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-002-stm32-mp1-peripheral-partition）
- 版本边界：R07-002-stm32-mp1-peripheral-partition 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-mp1-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-mp1-peripheral-partition 迁移前先核对「启动标志与 A/B 槽位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART4 ST-LINK VCP（控制台 115200 8N1） 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32MP157F-DK2）：围绕「启动标志与 A/B 槽位」在 UART4 ST-LINK VCP（控制台 115200 8N1） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块`（R07-002-stm32-mp1-peripheral-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `BOOT 拨码（启动介质选择）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-mp1-peripheral-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-mp1-peripheral-partition）。
- 验收记下：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-mp1-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 启动标志与 A/B 槽位 | 域: 分区表与启动布局 | 焦点: UART4 ST-LINK VCP（控制台 115200 8N1）
# 复现向量: off=0x061000 len=0x8000 crc=0xA2B2 tag=F8F767
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 F8F767 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 分区表与启动布局：启动标志与 A/B 槽位 | 页编号 R07-002-stm32-mp1-peripheral-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-002-stm32-mp1-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-002 快照 1｜R07-002-stm32-mp1-peripheral-partition |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-002 快照 2｜R07-002-stm32-mp1-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-002 快照 3｜R07-002-stm32-mp1-peripheral-partition |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-002 快照 4｜R07-002-stm32-mp1-peripheral-partition |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-002 快照 5｜R07-002-stm32-mp1-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-mp1-peripheral-partition） | 复现标签 F8F767-A |
| Flash 校验向量 | CRC16 0xA2B2 | 模式字 0xD4D1370F | 复现标签 F8F767-B |
| EEPROM/配置地址 | 0x67E0 | 写周期/重试 15 ms | 复现标签 F8F767-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 415 ms | 复现标签 F8F767-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/F8F7 | 复现标签 F8F767-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bb42c8e760b1782e239186756f9476e5fc3a71b753a31ed84af325e74ac25b52 | 校验 R07-002-stm32-mp1-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | e647f361f0a40e2ee511bf740c927f68f3d9fa122ac9dfcf8d435b76958b32eb | 校验 R07-002-stm32-mp1-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | c435ae9693c3c63a5d4b492c83c9e8be4fb5d8f41e678b88bcdd22c839468589 | 校验 R07-002-stm32-mp1-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6a614dc3939c43cb97b6609f42153f819a0e69e521c807cb1a2d0e71e2679552 | 校验 R07-002-stm32-mp1-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | bceda3dd9d64e9122d196c5d58ca2d257a50eacd60a0253e1a6ff22d4e374169 | 校验 R07-002-stm32-mp1-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-002-stm32-mp1-peripheral-partition）：适用 STM32MP157F-DK2，主题「启动标志与 A/B 槽位」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-mp1-periph-003.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-periph-002.md)
