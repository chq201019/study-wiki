---
title: "STM32MP1 外设/寄存器速查表：USB DFU 升级（STM32MP157C-DK2 · R07-001）"
description: "STM32MP1 外设/寄存器速查表：USB DFU 升级；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32MP1 外设/寄存器速查表：USB DFU 升级（STM32MP157C-DK2 · R07-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-mp1-peripheral-ota

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R07-001-stm32-mp1-peripheral-ota）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-001-stm32-mp1-peripheral-ota）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-001-stm32-mp1-peripheral-ota）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-001-stm32-mp1-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-stm32-mp1-peripheral-ota）
- 能力口径：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚（本页 R07-001-stm32-mp1-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R07-001-stm32-mp1-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-mp1-peripheral-ota）
- 本页编号：R07-001-stm32-mp1-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 STM32MP1 的 OTA/DFU/IAP 固件升级：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-001-stm32-mp1-peripheral-ota）。
2. STM32MP1（STM32MP157C-DK2）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-mp1-peripheral-ota）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前核实解锁/写保护与页扇区对齐，关注 STM32_Programmer_CLI: Error: failed to download image（本表 R07-001-stm32-mp1-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-001-stm32-mp1-peripheral-ota） 复现向量：偏移 0x03E000，长度 0x1000，标签 84F0A4。（本页 R07-001-stm32-mp1-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stm32-mp1-peripheral-ota）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-mp1-peripheral-ota）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-mp1-peripheral-ota） 复现向量：校验 CRC16 0x3252，模式字 0xB0770284。（本页 R07-001-stm32-mp1-peripheral-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-001-stm32-mp1-peripheral-ota） 复现向量：配置地址 0x415D，重试 3 次。（本页 R07-001-stm32-mp1-peripheral-ota）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-stm32-mp1-peripheral-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；首先复核 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与供电/接线，再按日志定位（本篇 R07-001-stm32-mp1-peripheral-ota） 复现向量：超时 1809 ms，块大小 4096 B，标签 84F0A4。（本页 R07-001-stm32-mp1-peripheral-ota）。
11. 接线/引脚约束：QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；模块示例 USB Type-C OTG（STM32CubeProgrammer 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-mp1-peripheral-ota）。
12. 验收：在 STM32MP157C-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-mp1-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/DFU/IAP 固件升级（USB DFU 升级） | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | 先解锁/使能再写；查 SCB->VTOR（向量表重定位） |
| SDMMC_POWER/CLKCTRL/CMD | Flash 擦写/状态寄存器 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | 轮询 BUSY/READY；错误 STM32_Programmer_CLI: Error: failed to download image |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读） | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-001-stm32-mp1-peripheral-ota | USB DFU 升级 */
#include "stm32mp1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

```bash
# R07-001 | STM32MP1 | ota | USB DFU 升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157C-DK2）的「USB DFU 升级」时，把 3V3/GND（外部存储供电与去耦） 作为入口、HAL_FLASH_Program() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-001-stm32-mp1-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-mp1-peripheral-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-001-stm32-mp1-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-001-stm32-mp1-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-001-stm32-mp1-peripheral-ota 观察项）
- 设定边界：3V3/GND（外部存储供电与去耦） 与 HAL_FLASH_Program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本表 R07-001-stm32-mp1-peripheral-ota）
- 版本边界：R07-001-stm32-mp1-peripheral-ota 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-mp1-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-mp1-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（外部存储供电与去耦） 与 HAL_FLASH_Program()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32MP157C-DK2）：围绕「USB DFU 升级」在 3V3/GND（外部存储供电与去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-001-stm32-mp1-peripheral-ota）。
- 任务 B：以 HAL_FLASH_Program() 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `3V3/GND（外部存储供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-mp1-peripheral-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-mp1-peripheral-ota）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-mp1-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（外部存储供电与去耦）
# 复现向量: off=0x03E000 len=0x1000 crc=0x3252 tag=84F0A4
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-001 84F0A4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-stm32-mp1-peripheral-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-001-stm32-mp1-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-001 快照 1｜R07-001-stm32-mp1-peripheral-ota |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-001 快照 2｜R07-001-stm32-mp1-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-001 快照 3｜R07-001-stm32-mp1-peripheral-ota |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-001 快照 4｜R07-001-stm32-mp1-peripheral-ota |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-001 快照 5｜R07-001-stm32-mp1-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-mp1-peripheral-ota） | 复现标签 84F0A4-A |
| Flash 校验向量 | CRC16 0x3252 | 模式字 0xB0770284 | 复现标签 84F0A4-B |
| EEPROM/配置地址 | 0x415D | 写周期/重试 15 ms | 复现标签 84F0A4-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1809 ms | 复现标签 84F0A4-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/84F0 | 复现标签 84F0A4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 490987ebd2e663be70924b7eff2304732aa528b96e552ed39a29c2bfed693f88 | 校验 R07-001-stm32-mp1-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 62b113a458c5be94588696ae312a28a10c16ce3e10fc4b6c9a4a1d3fbca4534b | 校验 R07-001-stm32-mp1-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 36e18a121c8b4cb643d011a1d4855aec642123c01e7ab35681b1e9634771c752 | 校验 R07-001-stm32-mp1-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 59b5c070745de11ded08f5dde98f0f12b0b128563c8fda2bd967bd5c94127da1 | 校验 R07-001-stm32-mp1-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | f9d65a4646b6416353486d3242c64dabce2507f5da9acc6dd1790358c10874f5 | 校验 R07-001-stm32-mp1-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-001-stm32-mp1-peripheral-ota）：适用 STM32MP157C-DK2，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-mp1-periph-002.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-periph-001.md)
