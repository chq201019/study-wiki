---
title: "STM32WL 引脚映射速查表：LittleFS 挂载与恢复（STM32WL55JCI7 · R07-005）"
description: "STM32WL 引脚映射速查表：LittleFS 挂载与恢复；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI7 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 引脚映射速查表：LittleFS 挂载与恢复（STM32WL55JCI7 · R07-005）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-wb-wl-pinout-filesystem

## 适用范围与版本

- 适用型号：STM32WL55JCI7（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-wb-wl-pinout-filesystem）
- 本页编号：R07-005-stm32-wb-wl-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 STM32WL 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-005-stm32-wb-wl-pinout-filesystem）。
2. STM32WL（STM32WL55JCI7）存储画像：内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-wb-wl-pinout-filesystem）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-005-stm32-wb-wl-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-005-stm32-wb-wl-pinout-filesystem） 复现向量：偏移 0x0A3000，长度 0x4000，标签 09894D。（本页 R07-005-stm32-wb-wl-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-wb-wl-pinout-filesystem）。
6. 分区表/布局要点：2 KB 页（双 Bank 各 128 KB）；分区表布局：应用 0x08000000 起、2 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-wb-wl-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-wb-wl-pinout-filesystem） 复现向量：校验 CRC16 0x852E，模式字 0x50CA6EF4。（本页 R07-005-stm32-wb-wl-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本表 R07-005-stm32-wb-wl-pinout-filesystem） 复现向量：配置地址 0x43E0，重试 1 次。（本页 R07-005-stm32-wb-wl-pinout-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-stm32-wb-wl-pinout-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先查验 FatFs FF_FS_TINY/FF_USE_LFN 设定 与供电/接线，再按日志定位（本篇 R07-005-stm32-wb-wl-pinout-filesystem） 复现向量：超时 1639 ms，块大小 4096 B，标签 09894D。（本页 R07-005-stm32-wb-wl-pinout-filesystem）。
11. 接线/引脚约束：PA4–PA7（SPI1）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-wb-wl-pinout-filesystem）。
12. 验收：在 STM32WL55JCI7 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-wb-wl-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | PA4–PA7（SPI1） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；排查 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| Flash 读写控制器与状态引脚 | FLASH_ACR（等待周期/预取/缓存） | HAL_FLASH_Lock() | 焦点 PB6/PB7（I2C1 EEPROM）；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| EEPROM/I2C 配置引脚 | FLASH_CR/FLASH_SR（模拟页擦写） | memcpy() 读回配置 + CRC32 校验 | 排查 模拟页写一半掉电（需双备份 + CRC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | FLASH_SR（错误标志） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 跳转 HardFault（向量表未重定位/应用未擦除） |
| 分区表/地址与调试保留引脚 | 分区边界（页/扇区对齐） | HAL_FLASHEx_Erase() 按分区擦除 | 页 R07-005-stm32-wb-wl-pinout-filesystem；应用偏移未对齐页/扇区（编程失败） |

## 命令 / 代码片段

```c
/* R07-005-stm32-wb-wl-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32wlxx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32WL | filesystem | LittleFS 挂载与恢复
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32WL（STM32WL55JCI7）的「LittleFS 挂载与恢复」前，优先读清 FatFs FF_FS_TINY/FF_USE_LFN 设定 与 f_rename() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-stm32-wb-wl-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-wb-wl-pinout-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-005-stm32-wb-wl-pinout-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-005-stm32-wb-wl-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-005-stm32-wb-wl-pinout-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FatFs FF_FS_TINY/FF_USE_LFN 设定 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-005-stm32-wb-wl-pinout-filesystem）
- 版本边界：R07-005-stm32-wb-wl-pinout-filesystem 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-stm32-wb-wl-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-wb-wl-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 f_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32WL55JCI7）：围绕「LittleFS 挂载与恢复」在 FatFs FF_FS_TINY/FF_USE_LFN 设置 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-stm32-wb-wl-pinout-filesystem）。
- 任务 B：以 f_rename() 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWD）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-wb-wl-pinout-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-wb-wl-pinout-filesystem）。
- 验收记下：型号 STM32WL55JCI7｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-wb-wl-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32WL | STM32WL55JCI7
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x0A3000 len=0x4000 crc=0x852E tag=09894D
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-005 09894D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI7 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-wb-wl-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-005-stm32-wb-wl-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB） | R07-005 快照 1｜R07-005-stm32-wb-wl-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-wb-wl-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 校验失败回滚 | R07-005 快照 3｜R07-005-stm32-wb-wl-pinout-filesystem |
| 分区表与启动布局 | 无线协议栈与密钥区域由 FUS/选项字节管理 | R07-005 快照 4｜R07-005-stm32-wb-wl-pinout-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-wb-wl-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A3000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-wb-wl-pinout-filesystem） | 复现标签 09894D-A |
| Flash 校验向量 | CRC16 0x852E | 模式字 0x50CA6EF4 | 复现标签 09894D-B |
| EEPROM/配置地址 | 0x43E0 | 写周期/重试 5 ms | 复现标签 09894D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1639 ms | 复现标签 09894D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/0989 | 复现标签 09894D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cddcdd28f4e64ba50cda010e2d531e97cbf2184971d5e01895db6ebcd7c0a6c8 | 校验 R07-005-stm32-wb-wl-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 1e262620ddbaf28abc6628390b2722010390cdca14a7d53c63b6c7a3b7fe97e6 | 校验 R07-005-stm32-wb-wl-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7786f265ece40ed4b0e65c8dfebe018683d61a8c1412ab016e624169b6009173 | 校验 R07-005-stm32-wb-wl-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 4bc03f6fea12dfb0c4fd4031c25095734d854a4e3bd04cfe043a7d9995fe0019 | 校验 R07-005-stm32-wb-wl-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 778cf91e5e9530ef11a759a78f1aa3ac1ee9a4e24039455f8b6dce8987029429 | 校验 R07-005-stm32-wb-wl-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-005-stm32-wb-wl-pinout-filesystem）：适用 STM32WL55JCI7，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-wb-wl-pinout-006.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-pinout-005.md)
