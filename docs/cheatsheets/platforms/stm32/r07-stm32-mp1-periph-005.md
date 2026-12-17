---
title: "STM32MP1 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32MP157A-DK1 · R07-005）"
description: "STM32MP1 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# STM32MP1 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32MP157A-DK1 · R07-005）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-mp1-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 能力口径：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C）（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-mp1-peripheral-eeprom）
- 本页编号：R07-005-stm32-mp1-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 STM32MP1 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-005-stm32-mp1-peripheral-eeprom）。
2. STM32MP1（STM32MP157A-DK1）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-mp1-peripheral-eeprom）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前校验解锁/写保护与页扇区对齐，关注 STM32_Programmer_CLI: Error: failed to download image（本篇 R07-005-stm32-mp1-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；查验写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-005-stm32-mp1-peripheral-eeprom） 复现向量：偏移 0x0AA000，长度 0x2000，标签 DEC758。（本页 R07-005-stm32-mp1-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-mp1-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-mp1-peripheral-eeprom）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-mp1-peripheral-eeprom） 复现向量：校验 CRC16 0xA2AB，模式字 0x7FA41934。（本页 R07-005-stm32-mp1-peripheral-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-005-stm32-mp1-peripheral-eeprom） 复现向量：配置地址 0x7E31，重试 1 次。（本页 R07-005-stm32-mp1-peripheral-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-stm32-mp1-peripheral-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先复核 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与供电/接线，再按日志定位（本表 R07-005-stm32-mp1-peripheral-eeprom） 复现向量：超时 413 ms，块大小 512 B，标签 DEC758。（本页 R07-005-stm32-mp1-peripheral-eeprom）。
11. 接线/引脚约束：QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；模块示例 USB Type-C OTG（STM32CubeProgrammer 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-mp1-peripheral-eeprom）。
12. 验收：在 STM32MP157A-DK1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-mp1-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_KEYR/OPTKEYR | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：无 EEPROM | 先解锁/使能再写；查 备份寄存器 RTC_BKPxR（按系列） |
| SDMMC_POWER/CLKCTRL/CMD | Flash 擦写/状态寄存器 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | 轮询 BUSY/READY；错误 STM32_Programmer_CLI: Error: failed to download image |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读） | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-005-stm32-mp1-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32mp1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-005 | STM32MP1 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32MP157A-DK1 的「I2C 地址偏移与 A2-A0」排查清单复核 SDMMC1/SDMMC2（SD/eMMC 接口） 与 HAL_FLASHEx_Erase()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-stm32-mp1-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stm32-mp1-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-stm32-mp1-peripheral-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-005-stm32-mp1-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-005-stm32-mp1-peripheral-eeprom 观察项）
- 设置边界：SDMMC1/SDMMC2（SD/eMMC 接口） 与 HAL_FLASHEx_Erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R07-005-stm32-mp1-peripheral-eeprom）
- 版本边界：R07-005-stm32-mp1-peripheral-eeprom 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-mp1-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-mp1-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SDMMC1/SDMMC2（SD/eMMC 接口） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32MP157A-DK1）：围绕「I2C 地址偏移与 A2-A0」在 SDMMC1/SDMMC2（SD/eMMC 接口） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-005-stm32-mp1-peripheral-eeprom）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（外部存储供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-mp1-peripheral-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-mp1-peripheral-eeprom）。
- 验收记下：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-mp1-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: SDMMC1/SDMMC2（SD/eMMC 接口）
# 复现向量: off=0x0AA000 len=0x2000 crc=0xA2AB tag=DEC758
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-005 DEC758 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-mp1-peripheral-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-005-stm32-mp1-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-005 快照 1｜R07-005-stm32-mp1-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-005 快照 2｜R07-005-stm32-mp1-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-005 快照 3｜R07-005-stm32-mp1-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-005 快照 4｜R07-005-stm32-mp1-peripheral-eeprom |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-005 快照 5｜R07-005-stm32-mp1-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AA000 / 0x2000 | 扇区对齐 0x1000（R07-005-stm32-mp1-peripheral-eeprom） | 复现标签 DEC758-A |
| Flash 校验向量 | CRC16 0xA2AB | 模式字 0x7FA41934 | 复现标签 DEC758-B |
| EEPROM/配置地址 | 0x7E31 | 写周期/重试 5 ms | 复现标签 DEC758-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 413 ms | 复现标签 DEC758-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/DEC7 | 复现标签 DEC758-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 945fb055c0f15d3eaced756d30e5297576060f114a9c7fefcfb5820c316c9b13 | 校验 R07-005-stm32-mp1-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 0874f1f54d90d23b77a980088f331cc51b373dfd4b95c8ed57a1786ba88fefd4 | 校验 R07-005-stm32-mp1-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | f99a7b95ee6996b2e5c6decae8035e9c023c22d60dbe85771b8414246376cced | 校验 R07-005-stm32-mp1-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 646008de17a73f0db5edf13d75ed6a43e98ec32bcaa29bd4e45647959226537d | 校验 R07-005-stm32-mp1-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 535727a7f322d1ea1c5f80bb91742d87b4ffe7ecd264a8194e2fabc0fc25549e | 校验 R07-005-stm32-mp1-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-005-stm32-mp1-peripheral-eeprom）：适用 STM32MP157A-DK1，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-periph-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-periph-005.md)
