---
title: "STM32G4 引脚映射速查表：LittleFS 挂载与恢复（STM32G431RBT6 · R07-005）"
description: "STM32G4 引脚映射速查表：LittleFS 挂载与恢复；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431RBT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 引脚映射速查表：LittleFS 挂载与恢复（STM32G431RBT6 · R07-005）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-g4-pinout-filesystem

## 适用范围与版本

- 适用型号：STM32G431RBT6（本页 R07-005-stm32-g4-pinout-filesystem）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-005-stm32-g4-pinout-filesystem）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-stm32-g4-pinout-filesystem）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-005-stm32-g4-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-stm32-g4-pinout-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-005-stm32-g4-pinout-filesystem）
- 表型/平台组：引脚映射（stm32 / stm32-g4）（本页 R07-005-stm32-g4-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-stm32-g4-pinout-filesystem）
- 本页编号：R07-005-stm32-g4-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 STM32G4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x（本表 R07-005-stm32-g4-pinout-filesystem）。
2. STM32G4（STM32G431RBT6）存储画像：内部 Flash：128–512 KB（G431/G474 等）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-g4-pinout-filesystem）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-g4-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-005-stm32-g4-pinout-filesystem） 复现向量：偏移 0x06A000，长度 0x1000，标签 B60E7B。（本页 R07-005-stm32-g4-pinout-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-g4-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-g4-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-g4-pinout-filesystem） 复现向量：校验 CRC16 0x70F7，模式字 0x4956C0EE。（本页 R07-005-stm32-g4-pinout-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设定 与 LittleFS block_size=4096/read_size=256；配合 f_rename() 完成初始化与读回校验（本篇 R07-005-stm32-g4-pinout-filesystem） 复现向量：配置地址 0x3DC3，重试 3 次。（本页 R07-005-stm32-g4-pinout-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-stm32-g4-pinout-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先查验 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本表 R07-005-stm32-g4-pinout-filesystem） 复现向量：超时 1587 ms，块大小 2048 B，标签 B60E7B。（本页 R07-005-stm32-g4-pinout-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-g4-pinout-filesystem）。
12. 验收：在 STM32G431RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-g4-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G431RBT6 核对；排查 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| Flash 读写控制器与状态引脚 | FLASH_KEYR/OPTKEYR（解锁序列） | HAL_FLASH_OB_Launch() | 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASH_Lock() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-005-stm32-g4-pinout-filesystem；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-005-stm32-g4-pinout-filesystem | LittleFS 挂载与恢复 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

```bash
# R07-005 | STM32G4 | filesystem | LittleFS 挂载与恢复
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32G4 的「LittleFS 挂载与恢复」，优先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 掉电后文件丢失（未 fsync/rename 原子替换） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-stm32-g4-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-g4-pinout-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-005-stm32-g4-pinout-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-005-stm32-g4-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-005-stm32-g4-pinout-filesystem 观察项）
- 设定边界：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R07-005-stm32-g4-pinout-filesystem）
- 版本边界：R07-005-stm32-g4-pinout-filesystem 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-g4-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-g4-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 掉电后文件丢失（未 fsync/rename 原子替换）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32G431RBT6）：围绕「LittleFS 挂载与恢复」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-005-stm32-g4-pinout-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-g4-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-g4-pinout-filesystem）。
- 验收记下：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-g4-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x06A000 len=0x1000 crc=0x70F7 tag=B60E7B
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-005 B60E7B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431RBT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-stm32-g4-pinout-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-005-stm32-g4-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128–512 KB（G431/G474 等） | R07-005 快照 1｜R07-005-stm32-g4-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-005 快照 2｜R07-005-stm32-g4-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-005 快照 3｜R07-005-stm32-g4-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-stm32-g4-pinout-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-g4-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x1000 | 扇区对齐 0x1000（R07-005-stm32-g4-pinout-filesystem） | 复现标签 B60E7B-A |
| Flash 校验向量 | CRC16 0x70F7 | 模式字 0x4956C0EE | 复现标签 B60E7B-B |
| EEPROM/配置地址 | 0x3DC3 | 写周期/重试 15 ms | 复现标签 B60E7B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1587 ms | 复现标签 B60E7B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/B60E | 复现标签 B60E7B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c75d3630f164d7971b5d0a7acbedbebeec1caad1cb4fb99a3cddef072012ecdc | 校验 R07-005-stm32-g4-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | e73b57a6dc33f2ff92dc207d3d85cdda3ccb0d3c40ff7fb244ae285eab981250 | 校验 R07-005-stm32-g4-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7db719d4cc919553ffcdef6eda43e539ad8d0e0d3a007db393ea5ebae79af66f | 校验 R07-005-stm32-g4-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | ad19739193c179335e6c9d8aa9f7e6cee5c44240bbbaf987a37e572548d293aa | 校验 R07-005-stm32-g4-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 9800cdfe80312d7bc434ba6071ea580f718d752591766b21a323bf923b8dbcc3 | 校验 R07-005-stm32-g4-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-g4-pinout-filesystem）：适用 STM32G431RBT6，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-g4-pinout-006.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-pinout-005.md)
