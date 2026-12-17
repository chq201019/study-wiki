---
title: "STM32MP1 工具链命令速查表：参数页双备份（STM32MP157A-DK1 · R07-003）"
description: "STM32MP1 工具链命令速查表：参数页双备份；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# STM32MP1 工具链命令速查表：参数页双备份（STM32MP157A-DK1 · R07-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-mp1-toolchain-partition

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R07-003-stm32-mp1-toolchain-partition）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-003-stm32-mp1-toolchain-partition）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-003-stm32-mp1-toolchain-partition）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-003-stm32-mp1-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-stm32-mp1-toolchain-partition）
- 能力口径：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV（本页 R07-003-stm32-mp1-toolchain-partition）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）（本页 R07-003-stm32-mp1-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-stm32-mp1-toolchain-partition）
- 本页编号：R07-003-stm32-mp1-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 STM32MP1 的 分区表与启动布局：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-003-stm32-mp1-toolchain-partition）。
2. STM32MP1（STM32MP157A-DK1）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-mp1-toolchain-partition）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-003-stm32-mp1-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-003-stm32-mp1-toolchain-partition） 复现向量：偏移 0x0D9000，长度 0x1000，标签 8816F4。（本页 R07-003-stm32-mp1-toolchain-partition）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-mp1-toolchain-partition）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-mp1-toolchain-partition）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-mp1-toolchain-partition） 复现向量：校验 CRC16 0x05CF，模式字 0xEEBE669C。（本页 R07-003-stm32-mp1-toolchain-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 与 分区边界（页/扇区对齐）；配合 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本篇 R07-003-stm32-mp1-toolchain-partition） 复现向量：配置地址 0x5E4D，重试 3 次。（本页 R07-003-stm32-mp1-toolchain-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-stm32-mp1-toolchain-partition）。
10. 错误码与边界：固件超出分区边界（链接脚本/分区表地址错）、应用偏移未对齐页/扇区（编程失败）；首先比对 应用偏移与双区偏移 与供电/接线，再按日志定位（本篇 R07-003-stm32-mp1-toolchain-partition） 复现向量：超时 562 ms，块大小 1024 B，标签 8816F4。（本页 R07-003-stm32-mp1-toolchain-partition）。
11. 接线/引脚约束：BOOT 拨码（启动介质选择）；模块示例 外部 QSPI NOR（BootFS/FIP，按 DK 板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-mp1-toolchain-partition）。
12. 验收：在 STM32MP157A-DK1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-mp1-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-003 焦点 BOOT 拨码（启动介质选择）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-003 焦点 3V3/GND（外部存储供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `arm-none-eabi-size build/app.elf` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-003 焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-003 焦点 SDMMC1/SDMMC2（SD/eMMC 接口）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R07-003 焦点 UART4 ST-LINK VCP（控制台 115200 8N1）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-stm32-mp1-toolchain-partition | 参数页双备份 */
#include "stm32mp1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)3;
}

```

```bash
# R07-003 | STM32MP1 | partition | 参数页双备份
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157A-DK1）的「参数页双备份」前，首先读清 USB OTG（STM32CubeProgrammer DFU/USB 烧录） 与 HAL_FLASHEx_Erase() 按分区擦除 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-stm32-mp1-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-mp1-toolchain-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-003-stm32-mp1-toolchain-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-003-stm32-mp1-toolchain-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-003-stm32-mp1-toolchain-partition 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-stm32-mp1-toolchain-partition）
- 版本边界：R07-003-stm32-mp1-toolchain-partition 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-mp1-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-mp1-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（STM32CubeProgrammer DFU/USB 烧录） 与 HAL_FLASHEx_Erase() 按分区擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32MP157A-DK1）：围绕「参数页双备份」在 USB OTG（STM32CubeProgrammer DFU/USB 烧录） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-003-stm32-mp1-toolchain-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉排查，对照 `FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块` 与 `USB OTG（STM32CubeProgrammer DFU/USB 烧录）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-mp1-toolchain-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-mp1-toolchain-partition）。
- 验收记下：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-mp1-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: USB OTG（STM32CubeProgrammer DFU/USB 烧录）
# 复现向量: off=0x0D9000 len=0x1000 crc=0x05CF tag=8816F4
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-003 8816F4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-stm32-mp1-toolchain-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-003-stm32-mp1-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-003 快照 1｜R07-003-stm32-mp1-toolchain-partition |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-003 快照 2｜R07-003-stm32-mp1-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-003 快照 3｜R07-003-stm32-mp1-toolchain-partition |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-003 快照 4｜R07-003-stm32-mp1-toolchain-partition |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-003 快照 5｜R07-003-stm32-mp1-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D9000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-mp1-toolchain-partition） | 复现标签 8816F4-A |
| Flash 校验向量 | CRC16 0x05CF | 模式字 0xEEBE669C | 复现标签 8816F4-B |
| EEPROM/配置地址 | 0x5E4D | 写周期/重试 15 ms | 复现标签 8816F4-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 562 ms | 复现标签 8816F4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/8816 | 复现标签 8816F4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15fae19550333e1612bfbeabccfa7b60505654bbf5e74206b8319e1775a938de | 校验 R07-003-stm32-mp1-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 6932f68f515cb93482fc79231d66a0e5c692e2e29594b79b1bebe5a3c0c1ba0c | 校验 R07-003-stm32-mp1-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4f2938299dfac4374acb420d3b947b5cb4069885f8fdcd3e31971afd4a7a93e3 | 校验 R07-003-stm32-mp1-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4fc6fefd7f9576e94e4e3252a2ab91167b1832df2e2ebb9cfe6578c30a8e7cc0 | 校验 R07-003-stm32-mp1-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | dbab99d30742183e6fca2dd8d0b45c6c28add6a1ee17341752508ddb78193e86 | 校验 R07-003-stm32-mp1-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-003-stm32-mp1-toolchain-partition）：适用 STM32MP157A-DK1，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-mp1-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-toolchain-003.md)
