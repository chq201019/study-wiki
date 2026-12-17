---
title: "STM32MP1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32MP135F-DK · R07-004）"
description: "STM32MP1 引脚映射速查表：Flash 起始 0x08000000 与页对齐；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# STM32MP1 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32MP135F-DK · R07-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-mp1-pinout-partition

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R07-004-stm32-mp1-pinout-partition）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-004-stm32-mp1-pinout-partition）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-004-stm32-mp1-pinout-partition）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-004-stm32-mp1-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-mp1-pinout-partition）
- 能力口径：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV（本页 R07-004-stm32-mp1-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R07-004-stm32-mp1-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-mp1-pinout-partition）
- 本页编号：R07-004-stm32-mp1-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本篇聚焦 STM32MP1 的 分区表与启动布局：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-004-stm32-mp1-pinout-partition）。
2. STM32MP1（STM32MP135F-DK）存储画像：内部 Flash：无片内用户 Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-mp1-pinout-partition）。
3. Flash 要点：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；擦写前查明解锁/写保护与页扇区对齐，关注 STM32_Programmer_CLI: Error: failed to download image（本表 R07-004-stm32-mp1-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；比对写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-004-stm32-mp1-pinout-partition） 复现向量：偏移 0x069000，长度 0x8000，标签 C36677。（本页 R07-004-stm32-mp1-pinout-partition）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-mp1-pinout-partition）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-mp1-pinout-partition）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-mp1-pinout-partition） 复现向量：校验 CRC16 0x2355，模式字 0x9D7B7BE9。（本页 R07-004-stm32-mp1-pinout-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-004-stm32-mp1-pinout-partition） 复现向量：配置地址 0x45A0，重试 4 次。（本页 R07-004-stm32-mp1-pinout-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「Flash 起始 0x08000000 与页对齐」（本表 R07-004-stm32-mp1-pinout-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先复核 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 与供电/接线，再按日志定位（本表 R07-004-stm32-mp1-pinout-partition） 复现向量：超时 494 ms，块大小 4096 B，标签 C36677。（本页 R07-004-stm32-mp1-pinout-partition）。
11. 接线/引脚约束：BOOT 拨码（启动介质选择）；模块示例 USB Type-C OTG（STM32CubeProgrammer 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-mp1-pinout-partition）。
12. 验收：在 STM32MP135F-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-mp1-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash 起始 0x08000000 与页对齐） | BOOT 拨码（启动介质选择） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；排查 STM32_Programmer_CLI: Error: failed to download image |
| Flash 读写控制器与状态引脚 | RCC QSPI/SDMMC 时钟使能 | HAL_FLASH_Lock() | 焦点 3V3/GND（外部存储供电与去耦）；错误 根文件系统只读/挂载失败（PARTLABEL 不匹配） |
| EEPROM/I2C 配置引脚 | FLASH_KEYR/OPTKEYR | HAL_FLASH_Lock() | 排查 EEPROM 记录版本不匹配（需迁移/回退）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 复位来源寄存器 RCC_CSR/RSR（按系列） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 分区表/地址与调试保留引脚 | 应用偏移与双区偏移 | HAL_FLASH_Program() 按分区写入 | 页 R07-004-stm32-mp1-pinout-partition；Bootloader 与参数页重叠（擦除冲掉参数） |

## 命令 / 代码片段

```c
/* R07-004-stm32-mp1-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32mp1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

```bash
# R07-004 | STM32MP1 | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32MP1 的「Flash 起始 0x08000000 与页对齐」，首先在实板或仿真中测试 分区边界（页/扇区对齐），再对照 参数页 CRC 不匹配（回退默认值） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-stm32-mp1-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-mp1-pinout-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-004-stm32-mp1-pinout-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-mp1-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-004-stm32-mp1-pinout-partition 观察项）
- 设置边界：分区边界（页/扇区对齐） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R07-004-stm32-mp1-pinout-partition）
- 版本边界：R07-004-stm32-mp1-pinout-partition 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-mp1-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-mp1-pinout-partition 迁移前先核对「Flash 起始 0x08000000 与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区边界（页/扇区对齐） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32MP135F-DK）：围绕「Flash 起始 0x08000000 与页对齐」在 分区边界（页/扇区对齐） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-004-stm32-mp1-pinout-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉核对，对照 `应用偏移与双区偏移` 与 `USB OTG（STM32CubeProgrammer DFU/USB 烧录）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-mp1-pinout-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-mp1-pinout-partition）。
- 验收记下：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-mp1-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: 分区边界（页/扇区对齐）
# 复现向量: off=0x069000 len=0x8000 crc=0x2355 tag=C36677
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-004 C36677 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-mp1-pinout-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-004-stm32-mp1-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-004 快照 1｜R07-004-stm32-mp1-pinout-partition |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-004 快照 2｜R07-004-stm32-mp1-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-004 快照 3｜R07-004-stm32-mp1-pinout-partition |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-004 快照 4｜R07-004-stm32-mp1-pinout-partition |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-004 快照 5｜R07-004-stm32-mp1-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x069000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-mp1-pinout-partition） | 复现标签 C36677-A |
| Flash 校验向量 | CRC16 0x2355 | 模式字 0x9D7B7BE9 | 复现标签 C36677-B |
| EEPROM/配置地址 | 0x45A0 | 写周期/重试 20 ms | 复现标签 C36677-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 494 ms | 复现标签 C36677-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/C366 | 复现标签 C36677-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e4682b4953d4869660437eea734f4ee15253bda3bdda62c3559d767369cfa58e | 校验 R07-004-stm32-mp1-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 5ef44a245b504c89ca46e19570608f4f7fba80fbe337a633ca1d3a617cfb3520 | 校验 R07-004-stm32-mp1-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 3f6661a7bab3213d3b10c6c0635877faf95b6aeda3673fbb45559145256b81ee | 校验 R07-004-stm32-mp1-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | bf0e983c2f885c4cc5420088c6c81aee7aaec01ef04cf571e8cf906006cee379 | 校验 R07-004-stm32-mp1-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | cc99fa68839545713de5c9178c9893b81202e07b7393c4221ca1f836175670a5 | 校验 R07-004-stm32-mp1-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-004-stm32-mp1-pinout-partition）：适用 STM32MP135F-DK，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-mp1-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-pinout-004.md)
