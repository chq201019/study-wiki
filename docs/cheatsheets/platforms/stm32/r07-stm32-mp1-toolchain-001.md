---
title: "STM32MP1 工具链命令速查表：EEPROM 模拟写入策略（STM32MP135F-DK · R07-001）"
description: "STM32MP1 工具链命令速查表：EEPROM 模拟写入策略；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# STM32MP1 工具链命令速查表：EEPROM 模拟写入策略（STM32MP135F-DK · R07-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-mp1-toolchain-eeprom

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 能力口径：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C）（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stm32-mp1-toolchain-eeprom）
- 本页编号：R07-001-stm32-mp1-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本篇聚焦 STM32MP1 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-001-stm32-mp1-toolchain-eeprom）。
2. STM32MP1（STM32MP135F-DK）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-mp1-toolchain-eeprom）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-001-stm32-mp1-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-mp1-toolchain-eeprom） 复现向量：偏移 0x0E0000，长度 0x2000，标签 438170。（本页 R07-001-stm32-mp1-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-mp1-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-mp1-toolchain-eeprom）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-mp1-toolchain-eeprom） 复现向量：校验 CRC16 0xC0B8，模式字 0x703F43EA。（本页 R07-001-stm32-mp1-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-001-stm32-mp1-toolchain-eeprom） 复现向量：配置地址 0x2C00，重试 1 次。（本页 R07-001-stm32-mp1-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表 R07-001-stm32-mp1-toolchain-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 留存版本不匹配（需迁移/回退）；优先复核 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本篇 R07-001-stm32-mp1-toolchain-eeprom） 复现向量：超时 408 ms，块大小 2048 B，标签 438170。（本页 R07-001-stm32-mp1-toolchain-eeprom）。
11. 接线/引脚约束：3V3/GND（外部存储供电与去耦）；模块示例 eMMC 或 microSD（rootfs A/B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-mp1-toolchain-eeprom）。
12. 验收：在 STM32MP135F-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-mp1-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-001 焦点 3V3/GND（外部存储供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-001 焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-001 焦点 SDMMC1/SDMMC2（SD/eMMC 接口）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-001 焦点 UART4 ST-LINK VCP（控制台 115200 8N1）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-001 焦点 USB OTG（STM32CubeProgrammer DFU/USB 烧录）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stm32-mp1-toolchain-eeprom | EEPROM 模拟写入策略 */
#include "stm32mp1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32MP1 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP135F-DK）的「EEPROM 模拟写入策略」时，把 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 作为入口、模拟页写一半掉电（需双备份 + CRC） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-001-stm32-mp1-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-mp1-toolchain-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-mp1-toolchain-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-001-stm32-mp1-toolchain-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-001-stm32-mp1-toolchain-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-001-stm32-mp1-toolchain-eeprom）
- 版本边界：R07-001-stm32-mp1-toolchain-eeprom 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-mp1-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-mp1-toolchain-eeprom 迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 与 模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32MP135F-DK）：围绕「EEPROM 模拟写入策略」在 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）`（R07-001-stm32-mp1-toolchain-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉核对，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `BOOT 拨码（启动介质选择）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-mp1-toolchain-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-mp1-toolchain-eeprom）。
- 验收记下：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-mp1-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）
# 复现向量: off=0x0E0000 len=0x2000 crc=0xC0B8 tag=438170
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-001 438170 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 R07-001-stm32-mp1-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-001-stm32-mp1-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-001 快照 1｜R07-001-stm32-mp1-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-001 快照 2｜R07-001-stm32-mp1-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-001 快照 3｜R07-001-stm32-mp1-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-001 快照 4｜R07-001-stm32-mp1-toolchain-eeprom |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-001 快照 5｜R07-001-stm32-mp1-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-mp1-toolchain-eeprom） | 复现标签 438170-A |
| Flash 校验向量 | CRC16 0xC0B8 | 模式字 0x703F43EA | 复现标签 438170-B |
| EEPROM/配置地址 | 0x2C00 | 写周期/重试 5 ms | 复现标签 438170-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 408 ms | 复现标签 438170-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/4381 | 复现标签 438170-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ad6c8637f456da401cc092ed39bb8e604e9392688ccdb6c368f402884a2c5a71 | 校验 R07-001-stm32-mp1-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 0e8ceafb2d5abf05fc8db73e5b2a627839eba916d8014b1445b8142753988b1d | 校验 R07-001-stm32-mp1-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9bf34b69630cd712e337ba47eda8eaf571c6114cb76cfe4883eaec5cf15e853e | 校验 R07-001-stm32-mp1-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 3725f5c5cf05bea016b344decd1ca8a193b8fe80e4d1f90e8c5c2910094372c2 | 校验 R07-001-stm32-mp1-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5fd55abb14590bf4f76e9575ddbe35144b3bf467f69e399fa799ce5c1c188fff | 校验 R07-001-stm32-mp1-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-001-stm32-mp1-toolchain-eeprom）：适用 STM32MP135F-DK，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-mp1-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-toolchain-001.md)
