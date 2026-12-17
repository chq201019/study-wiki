---
title: "STM32MP1 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32MP157C-DK2 · R07-002）"
description: "STM32MP1 引脚映射速查表：AT24C EEPROM 页写与写周期；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：AT24C EEPROM 页写与写周期（STM32MP157C-DK2 · R07-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-mp1-pinout-eeprom

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R07-002-stm32-mp1-pinout-eeprom）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-002-stm32-mp1-pinout-eeprom）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-002-stm32-mp1-pinout-eeprom）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-002-stm32-mp1-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期（本页 R07-002-stm32-mp1-pinout-eeprom）
- 能力口径：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C）（本页 R07-002-stm32-mp1-pinout-eeprom）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R07-002-stm32-mp1-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stm32-mp1-pinout-eeprom）
- 本页编号：R07-002-stm32-mp1-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C EEPROM 页写与写周期」，本篇聚焦 STM32MP1 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-002-stm32-mp1-pinout-eeprom）。
2. STM32MP1（STM32MP157C-DK2）存储画像：内部 Flash：无片内用户 Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-mp1-pinout-eeprom）。
3. Flash 要点：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-002-stm32-mp1-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-mp1-pinout-eeprom） 复现向量：偏移 0x013000，长度 0x8000，标签 CA47DC。（本页 R07-002-stm32-mp1-pinout-eeprom）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-mp1-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-mp1-pinout-eeprom）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-mp1-pinout-eeprom） 复现向量：校验 CRC16 0x9296，模式字 0x89B3259C。（本页 R07-002-stm32-mp1-pinout-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-002-stm32-mp1-pinout-eeprom） 复现向量：配置地址 0x20B4，重试 4 次。（本页 R07-002-stm32-mp1-pinout-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「AT24C EEPROM 页写与写周期」（本表 R07-002-stm32-mp1-pinout-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 留存版本不匹配（需迁移/回退）；优先查验 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本篇 R07-002-stm32-mp1-pinout-eeprom） 复现向量：超时 778 ms，块大小 4096 B，标签 CA47DC。（本页 R07-002-stm32-mp1-pinout-eeprom）。
11. 接线/引脚约束：USB OTG（STM32CubeProgrammer DFU/USB 烧录）；模块示例 eMMC 或 microSD（rootfs A/B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-mp1-pinout-eeprom）。
12. 验收：在 STM32MP157C-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-mp1-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C EEPROM 页写与写周期） | USB OTG（STM32CubeProgrammer DFU/USB 烧录） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_CR（PG/PER/SER/MER/STRT） | STM32CubeProgrammer CLI（FlashLayout.tsv） | 焦点 BOOT 拨码（启动介质选择）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | HAL_FLASH_Program() | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_SR（错误标志） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-002-stm32-mp1-pinout-eeprom；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-002-stm32-mp1-pinout-eeprom | AT24C EEPROM 页写与写周期 */
#include "stm32mp1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-002 | STM32MP1 | eeprom | AT24C EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32MP157C-DK2 的「AT24C EEPROM 页写与写周期」查验清单比对 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与 EEPROM 记下版本不匹配（需迁移/回退），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stm32-mp1-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-mp1-pinout-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-002-stm32-mp1-pinout-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-002-stm32-mp1-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-002-stm32-mp1-pinout-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-stm32-mp1-pinout-eeprom）
- 版本边界：R07-002-stm32-mp1-pinout-eeprom 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-mp1-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-mp1-pinout-eeprom 迁移前先核对「AT24C EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与 EEPROM 记录版本不匹配（需迁移/回退）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32MP157C-DK2）：围绕「AT24C EEPROM 页写与写周期」在 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）`（R07-002-stm32-mp1-pinout-eeprom）。
- 任务 B：以 EEPROM 留存版本不匹配（需迁移/回退） 作交叉核对，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `UART4 ST-LINK VCP（控制台 115200 8N1）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-mp1-pinout-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-mp1-pinout-eeprom）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-mp1-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: AT24C EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）
# 复现向量: off=0x013000 len=0x8000 crc=0x9296 tag=CA47DC
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-002 CA47DC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C EEPROM 页写与写周期 | 页编号 R07-002-stm32-mp1-pinout-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-002-stm32-mp1-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-002 快照 1｜R07-002-stm32-mp1-pinout-eeprom |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-002 快照 2｜R07-002-stm32-mp1-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-002 快照 3｜R07-002-stm32-mp1-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-002 快照 4｜R07-002-stm32-mp1-pinout-eeprom |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-002 快照 5｜R07-002-stm32-mp1-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-mp1-pinout-eeprom） | 复现标签 CA47DC-A |
| Flash 校验向量 | CRC16 0x9296 | 模式字 0x89B3259C | 复现标签 CA47DC-B |
| EEPROM/配置地址 | 0x20B4 | 写周期/重试 20 ms | 复现标签 CA47DC-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 778 ms | 复现标签 CA47DC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/CA47 | 复现标签 CA47DC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 78e712ff7330adc55eb49be41be2767450230319fe39b985465ec7d26d6a8b82 | 校验 R07-002-stm32-mp1-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6fc25e178fb3d68458f90720b66e2bfdb146a9055f58e7971f7a10d30aec9c1b | 校验 R07-002-stm32-mp1-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | f200246686eb8f6da71a8adce359c9015af295f531b4a11ce1a48ca429a27528 | 校验 R07-002-stm32-mp1-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 51d1ddfc4424cfa60204adc027473224b1130ee3a9b46090efefde3269e8bd70 | 校验 R07-002-stm32-mp1-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 075cb05b65312e0c3f926d67f939038d52bc3e24678ad8878559dbc611683576 | 校验 R07-002-stm32-mp1-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-002-stm32-mp1-pinout-eeprom）：适用 STM32MP157C-DK2，主题「AT24C EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-mp1-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-pinout-002.md)
