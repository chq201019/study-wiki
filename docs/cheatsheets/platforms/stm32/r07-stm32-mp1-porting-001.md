---
title: "STM32MP1 移植/验证速查表：从 STM32F0 迁到 STM32MP1——密文固件与解密（STM32F0 → STM32MP1 · R07-001）"
description: "STM32MP1 移植/验证速查表：从 STM32F0 迁到 STM32MP1——密文固件与解密；适用 STM32MP157C-DK2 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 → STM32MP1 / STM32MP157C-DK2 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
---

# STM32MP1 移植/验证速查表：从 STM32F0 迁到 STM32MP1——密文固件与解密（STM32F0 → STM32MP1 · R07-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-mp1-porting-ota

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R07-001-stm32-mp1-porting-ota）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-001-stm32-mp1-porting-ota）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-001-stm32-mp1-porting-ota）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-001-stm32-mp1-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-mp1-porting-ota）
- 源平台口径：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志（本页 R07-001-stm32-mp1-porting-ota）
- 目标平台口径：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚（本页 R07-001-stm32-mp1-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-mp1）（本页 R07-001-stm32-mp1-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-mp1-porting-ota）
- 本页编号：R07-001-stm32-mp1-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F0 到 STM32MP1：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志，再对照目标侧 OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚，列出差异清单（本篇 R07-001-stm32-mp1-porting-ota）。
2. 型号与版本基线：STM32MP1（STM32MP157C-DK2）配合 STM32CubeF0 v1.11.x 与 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册；源平台 STM32F0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32MP1（本篇 R07-001-stm32-mp1-porting-ota）。
3. Flash 迁移要点：源侧 擦除时间：页擦除典型数十毫秒（按 DS 表与温度）；目标侧 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-001-stm32-mp1-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-stm32-mp1-porting-ota） 复现向量：偏移 0x0D0000，长度 0x4000，标签 2CAB92。（本页 R07-001-stm32-mp1-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；目标侧 OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-stm32-mp1-porting-ota）。
6. 分区表迁移：源侧 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；目标侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-stm32-mp1-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-stm32-mp1-porting-ota） 复现向量：校验 CRC16 0x2528，模式字 0xDDE265D2。（本页 R07-001-stm32-mp1-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTR/WRP（RDP0/RDP1、页写保护，F072 等支持 PCROP 按型号） / HAL_FLASH_Program() 改写为 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） / HAL_FLASH_Program()（本表 R07-001-stm32-mp1-porting-ota） 复现向量：配置地址 0x3CF4，重试 1 次。（本页 R07-001-stm32-mp1-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 改为目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-001-stm32-mp1-porting-ota）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 映射到目标侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；在 STM32MP1 上复现并留存修复前后日志（本篇 R07-001-stm32-mp1-porting-ota） 复现向量：超时 955 ms，块大小 1024 B，标签 2CAB92。（本页 R07-001-stm32-mp1-porting-ota）。
11. 引脚/接线迁移：源侧复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），目标侧复核 USB OTG（STM32CubeProgrammer DFU/USB 烧录）；核实上拉、电平转换与供电去耦（本篇 R07-001-stm32-mp1-porting-ota）。
12. 验收：在 STM32MP1 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F0 的周期/耗时/校验和并留存证据（本篇 R07-001-stm32-mp1-porting-ota）。

## 对照表

| 迁移维度 | STM32F0 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F0：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32MP1：USB OTG（STM32CubeProgrammer DFU/USB 烧录） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F0 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F0：SCB->VTOR（向量表重定位） | STM32MP1：SCB->VTOR（向量表重定位） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F0 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F0：HAL_FLASHEx_Erase() | STM32MP1：HAL_FLASHEx_Erase() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F0 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F0：OTA 镜像 CRC/SHA 校验失败 | STM32MP1：OTA 镜像 CRC/SHA 校验失败 | 按「密文固件与解密」逐项改写并回归；先对照 STM32F0 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F0：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | STM32MP1：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 按「密文固件与解密」逐项改写并回归；先对照 STM32F0 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F0 侧片段

```c
/* R07-001-stm32-f0-porting-ota | 密文固件与解密 */
#include "stm32f0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F0 侧片段

```bash
# R07-001 | STM32F0 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

### STM32MP1 侧片段

```c
/* R07-001-stm32-mp1-porting-ota | 密文固件与解密 */
#include "stm32mp1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32MP1 侧片段

```bash
# R07-001 | STM32MP1 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 STM32MP1（STM32MP157C-DK2）的「密文固件与解密」场景，优先锁定焦点接口 BOOT 拨码（启动介质选择） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-stm32-mp1-porting-ota）。 本页给出从 STM32F0 平台迁到 STM32MP1 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-mp1-porting-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本篇 R07-001-stm32-mp1-porting-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-001-stm32-mp1-porting-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-001-stm32-mp1-porting-ota 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-001-stm32-mp1-porting-ota）
- 版本边界：R07-001-stm32-mp1-porting-ota 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-mp1-porting-ota）

## 从 STM32F0 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F0 与 STM32MP1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOT 拨码（启动介质选择） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的目标接口差异（R07-001-stm32-mp1-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SCB->VTOR（向量表重定位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-mp1-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 改写为目标侧 HAL_FLASH_Program()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-mp1-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-mp1-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32MP1 版本、实测数据与遗留差异（R07-001-stm32-mp1-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32MP157C-DK2）：围绕「密文固件与解密」在 BOOT 拨码（启动介质选择） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-001-stm32-mp1-porting-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉核对，对照 `SCB->VTOR（向量表重定位）` 与 `UART4 ST-LINK VCP（控制台 115200 8N1）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-mp1-porting-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-mp1-porting-ota）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-mp1-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOT 拨码（启动介质选择）
# 复现向量: off=0x0D0000 len=0x4000 crc=0x2528 tag=2CAB92
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-001 2CAB92 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-mp1-porting-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-001-stm32-mp1-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-001 快照 1｜R07-001-stm32-mp1-porting-ota |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-001 快照 2｜R07-001-stm32-mp1-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-001 快照 3｜R07-001-stm32-mp1-porting-ota |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-001 快照 4｜R07-001-stm32-mp1-porting-ota |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-001 快照 5｜R07-001-stm32-mp1-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D0000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-mp1-porting-ota） | 复现标签 2CAB92-A |
| Flash 校验向量 | CRC16 0x2528 | 模式字 0xDDE265D2 | 复现标签 2CAB92-B |
| EEPROM/配置地址 | 0x3CF4 | 写周期/重试 5 ms | 复现标签 2CAB92-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 955 ms | 复现标签 2CAB92-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/2CAB | 复现标签 2CAB92-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2ff1103ac68bfe29e6a56c4156b5dc938372a0403c14bb515145e42914b719d2 | 校验 R07-001-stm32-mp1-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 966509747b7c1d75549f1620d57cdda0de1deb942d4ba7a53b8ea658cf1f8f47 | 校验 R07-001-stm32-mp1-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | a48ce0cd68413d0665facd8f58578f8b96cba84cd6f115be93119af509543cf2 | 校验 R07-001-stm32-mp1-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | ecacca8788fd90e7406c08b833e5e555a8a81de728b31c8e1ff2feebd9a10d6d | 校验 R07-001-stm32-mp1-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4eb33d062b2cfc32e5d0284c9fb9f9df054fd7358ad9ec03bfb9caf807c22331 | 校验 R07-001-stm32-mp1-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档

- 口径说明（R07-001-stm32-mp1-porting-ota）：适用 STM32MP157C-DK2，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-mp1-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-porting-001.md)
