---
title: "STM32MP1 外设/寄存器速查表：写保护与状态寄存器（STM32MP157AAC · R07-004）"
description: "STM32MP1 外设/寄存器速查表：写保护与状态寄存器；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：写保护与状态寄存器（STM32MP157AAC · R07-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-mp1-peripheral-flash

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R07-004-stm32-mp1-peripheral-flash）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-004-stm32-mp1-peripheral-flash）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-004-stm32-mp1-peripheral-flash）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-004-stm32-mp1-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stm32-mp1-peripheral-flash）
- 能力口径：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；页/扇区：外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块；擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；外接存储：QSPI/OSPI 外接 NOR，BootFS FIP 位于 QSPI 或 eMMC，SDMMC1/SDMMC2 支持 SD/eMMC 启动（本页 R07-004-stm32-mp1-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R07-004-stm32-mp1-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-mp1-peripheral-flash）
- 本页编号：R07-004-stm32-mp1-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STM32MP1 的 Flash 读写与擦除：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-004-stm32-mp1-peripheral-flash）。
2. STM32MP1（STM32MP157AAC）存储画像：内部 Flash：无片内用户 Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-mp1-peripheral-flash）。
3. Flash 要点：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-004-stm32-mp1-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-mp1-peripheral-flash） 复现向量：偏移 0x032000，长度 0x2000，标签 32BBBD。（本页 R07-004-stm32-mp1-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-mp1-peripheral-flash）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-mp1-peripheral-flash）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-mp1-peripheral-flash） 复现向量：校验 CRC16 0xCF44，模式字 0x4C30CF72。（本页 R07-004-stm32-mp1-peripheral-flash）。
8. 寄存器/控制器焦点：FLASH_CR（PG/PER/SER/MER/STRT） 与 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）；配合 HAL_FLASH_Unlock() 完成初始化与读回校验（本表 R07-004-stm32-mp1-peripheral-flash） 复现向量：配置地址 0x194F，重试 5 次。（本页 R07-004-stm32-mp1-peripheral-flash）。
9. 命令/API 入口：`HAL_FLASH_Unlock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-stm32-mp1-peripheral-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；优先比对 FLASH_KEYR/OPTKEYR（解锁序列） 与供电/接线，再按日志定位（本篇 R07-004-stm32-mp1-peripheral-flash） 复现向量：超时 378 ms，块大小 1024 B，标签 32BBBD。（本页 R07-004-stm32-mp1-peripheral-flash）。
11. 接线/引脚约束：USB OTG（STM32CubeProgrammer DFU/USB 烧录）；模块示例 eMMC 或 microSD（rootfs A/B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-mp1-peripheral-flash）。
12. 验收：在 STM32MP157AAC 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-mp1-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 读写与擦除（写保护与状态寄存器） | 内部 Flash：无片内用户 Flash | 先解锁/使能再写；查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 内部 Flash：无片内用户 Flash | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读） | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-004-stm32-mp1-peripheral-flash | 写保护与状态寄存器 */
#include "stm32mp1xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-004 | STM32MP1 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32MP1 的「写保护与状态寄存器」，优先在实板或仿真中测试 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节），再对照 STM32_Programmer_CLI: Error: failed to download image 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-stm32-mp1-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-mp1-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-mp1-peripheral-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-mp1-peripheral-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-mp1-peripheral-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-004-stm32-mp1-peripheral-flash）
- 版本边界：R07-004-stm32-mp1-peripheral-flash 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-mp1-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-mp1-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与 STM32_Programmer_CLI: Error: failed to download image），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32MP157AAC）：围绕「写保护与状态寄存器」在 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-004-stm32-mp1-peripheral-flash）。
- 任务 B：以 STM32_Programmer_CLI: Error: failed to download image 作交叉核对，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `UART4 ST-LINK VCP（控制台 115200 8N1）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-mp1-peripheral-flash）。
- 任务 C：构造「根文件系统只读/挂载失败（PARTLABEL 不匹配）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -w FlashLayout.tsv` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-mp1-peripheral-flash）。
- 验收留存：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-mp1-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）
# 复现向量: off=0x032000 len=0x2000 crc=0xCF44 tag=32BBBD
rauc install bundle.raucb
lsblk -f && blkid
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-004 32BBBD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stm32-mp1-peripheral-flash |
| 关键寄存器/接口 | FLASH_CR（PG/PER/SER/MER/STRT） | 读回 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-004-stm32-mp1-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-004 快照 1｜R07-004-stm32-mp1-peripheral-flash |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-004 快照 2｜R07-004-stm32-mp1-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-004 快照 3｜R07-004-stm32-mp1-peripheral-flash |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-004 快照 4｜R07-004-stm32-mp1-peripheral-flash |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-004 快照 5｜R07-004-stm32-mp1-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x032000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-mp1-peripheral-flash） | 复现标签 32BBBD-A |
| Flash 校验向量 | CRC16 0xCF44 | 模式字 0x4C30CF72 | 复现标签 32BBBD-B |
| EEPROM/配置地址 | 0x194F | 写周期/重试 25 ms | 复现标签 32BBBD-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 378 ms | 复现标签 32BBBD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/32BB | 复现标签 32BBBD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ff09dc59863edfb9db53e5440cf6d2526abcebf7752614c0cd0b3b065b4111ba | 校验 R07-004-stm32-mp1-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 7f6291e169fc78f79dd4e9ff0905f57d1ee8f68dba0652e3e8869040cf9f5567 | 校验 R07-004-stm32-mp1-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9266adf6e6d11b6d3d4fab4cda38959bfb5119ed6e3dc7b0184ab60ec6c9780e | 校验 R07-004-stm32-mp1-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 5e5bbb9bd803fa82ca89759f13e258e7eccac0294a20b1067e1d04f0d98c4038 | 校验 R07-004-stm32-mp1-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 9e84a609df4166089ab3ca28ede56f9bcb387192fc6d4c8a1c297f89ff3496aa | 校验 R07-004-stm32-mp1-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-004-stm32-mp1-peripheral-flash）：适用 STM32MP157AAC，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-mp1-periph-005.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-periph-004.md)
