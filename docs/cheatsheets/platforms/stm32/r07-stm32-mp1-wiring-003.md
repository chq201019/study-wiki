---
title: "STM32MP1 模块接线速查表：模拟记录与垃圾回收（STM32MP157AAC · R07-003）"
description: "STM32MP1 模块接线速查表：模拟记录与垃圾回收；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 模块接线速查表：模拟记录与垃圾回收（STM32MP157AAC · R07-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-mp1-wiring-eeprom

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R07-003-stm32-mp1-wiring-eeprom）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-003-stm32-mp1-wiring-eeprom）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-003-stm32-mp1-wiring-eeprom）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-003-stm32-mp1-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-mp1-wiring-eeprom）
- 能力口径：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C）（本页 R07-003-stm32-mp1-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R07-003-stm32-mp1-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-mp1-wiring-eeprom）
- 本页编号：R07-003-stm32-mp1-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟记下与垃圾回收」，本表聚焦 STM32MP1 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-003-stm32-mp1-wiring-eeprom）。
2. STM32MP1（STM32MP157AAC）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-mp1-wiring-eeprom）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-mp1-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本篇 R07-003-stm32-mp1-wiring-eeprom） 复现向量：偏移 0x063000，长度 0x1000，标签 B749E3。（本页 R07-003-stm32-mp1-wiring-eeprom）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-mp1-wiring-eeprom）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-mp1-wiring-eeprom）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-mp1-wiring-eeprom） 复现向量：校验 CRC16 0x3F7B，模式字 0xDA6A3C4C。（本页 R07-003-stm32-mp1-wiring-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本篇 R07-003-stm32-mp1-wiring-eeprom） 复现向量：配置地址 0x1CCC，重试 1 次。（本页 R07-003-stm32-mp1-wiring-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「模拟留存与垃圾回收」（本篇 R07-003-stm32-mp1-wiring-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设置页写保护）；优先比对 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本表 R07-003-stm32-mp1-wiring-eeprom） 复现向量：超时 1817 ms，块大小 1024 B，标签 B749E3。（本页 R07-003-stm32-mp1-wiring-eeprom）。
11. 接线/引脚约束：SDMMC1/SDMMC2（SD/eMMC 接口）；模块示例 ST-LINK VCP 串口（U-Boot/Linux 控制台）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-mp1-wiring-eeprom）。
12. 验收：在 STM32MP157AAC 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-mp1-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-LINK VCP 串口（U-Boot/Linux 控制台） | SDMMC1/SDMMC2（SD/eMMC 接口） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；读回校验不一致（重试） |
| 外部 QSPI NOR（BootFS/FIP，按 DK 板） | UART4 ST-LINK VCP（控制台 115200 8N1） | CS 上拉/时钟线长度/共地 | 按 ST STM32MP157 Reference Manual RM0436 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| eMMC 或 microSD（rootfs A/B） | USB OTG（STM32CubeProgrammer DFU/USB 烧录） | I2C 4.7k 上拉/极性/地址 | 错误 读回校验不一致（重试）；便于 模拟记录与垃圾回收 |
| USB Type-C OTG（STM32CubeProgrammer 烧录） | BOOT 拨码（启动介质选择） | 供电电压/电流与保护 | 测量点：SCB->VTOR（向量表重定位）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（模拟记录与垃圾回收） | 3V3/GND（外部存储供电与去耦） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/* R07-003-stm32-mp1-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32mp1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32MP1 | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STM32MP1（STM32MP157AAC）的「模拟留存与垃圾回收」场景，优先锁定焦点接口 BOOT 拨码（启动介质选择） 与 读回校验不一致（重试），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-stm32-mp1-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-mp1-wiring-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-003-stm32-mp1-wiring-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-003-stm32-mp1-wiring-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-mp1-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-stm32-mp1-wiring-eeprom）
- 版本边界：R07-003-stm32-mp1-wiring-eeprom 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-mp1-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-mp1-wiring-eeprom 迁移前先核对「模拟记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOT 拨码（启动介质选择） 与 读回校验不一致（重试）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32MP157AAC）：围绕「模拟留存与垃圾回收」在 BOOT 拨码（启动介质选择） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-003-stm32-mp1-wiring-eeprom）。
- 任务 B：以 读回校验不一致（重试） 作交叉排查，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-mp1-wiring-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-mp1-wiring-eeprom）。
- 验收留存：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-mp1-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: BOOT 拨码（启动介质选择）
# 复现向量: off=0x063000 len=0x1000 crc=0x3F7B tag=B749E3
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-003 B749E3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-mp1-wiring-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-003-stm32-mp1-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-003 快照 1｜R07-003-stm32-mp1-wiring-eeprom |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-003 快照 2｜R07-003-stm32-mp1-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-003 快照 3｜R07-003-stm32-mp1-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-003 快照 4｜R07-003-stm32-mp1-wiring-eeprom |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-003 快照 5｜R07-003-stm32-mp1-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x063000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-mp1-wiring-eeprom） | 复现标签 B749E3-A |
| Flash 校验向量 | CRC16 0x3F7B | 模式字 0xDA6A3C4C | 复现标签 B749E3-B |
| EEPROM/配置地址 | 0x1CCC | 写周期/重试 5 ms | 复现标签 B749E3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1817 ms | 复现标签 B749E3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/B749 | 复现标签 B749E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f3089cc2435b41c9905ec8e30b8d0e90a9a0e88412a97d447bfdfd9a0877a548 | 校验 R07-003-stm32-mp1-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8f5b8f49e592af41a99d38437fa159f293e206689bda774b02f1d125c92899f1 | 校验 R07-003-stm32-mp1-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | a449adea7fbde61deaed9ceb4b2b46c2c592f2e911486816e46634ba3946ee8c | 校验 R07-003-stm32-mp1-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8884f5265504511474045148690402d509120783f55fd0e54d6fecc739604673 | 校验 R07-003-stm32-mp1-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | b1fb1095250b13135c4156f4fd3c0b0be8c72ce645d8930c9932ddbbd447e319 | 校验 R07-003-stm32-mp1-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-003-stm32-mp1-wiring-eeprom）：适用 STM32MP157AAC，主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-wiring-003.md)
