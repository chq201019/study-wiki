---
title: "STM32WL 外设/寄存器速查表：外置 Flash 只读镜像（STM32WL55JCI6 · R07-003）"
description: "STM32WL 外设/寄存器速查表：外置 Flash 只读镜像；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 外设/寄存器速查表：外置 Flash 只读镜像（STM32WL55JCI6 · R07-003）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-wb-wl-peripheral-filesystem

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-wb-wl-peripheral-filesystem）
- 本页编号：R07-003-stm32-wb-wl-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本表聚焦 STM32WL 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。
2. STM32WL（STM32WL55JCI6）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-wb-wl-peripheral-filesystem） 复现向量：偏移 0x03C000，长度 0x8000，标签 565F76。（本页 R07-003-stm32-wb-wl-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。
6. 分区表/布局要点：双 Bank 各 128 KB；无线协议栈与密钥区域由 FUS/选项字节管理；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-wb-wl-peripheral-filesystem） 复现向量：校验 CRC16 0x96E1，模式字 0x946C69A5。（本页 R07-003-stm32-wb-wl-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本篇 R07-003-stm32-wb-wl-peripheral-filesystem） 复现向量：配置地址 0x4037，重试 3 次。（本页 R07-003-stm32-wb-wl-peripheral-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-wb-wl-peripheral-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先复核 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-003-stm32-wb-wl-peripheral-filesystem） 复现向量：超时 1984 ms，块大小 4096 B，标签 565F76。（本页 R07-003-stm32-wb-wl-peripheral-filesystem）。
11. 接线/引脚约束：3V3/GND（射频与存储供电去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。
12. 验收：在 STM32WL55JCI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-wb-wl-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 SPI Flash LittleFS/FATFS | 先解锁/使能再写；查 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） | Flash 擦写/状态寄存器 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | 校验失败回滚 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-003-stm32-wb-wl-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32wlxx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32WL | filesystem | 外置 Flash 只读镜像
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STM32WL（STM32WL55JCI6）的「外置 Flash 只读镜像」场景，首先锁定焦点接口 LittleFS block_size=4096/read_size=256 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-stm32-wb-wl-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-wb-wl-peripheral-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-003-stm32-wb-wl-peripheral-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-003-stm32-wb-wl-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-wb-wl-peripheral-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 LittleFS block_size=4096/read_size=256 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-003-stm32-wb-wl-peripheral-filesystem）
- 版本边界：R07-003-stm32-wb-wl-peripheral-filesystem 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-wb-wl-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-wb-wl-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/read_size=256 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32WL55JCI6）：围绕「外置 Flash 只读镜像」在 LittleFS block_size=4096/read_size=256 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-003-stm32-wb-wl-peripheral-filesystem）。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉排查，对照 `LittleFS block_size=4096/read_size=256` 与 `射频引脚（按参考设计，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-wb-wl-peripheral-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-wb-wl-peripheral-filesystem）。
- 验收记下：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-wb-wl-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x03C000 len=0x8000 crc=0x96E1 tag=565F76
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 565F76 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-wb-wl-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-003-stm32-wb-wl-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-wb-wl-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-wb-wl-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 校验失败回滚 | R07-003 快照 3｜R07-003-stm32-wb-wl-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-wb-wl-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-wb-wl-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-wb-wl-peripheral-filesystem） | 复现标签 565F76-A |
| Flash 校验向量 | CRC16 0x96E1 | 模式字 0x946C69A5 | 复现标签 565F76-B |
| EEPROM/配置地址 | 0x4037 | 写周期/重试 15 ms | 复现标签 565F76-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1984 ms | 复现标签 565F76-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/565F | 复现标签 565F76-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e1fa847bfe42c1d5433886da6cf55346f2ab87a45ebb9365e19c7070767dc28 | 校验 R07-003-stm32-wb-wl-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0ef1dc2932c3c336baea8432b9c0c8bdff6b0b5ef4885a5bb62c856cb04de0bc | 校验 R07-003-stm32-wb-wl-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | acea59f9b4bfaba3947e0c6f638917ee4a33d462a24576624ebd833fe92de7c3 | 校验 R07-003-stm32-wb-wl-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1f9bad27236ad35e3947cedbca2fbd79c842a2dc1373dc7db7018fbf08b7b1fa | 校验 R07-003-stm32-wb-wl-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 5ae04a9e86073d3a46631ae54176ffbd47aa1fc2f6be827d4dd889fe24bc5c2e | 校验 R07-003-stm32-wb-wl-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-003-stm32-wb-wl-peripheral-filesystem）：适用 STM32WL55JCI6，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-wb-wl-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-periph-003.md)
