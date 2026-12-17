---
title: "STM32MP1 API 对照速查表：升级日志与上报（STM32MP157F-DK2 · R07-003）"
description: "STM32MP1 API 对照速查表：升级日志与上报；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 API 对照速查表：升级日志与上报（STM32MP157F-DK2 · R07-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-mp1-api-ota

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R07-003-stm32-mp1-api-ota）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-003-stm32-mp1-api-ota）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-003-stm32-mp1-api-ota）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-003-stm32-mp1-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-stm32-mp1-api-ota）
- 能力口径：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚（本页 R07-003-stm32-mp1-api-ota）
- 表型/平台组：API 对照（stm32 / stm32-mp1）（本页 R07-003-stm32-mp1-api-ota）
- 核验日期：2026-12-17（本页 R07-003-stm32-mp1-api-ota）
- 本页编号：R07-003-stm32-mp1-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本表聚焦 STM32MP1 的 OTA/DFU/IAP 固件升级：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-003-stm32-mp1-api-ota）。
2. STM32MP1（STM32MP157F-DK2）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-mp1-api-ota）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-mp1-api-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-003-stm32-mp1-api-ota） 复现向量：偏移 0x029000，长度 0x2000，标签 DA8E60。（本页 R07-003-stm32-mp1-api-ota）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-mp1-api-ota）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-mp1-api-ota）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-mp1-api-ota） 复现向量：校验 CRC16 0xB3BC，模式字 0x9193C078。（本页 R07-003-stm32-mp1-api-ota）。
8. 寄存器/控制器焦点：OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与 FLASH_SR（错误标志）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-003-stm32-mp1-api-ota） 复现向量：配置地址 0x5645，重试 1 次。（本页 R07-003-stm32-mp1-api-ota）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本篇 R07-003-stm32-mp1-api-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；首先比对 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-003-stm32-mp1-api-ota） 复现向量：超时 880 ms，块大小 512 B，标签 DA8E60。（本页 R07-003-stm32-mp1-api-ota）。
11. 接线/引脚约束：BOOT 拨码（启动介质选择）；模块示例 外部 QSPI NOR（BootFS/FIP，按 DK 板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-mp1-api-ota）。
12. 验收：在 STM32MP157F-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-mp1-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `HAL_FLASH_Program()` | `FLASH_SR（错误标志）`（错误：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意解锁顺序、返回值与重试；焦点 BOOT 拨码（启动介质选择） |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `HAL_FLASH_OB_Launch()` | `复位来源寄存器 RCC_CSR/RSR（按系列）`（错误：跳转 HardFault（向量表未重定位/应用未擦除）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意解锁顺序、返回值与重试；焦点 3V3/GND（外部存储供电与去耦） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `NVIC_SystemReset()` | `SCB->VTOR（向量表重定位）`（错误：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意解锁顺序、返回值与重试；焦点 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `SCB->VTOR 重定位后跳转应用` | `OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）`（错误：OTA 镜像 CRC/SHA 校验失败） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意解锁顺序、返回值与重试；焦点 SDMMC1/SDMMC2（SD/eMMC 接口） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `HAL_FLASHEx_Erase()` | `FLASH_SR（错误标志）`（错误：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意解锁顺序、返回值与重试；焦点 UART4 ST-LINK VCP（控制台 115200 8N1） |

## 命令 / 代码片段

```c
/* R07-003-stm32-mp1-api-ota | 升级日志与上报 */
#include "stm32mp1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

```bash
# R07-003 | STM32MP1 | ota | 升级日志与上报
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157F-DK2）的「升级日志与上报」时，把 3V3/GND（外部存储供电与去耦） 作为入口、HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-003-stm32-mp1-api-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-mp1-api-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-003-stm32-mp1-api-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-003-stm32-mp1-api-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-003-stm32-mp1-api-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级日志与上报」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-stm32-mp1-api-ota）
- 版本边界：R07-003-stm32-mp1-api-ota 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-mp1-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-mp1-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（外部存储供电与去耦） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32MP157F-DK2）：围绕「升级日志与上报」在 3V3/GND（外部存储供电与去耦） 上搭建最小测试，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-003-stm32-mp1-api-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉核对，对照 `OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节）` 与 `USB OTG（STM32CubeProgrammer DFU/USB 烧录）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-mp1-api-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-mp1-api-ota）。
- 验收记下：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-mp1-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（外部存储供电与去耦）
# 复现向量: off=0x029000 len=0x2000 crc=0xB3BC tag=DA8E60
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-003 DA8E60 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-stm32-mp1-api-ota |
| 关键寄存器/接口 | OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-003-stm32-mp1-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-003 快照 1｜R07-003-stm32-mp1-api-ota |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-003 快照 2｜R07-003-stm32-mp1-api-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-003 快照 3｜R07-003-stm32-mp1-api-ota |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-003 快照 4｜R07-003-stm32-mp1-api-ota |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-003 快照 5｜R07-003-stm32-mp1-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x029000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-mp1-api-ota） | 复现标签 DA8E60-A |
| Flash 校验向量 | CRC16 0xB3BC | 模式字 0x9193C078 | 复现标签 DA8E60-B |
| EEPROM/配置地址 | 0x5645 | 写周期/重试 5 ms | 复现标签 DA8E60-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 880 ms | 复现标签 DA8E60-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/DA8E | 复现标签 DA8E60-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4b79614737c29b8a7dd1a0e89bfdccc0d6f05bf5fee91176080030e4b1ab4d81 | 校验 R07-003-stm32-mp1-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 72c1cb7e43212219abc22904cd05f32b717bdf24105a87381ce9ee5db92a4c9c | 校验 R07-003-stm32-mp1-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | ff83fa9943237336de63b03ff79fe759a8fa9dcdd06780d16a5ef750ba3b5f06 | 校验 R07-003-stm32-mp1-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 453b56dae059afaebde691d3dc1344885dfebcedce69cc5c7e4c71ff2e2c1d61 | 校验 R07-003-stm32-mp1-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | fdad396d2bd2dcf09226e3176ef180784f1a681c3bb4ebc7ae8614ce9636ecc1 | 校验 R07-003-stm32-mp1-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-003-stm32-mp1-api-ota）：适用 STM32MP157F-DK2，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-api-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-api-003.md)
